{
  "title": "索引",
  "heading": "索引",
  "weight": 44,
  "translationKey": "sre-2e/back-matter-01-index",
  "original": false,
  "math": false,
  "previous": "appendix-g-modern-observability-statistics-and-ml",
  "following": "back-matter-02-about-the-editors"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/44)

<!-- English original
# Index
-->


<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Symbols

- 3-2-1 backup strategy, [Snapshots Versus Backups](16-Data-Management.md#ref-id2386)
-->

## 符号

- 3-2-1 备份策略，[快照与备份](16-data-management.md#ref-id2386)

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## A

- absent phase, organizational reliability, [Absent](06-Organizational-Structures-for-SRE.md#ref-id1425)
- abstractions, building platforms, [Abstractions and Coupling](18-Platform-Engineering-in-SRE.md#ref-id2632)
- accelerator hardware

  - capacity planning, [Utilization, Efficiency, and Capacity Planning](20-How-SRE-Supports-AI.md#ref-id2802), [Fragmentation loss](20-How-SRE-Supports-AI.md#ref-id2804)
  - centralized fleet management, [Centralized Fleet Management to Enable Agility](20-How-SRE-Supports-AI.md#ref-id2807)
  - fungibility, [Accelerator Hardware Fungibility](20-How-SRE-Supports-AI.md#ref-acchrdw_fngblt)-[Accelerator Hardware Fungibility](20-How-SRE-Supports-AI.md#ref-id2809)
  - qualifying for production, [Product Lifecycle Integration](20-How-SRE-Supports-AI.md#ref-id2788)
  - schedulers, [Scheduling Primitives](20-How-SRE-Supports-AI.md#ref-acchrdw_schd)-[Scheduling Primitives](20-How-SRE-Supports-AI.md#ref-id2816)
  - SLO-eligible accelerators, [What It Means for Accelerators to be SLO-Eligible](20-How-SRE-Supports-AI.md#ref-id2792)
- access control, observability data, [Access control](09-Observability-and-Monitoring.md#ref-id1754)
- accident analysis, [STPA and CAST: Analysis Methods Based on STAMP](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-accidanals)-[CAST: Backward-Looking Accident Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1958)

  - CAST, advantages, [Why CAST?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-accana_cast_advant)-[Why CAST?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2005)
- accident causality models, [Safety Engineering for SRE with STPA and CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1940)
- accountability, blameless cultures, [Blamelessness and blame awareness](04-The-Cultural-Context-of-SRE.md#ref-id1238)
- adaptive signal filtering, [The Trend Toward Intent-Based Coordination Systems](03-Trends-in-Production.md#ref-id1134)
- adaptive throttling, overload management, [Client-Side Controls](17-Designing-for-Resilience.md#ref-adthr_olodman)-[Client-Side Controls](17-Designing-for-Resilience.md#ref-id2542)
- adopting SRE, [What to Consider When Adopting SRE](02-The-Value-of-Reliability.md#ref-sre_adopt)-[What to Consider When Adopting SRE](02-The-Value-of-Reliability.md#ref-id1102), [Practical Considerations](04-The-Cultural-Context-of-SRE.md#ref-sre_adoptcons)

  - capabilities models, [Case study: Large financial services firm](06-Organizational-Structures-for-SRE.md#ref-id1442)
  - existing brownfield systems, [The Brownfield Evolution: Cultivating Reliability in Existing Systems](04-The-Cultural-Context-of-SRE.md#ref-sre_adoptcons_exbwnsys)-[Spread the word and iterate](04-The-Cultural-Context-of-SRE.md#ref-id1293)
  - model services, [Case study: National retail chain](06-Organizational-Structures-for-SRE.md#ref-id1443)
  - new greenfield systems, [The Greenfield Design: Engineering Reliability from Day Zero](04-The-Cultural-Context-of-SRE.md#ref-sre_adoptcons_nwgrnfldsys)-[Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1305)
- agentic testing, [Agentic Testing](14-Testing.md#ref-agnttstng)

  - agentic tool use, [Agentic tool use (level 3)](14-Testing.md#ref-agnttstng_agntol)-[Agentic tool use (level 3)](14-Testing.md#ref-id2244)
  - code generator level, [Agents generating code, data, content, etc. (level 2)](14-Testing.md#ref-agnttstng_cdgen)-[Agents generating code, data, content, etc. (level 2)](14-Testing.md#ref-id2240)
  - software authoring level, [“Classic” software authoring (level 1)](14-Testing.md#ref-agnttstng_sftath)-[“Classic” software authoring (level 1)](14-Testing.md#ref-id2238)
- AI (artificial intelligence), [How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-id2724)

  - cultivating trust in, [Sociotechnical Foundations](21-How-AI-Supports-SRE.md#ref-ai_trst)
  - early support, [How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-ai_sre_erlsup)-[How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-id2732)
  - feature launch, best practices, [Launching an AI Feature](20-How-SRE-Supports-AI.md#ref-sre_aiftr_bp)-[Launching an AI Feature](20-How-SRE-Supports-AI.md#ref-id2784)
  - Google capacity planning case study, [Case Study: Scaling Google for the AI Age](15-Capacity-Planning.md#ref-ai_gogcapplncs)-[Lessons Learned](15-Capacity-Planning.md#ref-id2309)
  - impact on SRE skills, [Identifying your target audiences and their training needs](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1349)
  - incident response, [The Role of AI in Incident Response](10-Incident-Management-and-On-Call.md#ref-id1848)

    - change management considerations, [Autonomy in Production](10-Incident-Management-and-On-Call.md#ref-id1862)
    - detection and triage, [Detection and Triage](10-Incident-Management-and-On-Call.md#ref-id1850)
    - human oversight considerations, [A North Star for Agent Safety](10-Incident-Management-and-On-Call.md#ref-ai_incdresp_humnovrsht)-[A North Star for Agent Safety](10-Incident-Management-and-On-Call.md#ref-id1864)
    - hypothesis generation, [Hypothesis Generation](10-Incident-Management-and-On-Call.md#ref-id1857)
    - investigation, [Investigation](10-Incident-Management-and-On-Call.md#ref-id1855)
    - on-call handoff, [On-call Handoff](10-Incident-Management-and-On-Call.md#ref-id1859)
    - outage communication, [Outage Communication](10-Incident-Management-and-On-Call.md#ref-id1852)
  - increasing use of, changing role of humans, [The Role of Humans](21-How-AI-Supports-SRE.md#ref-ai_incus_rolhum)-[The Role of Humans](21-How-AI-Supports-SRE.md#ref-id2848)
  - infrastructure complexity, capabilities needed, [Structuring for Evolution](21-How-AI-Supports-SRE.md#ref-ai_infra_capned)-[Structuring for Evolution](21-How-AI-Supports-SRE.md#ref-id2842)
  - integration into infrastructure, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-ai_intinf)-[The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1211)
  - locating resilience gaps, [Verifying Resilience](21-How-AI-Supports-SRE.md#ref-id2880)
  - observability considerations, [The Observability of AI Systems](09-Observability-and-Monitoring.md#ref-id1702)
  - proactive monitoring, [Observability and AI](09-Observability-and-Monitoring.md#ref-ai_promon)-[AI Approaches to Proactive Monitoring](09-Observability-and-Monitoring.md#ref-id1773)
  - probabilistic operation, consequences, [Complexity, Scale, and Risk](21-How-AI-Supports-SRE.md#ref-id2839)
  - production health, [AI and SRE](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1067)
  - production pipeline, stages, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-ai_prodpip_stgs)
  - role in resilience, [Failures Without People](17-Designing-for-Resilience.md#ref-id2596)
  - safety architecture considerations, [The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-id2851)
  - service level objectives, [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-sre_aisyssup_slo)-[Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2770)
  - service reliability considerations, [The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-ai_servrel)-[The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-id2854)
  - SLO optimizations, [Supporting infrastructure](09-Observability-and-Monitoring.md#ref-id1733)
  - software development, [The SDLC Under Tension and Transition](19-SRE-at-the-Tipping-Point.md#ref-ai_stwdev)-[Production Work in the Era of AI Dev](19-SRE-at-the-Tipping-Point.md#ref-id2700)
  - SRE evolution, [Evolving the Practice of SRE with AI](23-Future-of-SRE.md#ref-ai_sreevolv)-[Evolving the Practice of SRE with AI](23-Future-of-SRE.md#ref-id2959)
  - SRE support for AI workloads, [How SRE Supports AI Workloads](20-How-SRE-Supports-AI.md#ref-id2761)
  - toil reduction, [AI for Toil Reduction](09-Observability-and-Monitoring.md#ref-id1776)
- AI agents, [Applications and Agents](20-How-SRE-Supports-AI.md#ref-id2750)

  - agentic testing, [Agentic Testing](14-Testing.md#ref-aignt_agntst)-[Agentic tool use (level 3)](14-Testing.md#ref-id2245)
  - changes to system risk, [The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-ai_sysrsk)-[The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-id2850)
  - generating incident-specific insights, [Managing Incident Complexity](21-How-AI-Supports-SRE.md#ref-aignts_incspcinsght)-[Managing Incident Complexity](21-How-AI-Supports-SRE.md#ref-id2863)
- AI dev

  - incident response issues, [Incidents](19-SRE-at-the-Tipping-Point.md#ref-id2715)
  - observability issues, [Observability and Monitoring](19-SRE-at-the-Tipping-Point.md#ref-id2719)
  - rate of code change

    - effect on resolving production problems, [Rate of Change](19-SRE-at-the-Tipping-Point.md#ref-aidev_cdchng_prodprbms)-[Rate of Change](19-SRE-at-the-Tipping-Point.md#ref-id2705)
    - versioning issues, [Versioning](19-SRE-at-the-Tipping-Point.md#ref-id2709)
  - skill erosion issues, [Skill Erosion](19-SRE-at-the-Tipping-Point.md#ref-id2717)
  - strategic incoherence, technical debt, [Strategic Incoherence and Technical Debt](19-SRE-at-the-Tipping-Point.md#ref-id2706)
- AI infrastructure, energy consumption considerations, [Energy Consumption and Sustainability](20-How-SRE-Supports-AI.md#ref-aiinf_eccons)-[Shifting Landscape](20-How-SRE-Supports-AI.md#ref-id2823)

  - oversubscribing, [Power Oversubscription](20-How-SRE-Supports-AI.md#ref-id2824)
  - power optimization, [Optimization Principles](20-How-SRE-Supports-AI.md#ref-id2826)
  - safety considerations, [Safety Principles](20-How-SRE-Supports-AI.md#ref-aiinf_ecc_sftcons)-[Safety Principles](20-How-SRE-Supports-AI.md#ref-id2827)
- AI infrastructure, energy consumption considerations, error budget for SLOs, [SLOs](20-How-SRE-Supports-AI.md#ref-id2825)
- AI Operator case study, [Case Study: AI Operator](21-How-AI-Supports-SRE.md#ref-aiopcs)-[Case Study: AI Operator](21-How-AI-Supports-SRE.md#ref-id2894)
- AI systems

  - applications, [Applications and Agents](20-How-SRE-Supports-AI.md#ref-id2748)
  - architecture, [Delivering AI and ML Systems](20-How-SRE-Supports-AI.md#ref-aisys_arch)-[Delivering AI and ML Systems](20-How-SRE-Supports-AI.md#ref-id2745)
  - capacity planning, challenges, [Practical Observability and Capacity Challenges](20-How-SRE-Supports-AI.md#ref-id2779)
  - model serving stack, [Model Serving](20-How-SRE-Supports-AI.md#ref-id2751)
  - observability issues, [Practical Observability and Capacity Challenges](20-How-SRE-Supports-AI.md#ref-id2776)
  - production-quality feature launch, best practices, [Launching an AI Feature](20-How-SRE-Supports-AI.md#ref-aisys_pqfc_bp)-[Launching an AI Feature](20-How-SRE-Supports-AI.md#ref-id2783)
  - reliability, measuring, [AI Reliability](20-How-SRE-Supports-AI.md#ref-aisys_rel_measur)-[AI Reliability](20-How-SRE-Supports-AI.md#ref-id2775)
  - security

    - challenges, [Threats and Challenges](20-How-SRE-Supports-AI.md#ref-aisys_sec_chlngs)-[Threats and Challenges](20-How-SRE-Supports-AI.md#ref-id2833)
    - enhanced observability considerations, [Enhanced Observability for AI Security](20-How-SRE-Supports-AI.md#ref-id2836)
    - policies and threat models, [Scaling Through the Platform](20-How-SRE-Supports-AI.md#ref-aisys_sec_polthrtmod)-[Scaling Through the Platform](20-How-SRE-Supports-AI.md#ref-id2835)
  - SLOs (service level objectives), [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-aisys_sresup_slo)-[Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2771)
  - SRE support, [How SRE Supports AI Workloads](20-How-SRE-Supports-AI.md#ref-id2762)
- AI/ML-assisted incident investigation, observability, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1643)
- alert configuration service, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1608)
- alerting systems, handling relative metrics, [Extending Confidence Intervals to Relative Metrics: Alerting on Latencies](09-Observability-and-Monitoring.md#ref-id1769)
- alerts

  - automatic dashboard creation, [From Investigation to Automatic Mitigation](09-Observability-and-Monitoring.md#ref-id1666)
  - binomial distribution, [Alerting with the Binomial Distribution](09-Observability-and-Monitoring.md#ref-alrt_bidist)-[Composing SLOs](09-Observability-and-Monitoring.md#ref-id1765)
  - binomial testing, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1615)
  - error rates

    - machine learning model, [Handling Cyclical Metrics with Machine Learning](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-id2974)
    - post-alert analysis, [A Cost-Effective Application: Post-Alert Analysis](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-id2976)
    - Wilson’s confidence interval, [A Statistical Approach for Error Rates](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-id2970)
  - intelligent, [From Static Thresholds to Intelligent Alerting](09-Observability-and-Monitoring.md#ref-alrt_int)-[From Static Thresholds to Intelligent Alerting](09-Observability-and-Monitoring.md#ref-id1662)
  - latency, statistical techniques, [The Mathematics of Latency Alerting](Appendix-F-The-Mathematics-of-Latency-Alerting.md#ref-alrtstats_lat)-[The Mathematics of Latency Alerting](Appendix-F-The-Mathematics-of-Latency-Alerting.md#ref-id2969)
  - per-customer, [The Motivation for Per-Customer Reliability](08-Service-Level-Objectives.md#ref-id1581)
  - unactionable, measuring, [Measuring Operational Workload](13-Automation-and-Tooling.md#ref-id2071)
- analytics monitoring systems

  - design considerations, [Analytics monitoring systems](09-Observability-and-Monitoring.md#ref-ams_descons)
  - user experience considerations, [Seamless User Experience](09-Observability-and-Monitoring.md#ref-id1682)
- analytics telemetry, [High-Availability Telemetry Versus Analytics Telemetry](09-Observability-and-Monitoring.md#ref-id1667), [Analytics Telemetry](09-Observability-and-Monitoring.md#ref-anatelem)-[Analytics Telemetry](09-Observability-and-Monitoring.md#ref-id1672)

  - requirements, [Analytics Telemetry](09-Observability-and-Monitoring.md#ref-id1674)
- application frameworks, production platforms, [Frameworks](18-Platform-Engineering-in-SRE.md#ref-appfrmwrks_prodplat)-[Frameworks](18-Platform-Engineering-in-SRE.md#ref-id2685)
- applications

  - AI systems, [Applications and Agents](20-How-SRE-Supports-AI.md#ref-id2749)
  - automation, [Levels of Automation](13-Automation-and-Tooling.md#ref-id2017)
- Arbon, Jason, [Getting Started with Testing](14-Testing.md#ref-id2122)
- architecture, AI and ML systems, [Delivering AI and ML Systems](20-How-SRE-Supports-AI.md#ref-archi_aiml)-[Delivering AI and ML Systems](20-How-SRE-Supports-AI.md#ref-id2747)
- artificial intelligence (see AI)
- asset taxonomies, observability, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-assettax_obs)-[Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1645)
- assisted tier (SRE engagement), [A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-id1508)
- attrition, managing, [Attrition and Retention](05-SRE-Hiring-Training-and-Career-Management.md#ref-attman)-[Attrition and Retention](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1384)
- automated deployments, [Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1298)
- automation

  - advantages, [Automation and Tooling](13-Automation-and-Tooling.md#ref-aut_advntgs)-[Automation and Tooling](13-Automation-and-Tooling.md#ref-id2016)
  - antipatterns, [Automating restarts for a memory leak](13-Automation-and-Tooling.md#ref-id2051)
  - applying selectively, [Humans in the loop](22-SRE-in-Diverse-Environments.md#ref-aut_apsel)-[Humans in the loop](22-SRE-in-Diverse-Environments.md#ref-id2929)
  - benefits to infrastructure, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1058)
  - capacity planning, [Automating Capacity Planning](20-How-SRE-Supports-AI.md#ref-id2812)
  - cost considerations, [Scaling Automation](13-Automation-and-Tooling.md#ref-id2025)
  - framework for deciding when to, [A Framework for Decision-Making](13-Automation-and-Tooling.md#ref-autom_frmwrkdec)-[Nonquantifiables](13-Automation-and-Tooling.md#ref-id2043)
  - human-centered design, [Human Factors in Automation](13-Automation-and-Tooling.md#ref-auto_humcentdesgn)-[Team Implications](13-Automation-and-Tooling.md#ref-id2093)
  - importance of complete automation, [The Final Stretch and Fostering Collaboration](13-Automation-and-Tooling.md#ref-id2055)
  - incident postmortems, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1885)
  - incident response, [Autonomy and authority to prevent incidents](22-SRE-in-Diverse-Environments.md#ref-id2923)
  - incremental implementation, [Incremental Automation](13-Automation-and-Tooling.md#ref-aut_incimp_bene)-[The Benefits of an Incremental Approach](13-Automation-and-Tooling.md#ref-id2053)
  - initial considerations, [Important Early Considerations](13-Automation-and-Tooling.md#ref-id2054)
  - levels, [Levels of Automation](13-Automation-and-Tooling.md#ref-aut_lev)-[Levels of Automation](13-Automation-and-Tooling.md#ref-id2022)
  - model checking, [Model checking](14-Testing.md#ref-id2212)
  - network hardware fault mitigation, [Automated hardware fault mitigation](13-Automation-and-Tooling.md#ref-id2044)
  - pitfalls, [When to Automate and When Not To](13-Automation-and-Tooling.md#ref-auto_pitf)-[The Pitfalls](13-Automation-and-Tooling.md#ref-id2041), [Automated hardware fault mitigation](13-Automation-and-Tooling.md#ref-id2047)
  - regional rollout system, [Automated regional rollout system](13-Automation-and-Tooling.md#ref-id2048)
  - restarts for memory leaks, [Automating restarts for a memory leak](13-Automation-and-Tooling.md#ref-id2052)
  - scaling, [Scaling Automation](13-Automation-and-Tooling.md#ref-id2023)

    - capacity provisioning example, [Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-auto_scl_capproex)-[Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-id2030)
    - incident management example, [Example: Incident Management](13-Automation-and-Tooling.md#ref-auto_scl_incman)-[Example: Incident Management](13-Automation-and-Tooling.md#ref-id2036)
  - software engineering mindset, [A Software Engineering Approach to Operations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1002)
  - tools, sizing services, [Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-aut_tolsz)-[Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-id2027)
  - Traffic Director, [Coevolution of Distributed Systems and Automation at Scale](13-Automation-and-Tooling.md#ref-autom_trfcdir)-[Coevolution of Distributed Systems and Automation at Scale](13-Automation-and-Tooling.md#ref-id2063)
- automation lifecycle, [Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-autlifcyc)-[Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-id2026)
- autonomous self-optimization, [Infrastructure Trends](03-Trends-in-Production.md#ref-id1128)
- availability reporting, SLOs, [Measuring SLO Failure Concentration](08-Service-Level-Objectives.md#ref-avarep_slo)-[Measuring SLO Failure Concentration](08-Service-Level-Objectives.md#ref-id1622)
- availability thresholds, SLIs, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1563)
-->

## A

- 不存在阶段、组织可靠性，[缺失阶段](06-organizational-structures-for-sre.md#ref-id1425)
- 抽象，构建平台，[抽象与耦合](18-platform-engineering-in-sre.md#ref-id2632)
- 加速硬件

  - 容量规划, [利用率、效率与容量规划](20-how-sre-supports-ai.md#ref-id2802), [碎片化损失](20-how-sre-supports-ai.md#ref-id2804)
  - 集中式车队管理，[通过集中管理集群提高敏捷性](20-how-sre-supports-ai.md#ref-id2807)
  - 可替换性，[加速器硬件的可替代性](20-how-sre-supports-ai.md#ref-acchrdw_fngblt) - [加速器硬件的可替代性](20-how-sre-supports-ai.md#ref-id2809)
  - 有资格生产，[融入产品生命周期](20-how-sre-supports-ai.md#ref-id2788)
  - 排程器，[调度原语](20-how-sre-supports-ai.md#ref-acchrdw_schd) - [调度原语](20-how-sre-supports-ai.md#ref-id2816)
  - SLO- 符合条件的加速器，[加速器满足 SLO 要求意味着什么](20-how-sre-supports-ai.md#ref-id2792)
- 访问控制，可观测性 数据，[访问控制](09-observability-and-monitoring.md#ref-id1754)
- 事故分析，[STPA 和 CAST：基于 STAMP 的分析方法](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-accidanals) - [CAST：回顾性事故分析](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1958)

  - CAST，优点，[为什么选择 CAST？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-accana_cast_advant) - [为什么选择 CAST？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2005)
- 事故因果关系模型，[运用 STPA 和 CAST 开展 SRE 安全工程](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1940)
- 问责、无责文化，[不追责及对责备行为的认识](04-the-cultural-context-of-sre.md#ref-id1238)
- 适应性信号过滤，[向基于意图的协调系统演进](03-trends-in-production.md#ref-id1134)
- 适应性节流、超载管理[客户端控制措施](17-designing-for-resilience.md#ref-adthr_olodman) - [客户端控制措施](17-designing-for-resilience.md#ref-id2542)
- 采用 SRE、[引入 SRE 时需要考虑的问题](02-the-value-of-reliability.md#ref-sre_adopt)-[引入 SRE 时需要考虑的问题](02-the-value-of-reliability.md#ref-id1102)、[实践中的注意事项](04-the-cultural-context-of-sre.md#ref-sre_adoptcons)

  - 能力模型，[案例研究：大型金融服务公司](06-organizational-structures-for-sre.md#ref-id1442)
  - 现有棕田系统，[改造已有系统：逐步提升可靠性](04-the-cultural-context-of-sre.md#ref-sre_adoptcons_exbwnsys) - [分享经验并持续迭代](04-the-cultural-context-of-sre.md#ref-id1293)
  - 示范服务，[案例研究：全国性零售连锁企业](06-organizational-structures-for-sre.md#ref-id1443)
  - 新的绿地系统，[设计全新系统：从第一天起就构建可靠性](04-the-cultural-context-of-sre.md#ref-sre_adoptcons_nwgrnfldsys) - [从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1305)
- 智能体测试，[智能体测试](14-testing.md#ref-agnttstng)

  - 智能体工具的使用，[智能体使用工具（第 3 级）](14-testing.md#ref-agnttstng_agntol) - [智能体使用工具（第 3 级）](14-testing.md#ref-id2244)
  - 代码生成器级别，[智能体生成代码、数据和内容等（第 2 级）](14-testing.md#ref-agnttstng_cdgen) - [智能体生成代码、数据和内容等（第 2 级）](14-testing.md#ref-id2240)
  - 软件编写级别，[传统软件编写方式（第 1 级）](14-testing.md#ref-agnttstng_sftath) - [传统软件编写方式（第 1 级）](14-testing.md#ref-id2238)
- AI （人工智能），[SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-id2724)

  - 培养信任，[社会技术基础](21-how-ai-supports-sre.md#ref-ai_trst)
  - 早期支持，[SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-ai_sre_erlsup) - [SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-id2732)
  - 专题发布、最佳做法，[上线 AI 功能](20-how-sre-supports-ai.md#ref-sre_aiftr_bp) - [上线 AI 功能](20-how-sre-supports-ai.md#ref-id2784)
  - Google 容量规划 案例研究，[案例研究：面向 AI 时代的 Google 扩容实践](15-capacity-planning.md#ref-ai_gogcapplncs) - [经验教训](15-capacity-planning.md#ref-id2309)
  - SRE 技能的影响，[明确培训对象及其需求](05-sre-hiring-training-and-career-management.md#ref-id1349)
  - 事件响应, [AI 在事件响应中的作用](10-incident-management-and-on-call.md#ref-id1848)

    - （a） 变革管理考虑，[生产环境中的自主决策](10-incident-management-and-on-call.md#ref-id1862)
    - 探测和分解，[发现事件与初步分诊](10-incident-management-and-on-call.md#ref-id1850)
    - 人类监督方面的考虑，[智能体安全的指导原则](10-incident-management-and-on-call.md#ref-ai_incdresp_humnovrsht) - [智能体安全的指导原则](10-incident-management-and-on-call.md#ref-id1864)
    - 假说生成，[提出假设](10-incident-management-and-on-call.md#ref-id1857)
    - [调查](10-incident-management-and-on-call.md#ref-id1855)
    - 值班 交接，[值班交接](10-incident-management-and-on-call.md#ref-id1859)
    - 服务中断 通信，[服务中断期间的沟通](10-incident-management-and-on-call.md#ref-id1852)
  - 人类作用的日益利用和改变[人的作用](21-how-ai-supports-sre.md#ref-ai_incus_rolhum) - [人的作用](21-how-ai-supports-sre.md#ref-id2848)
  - 基础设施的复杂性、所需能力，[为演进设计组织结构](21-how-ai-supports-sre.md#ref-ai_infra_capned) - [为演进设计组织结构](21-how-ai-supports-sre.md#ref-id2842)
  - 融入基础设施，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-ai_intinf)-[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1211)
  - 定位 韧性 空隙，[验证韧性](21-how-ai-supports-sre.md#ref-id2880)
  - 可观测性 考虑，[AI 系统的可观测性](09-observability-and-monitoring.md#ref-id1702)
  - 主动监控，[可观测性与 AI](09-observability-and-monitoring.md#ref-ai_promon) - [运用 AI 进行主动监控](09-observability-and-monitoring.md#ref-id1773)
  - 概率操作，后果，[复杂性、规模与风险](21-how-ai-supports-sre.md#ref-id2839)
  - [AI 与 SRE](01-introduction-modeling-what-we-do-and-why.md#ref-id1067)
  - 生产管道，阶段，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-ai_prodpip_stgs)
  - 角色在韧性，[无人参与的故障](17-designing-for-resilience.md#ref-id2596)
  - 安全架构考虑，[AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-id2851)
  - 服务等级目标, [AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-sre_aisyssup_slo)-[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2770)
  - 服务可靠性 考虑，[AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-ai_servrel) - [AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-id2854)
  - SLO 优化，[配套基础设施](09-observability-and-monitoring.md#ref-id1733)
  - 软件开发，[压力与转型下的软件开发生命周期](19-sre-at-the-tipping-point.md#ref-ai_stwdev) - [AI 辅助开发时代的生产运维工作](19-sre-at-the-tipping-point.md#ref-id2700)
  - SRE 演化，[借助 AI 改进 SRE 实践](23-future-of-sre.md#ref-ai_sreevolv) - [借助 AI 改进 SRE 实践](23-future-of-sre.md#ref-id2959)
  - SRE 支助 AI 工作量，[SRE 如何支持 AI 工作负载](20-how-sre-supports-ai.md#ref-id2761)
  - 琐务 减少，[用 AI 减少琐务](09-observability-and-monitoring.md#ref-id1776)
- AI 智能体，[应用与智能体](20-how-sre-supports-ai.md#ref-id2750)

  - 智能体测试，[智能体测试](14-testing.md#ref-aignt_agntst) - [智能体使用工具（第 3 级）](14-testing.md#ref-id2245)
  - 系统风险的改变，[AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-ai_sysrsk) - [AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-id2850)
  - 产生针对具体事件的见解，[管理事件的复杂性](21-how-ai-supports-sre.md#ref-aignts_incspcinsght) - [管理事件的复杂性](21-how-ai-supports-sre.md#ref-id2863)
- AI dev （中文（简体） ）。

  - 事件响应 期，[事件](19-sre-at-the-tipping-point.md#ref-id2715)
  - 可观测性 期，[可观测性与监控](19-sre-at-the-tipping-point.md#ref-id2719)
  - 代码变化率

    - [变更速率](19-sre-at-the-tipping-point.md#ref-aidev_cdchng_prodprbms) - [变更速率](19-sre-at-the-tipping-point.md#ref-id2705)
    - 版本问题，[版本管理](19-sre-at-the-tipping-point.md#ref-id2709)
  - 技能侵蚀问题，[技能退化](19-sre-at-the-tipping-point.md#ref-id2717)
  - 战略不一致性，技术债务，[战略不一致与技术债务](19-sre-at-the-tipping-point.md#ref-id2706)
- AI 基础设施、能源消费考虑，[能源消耗与可持续性](20-how-sre-supports-ai.md#ref-aiinf_eccons) - [不断变化的格局](20-how-sre-supports-ai.md#ref-id2823)

  - 过份订阅，[电力超额订配](20-how-sre-supports-ai.md#ref-id2824)
  - 动力优化，[优化原则](20-how-sre-supports-ai.md#ref-id2826)
  - 安全考虑，[安全原则](20-how-sre-supports-ai.md#ref-aiinf_ecc_sftcons) - [安全原则](20-how-sre-supports-ai.md#ref-id2827)
- AI 基础设施、能源消费考虑，错误预算 用于 SLO，[服务等级目标](20-how-sre-supports-ai.md#ref-id2825)
- AI 运营商案例研究，[案例研究：AI Operator](21-how-ai-supports-sre.md#ref-aiopcs) - [案例研究：AI Operator](21-how-ai-supports-sre.md#ref-id2894)
- AI 系统

  - 应用程序，[应用与智能体](20-how-sre-supports-ai.md#ref-id2748)
  - 结构，[交付 AI 与机器学习系统](20-how-sre-supports-ai.md#ref-aisys_arch) - [交付 AI 与机器学习系统](20-how-sre-supports-ai.md#ref-id2745)
  - 容量规划，挑战，[可观测性与容量方面的实际挑战](20-how-sre-supports-ai.md#ref-id2779)
  - 模型服务堆栈，[模型服务](20-how-sre-supports-ai.md#ref-id2751)
  - 可观测性 期，[可观测性与容量方面的实际挑战](20-how-sre-supports-ai.md#ref-id2776)
  - 生产质量特色发布，最佳做法，[上线 AI 功能](20-how-sre-supports-ai.md#ref-aisys_pqfc_bp) - [上线 AI 功能](20-how-sre-supports-ai.md#ref-id2783)
  - 可靠性，测量，[AI 可靠性](20-how-sre-supports-ai.md#ref-aisys_rel_measur) - [AI 可靠性](20-how-sre-supports-ai.md#ref-id2775)
  - 安保

    - 挑战，[威胁与挑战](20-how-sre-supports-ai.md#ref-aisys_sec_chlngs) - [威胁与挑战](20-how-sre-supports-ai.md#ref-id2833)
    - 可观测性考虑，[增强 AI 安全的可观测性](20-how-sre-supports-ai.md#ref-id2836)
    - 政策和威胁模式，[通过平台扩大规模](20-how-sre-supports-ai.md#ref-aisys_sec_polthrtmod) - [通过平台扩大规模](20-how-sre-supports-ai.md#ref-id2835)
  - SLO (服务等级目标), [AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-aisys_sresup_slo)-[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2771)
  - SRE 支持，[SRE 如何支持 AI 工作负载](20-how-sre-supports-ai.md#ref-id2762)
- AI/ML- 协助调查事件，可观测性，[可观测性与监控](09-observability-and-monitoring.md#ref-id1643)
- 告警 配置服务，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1608)
- 告警 系统，处理相对度量衡，[将置信区间扩展到相对指标：延迟告警](09-observability-and-monitoring.md#ref-id1769)
- 告警

  - 自动仪表板创建，[从排查问题到自动缓解故障](09-observability-and-monitoring.md#ref-id1666)
  - binomial 分布，[利用二项分布设置告警](09-observability-and-monitoring.md#ref-alrt_bidist) - [组合 SLO](09-observability-and-monitoring.md#ref-id1765)
  - binomial 测试，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1615)
  - 错误率

    - 机器学习 型号，[用机器学习处理周期性指标](appendix-g-modern-observability-statistics-and-ml.md#ref-id2974)
    - 告警 分析，[高性价比的应用：告警后分析](appendix-g-modern-observability-statistics-and-ml.md#ref-id2976)
    - Wilson 的信心间隔，[用统计方法分析错误率](appendix-g-modern-observability-statistics-and-ml.md#ref-id2970)
  - 智能，[从静态阈值到智能告警](09-observability-and-monitoring.md#ref-alrt_int) - [从静态阈值到智能告警](09-observability-and-monitoring.md#ref-id1662)
  - 延迟，统计技术，[延迟告警的数学原理](appendix-f-the-mathematics-of-latency-alerting.md#ref-alrtstats_lat) - [延迟告警的数学原理](appendix-f-the-mathematics-of-latency-alerting.md#ref-id2969)
  - 客户，[为什么要衡量单个客户体验到的可靠性](08-service-level-objectives.md#ref-id1581)
  - （c） 不可诉，计量，[衡量运维工作量](13-automation-and-tooling.md#ref-id2071)
- 分析监控系统

  - 设计方面的考虑，[分析型监控系统](09-observability-and-monitoring.md#ref-ams_descons)
  - 用户体验考虑，[流畅的用户体验](09-observability-and-monitoring.md#ref-id1682)
- 分析型遥测，[高可用性遥测与分析型遥测](09-observability-and-monitoring.md#ref-id1667)，[分析型遥测](09-observability-and-monitoring.md#ref-anatelem) - [分析型遥测](09-observability-and-monitoring.md#ref-id1672)

  - 要求，[分析型遥测](09-observability-and-monitoring.md#ref-id1674)
- 应用框架，生产平台，[框架](18-platform-engineering-in-sre.md#ref-appfrmwrks_prodplat) - [框架](18-platform-engineering-in-sre.md#ref-id2685)
- 应用程序

  - AI 系统，[应用与智能体](20-how-sre-supports-ai.md#ref-id2749)
  - 自动化，[自动化的层次](13-automation-and-tooling.md#ref-id2017)
- Arbon，Jason，[测试入门](14-testing.md#ref-id2122)
- 结构，AI 和 ML 系统，[交付 AI 与机器学习系统](20-how-sre-supports-ai.md#ref-archi_aiml) - [交付 AI 与机器学习系统](20-how-sre-supports-ai.md#ref-id2747)
- 人工智能（见 AI）
- 资产分类，可观测性，[可观测性与监控](09-observability-and-monitoring.md#ref-assettax_obs) - [可观测性与监控](09-observability-and-monitoring.md#ref-id1645)
- 协助级 （SRE 参与），[分层协作模式](07-sre-engagement-models.md#ref-id1508)
- 自然减员、管理[人员流失与留任](05-sre-hiring-training-and-career-management.md#ref-attman) - [人员流失与留任](05-sre-hiring-training-and-career-management.md#ref-id1384)
- 自动 部署，[从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1298)
- 自动化

  - 优点，[自动化与工具](13-automation-and-tooling.md#ref-aut_advntgs) - [自动化与工具](13-automation-and-tooling.md#ref-id2016)
  - 反帕特尔人，[针对内存泄漏的自动重启](13-automation-and-tooling.md#ref-id2051)
  - 有选择地适用，[人参与决策](22-sre-in-diverse-environments.md#ref-aut_apsel)-[人参与决策](22-sre-in-diverse-environments.md#ref-id2929)
  - [基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1058)
  - 容量规划, [容量规划自动化](20-how-sre-supports-ai.md#ref-id2812)
  - 成本考虑，[扩大自动化规模](13-automation-and-tooling.md#ref-id2025)
  - 确定何时执行的框架，[决策框架](13-automation-and-tooling.md#ref-autom_frmwrkdec) - [不可量化因素](13-automation-and-tooling.md#ref-id2043)
  - 以人为本的设计，[自动化中的人为因素](13-automation-and-tooling.md#ref-auto_humcentdesgn) - [对团队的影响](13-automation-and-tooling.md#ref-id2093)
  - 完全自动化的重要性，[收尾工作与促进协作](13-automation-and-tooling.md#ref-id2055)
  - 事件事后复盘，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1885)
  - 事件响应, [预防事件所需的自主权与权限](22-sre-in-diverse-environments.md#ref-id2923)
  - 逐步执行，[渐进式自动化](13-automation-and-tooling.md#ref-aut_incimp_bene) - [渐进式方法的好处](13-automation-and-tooling.md#ref-id2053)
  - 初步考虑，[初期的重要考虑](13-automation-and-tooling.md#ref-id2054)
  - 等位，[自动化的层次](13-automation-and-tooling.md#ref-aut_lev) - [自动化的层次](13-automation-and-tooling.md#ref-id2022)
  - 型号检查，[模型检查](14-testing.md#ref-id2212)
  - 网络硬件故障减缓，[自动缓解硬件故障](13-automation-and-tooling.md#ref-id2044)
  - 陷阱，[何时应该自动化，何时不应该](13-automation-and-tooling.md#ref-auto_pitf) - [常见陷阱](13-automation-and-tooling.md#ref-id2041)，[自动缓解硬件故障](13-automation-and-tooling.md#ref-id2047)
  - 区域推出系统，[自动化区域发布系统](13-automation-and-tooling.md#ref-id2048)
  - 内存泄漏重启，[针对内存泄漏的自动重启](13-automation-and-tooling.md#ref-id2052)
  - 缩放，[扩大自动化规模](13-automation-and-tooling.md#ref-id2023)

    - 提供能力的例子，[示例：容量配置](13-automation-and-tooling.md#ref-auto_scl_capproex) - [示例：容量配置](13-automation-and-tooling.md#ref-id2030)
    - 事件管理 例，[示例：事件管理](13-automation-and-tooling.md#ref-auto_scl_incman) - [示例：事件管理](13-automation-and-tooling.md#ref-id2036)
  - 软件工程 心态，[用软件工程方法解决运维问题](01-introduction-modeling-what-we-do-and-why.md#ref-id1002)
  - 工具，规模化服务，[示例：容量配置](13-automation-and-tooling.md#ref-aut_tolsz) - [示例：容量配置](13-automation-and-tooling.md#ref-id2027)
  - 交通总监，[大规模分布式系统与自动化的协同演进](13-automation-and-tooling.md#ref-autom_trfcdir) - [大规模分布式系统与自动化的协同演进](13-automation-and-tooling.md#ref-id2063)
- 自动化生命周期，[示例：容量配置](13-automation-and-tooling.md#ref-autlifcyc) - [示例：容量配置](13-automation-and-tooling.md#ref-id2026)
- 自主自我优化，[基础设施的发展趋势](03-trends-in-production.md#ref-id1128)
- 可用性 报告，SLO，[衡量 SLO 未达标情况的集中程度](08-service-level-objectives.md#ref-avarep_slo)-[衡量 SLO 未达标情况的集中程度](08-service-level-objectives.md#ref-id1622)
- 可用性 阈值，SLI，[给初学者的建议](08-service-level-objectives.md#ref-id1563)

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## B

- B2B SAAS startup, retrofitting SRE practices case study, [Case Study: Rapidly Scaling B2B SaaS Startup](22-SRE-in-Diverse-Environments.md#ref-btb_retrofit)-[The results](22-SRE-in-Diverse-Environments.md#ref-id2930)
- backup plans, [Creating a Backup Plan](16-Data-Management.md#ref-id2406)

  - configuration, [Decide on the Backup Configuration for Each Bucket](16-Data-Management.md#ref-id2414)
  - data source catalog, [Classify Your Data Sources](16-Data-Management.md#ref-id2410)
  - implementing, [Implement the Backup Plan](16-Data-Management.md#ref-id2421)
  - lifecycle components, [The Planning Framework](16-Data-Management.md#ref-id2408)
  - setting objectives, [Set the Objectives for Each Bucket](16-Data-Management.md#ref-id2412)
  - writing, [Write the Backup Plan](16-Data-Management.md#ref-bckp_wrt)-[Write the Backup Plan](16-Data-Management.md#ref-id2419)
- backups

  - 3-2-1 strategy, [Snapshots Versus Backups](16-Data-Management.md#ref-id2387)
  - compared to snapshots, [Snapshots Versus Backups](16-Data-Management.md#ref-bck_csnpshts)-[Snapshots Versus Backups](16-Data-Management.md#ref-id2391)
  - smart compared to simple, [Smart or Simple?](16-Data-Management.md#ref-bckups_smrtvsimp)-[Smart or Simple?](16-Data-Management.md#ref-id2401)
  - types, [Full backups](16-Data-Management.md#ref-bkup_typs)-[Differential backups](16-Data-Management.md#ref-id2399)
- bad minute model, [High Noise Floor](08-Service-Level-Objectives.md#ref-id1599)
- Bainbridge, Lisanne, [When to Automate and When Not To](13-Automation-and-Tooling.md#ref-id2039)
- banks, retrofitting SRE practices case study, [Case Study: Large Multinational Investment and Consumer Bank](22-SRE-in-Diverse-Environments.md#ref-bnk_retrofit)-[The results](22-SRE-in-Diverse-Environments.md#ref-id2932)
- baseline tier (SRE engagement), [A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-id1507)
- BC/DR (business continuity and disaster recovery) programs, [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1155), [Introduction to DiRT](14-Testing.md#ref-id2153)
- Bernoulli trial, [Alerting with the Binomial Distribution](09-Observability-and-Monitoring.md#ref-id1763)
- Bigtable (distributed storage system), [Google’s Production Environment](03-Trends-in-Production.md#ref-id1172)

  - data recovery policy, [Creating a Data Recovery Policy](16-Data-Management.md#ref-id2424)
  - data retention case study, [Data retention](16-Data-Management.md#ref-id2317)
- binary failures, [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1160)
- binomial distribution, alerting, [Alerting with the Binomial Distribution](09-Observability-and-Monitoring.md#ref-binomdist_alrt)-[Composing SLOs](09-Observability-and-Monitoring.md#ref-id1766)
- binomial testing, alerts, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1616)
- blame awareness, [Blamelessness and blame awareness](04-The-Cultural-Context-of-SRE.md#ref-id1237)
- blameless postmortems, [Introduce blameless postmortems](04-The-Cultural-Context-of-SRE.md#ref-id1292), [Principles and Practices](11-Learning-from-Incidents.md#ref-id1868)
- blamelessness, [Blamelessness and blame awareness](04-The-Cultural-Context-of-SRE.md#ref-id1236)

  - balancing with accountability, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1880)
  - postmortems, [Introduce blameless postmortems](04-The-Cultural-Context-of-SRE.md#ref-id1291)
- blended SRE engagement scope, [Blended](07-SRE-Engagement-Models.md#ref-id1476)
- Blobstore, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1175)
- Boq (developer platform), [Platformization](03-Trends-in-Production.md#ref-id1194)
- Borg (cluster operating system), [Google’s Production Environment](03-Trends-in-Production.md#ref-id1163)
- BoringSSL, [Fiat Cryptography and BoringSSL](14-Testing.md#ref-id2229)
- Brewster, Benjamin, [Testing](14-Testing.md#ref-id2094)
- Brookbank, James, [Effectiveness](18-Platform-Engineering-in-SRE.md#ref-id2657), [Effectiveness](18-Platform-Engineering-in-SRE.md#ref-id2664)
- brownfield systems

  - applying best practices, limiting risk, [Green Fields and Brown Fields](18-Platform-Engineering-in-SRE.md#ref-brnfld_bstprct_limrsk)-[Green Fields and Brown Fields](18-Platform-Engineering-in-SRE.md#ref-id2688)
  - building reliability-focused culture, [The Brownfield Evolution: Cultivating Reliability in Existing Systems](04-The-Cultural-Context-of-SRE.md#ref-brwnfld_relfoccul)-[Spread the word and iterate](04-The-Cultural-Context-of-SRE.md#ref-id1294)
  - uniformity with greenfield systems, [The Role of Uniformity](17-Designing-for-Resilience.md#ref-id2439)
- budgets

  - error budgets, [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1554)
  - SRE engagement considerations, [SLOs and error budgets](07-SRE-Engagement-Models.md#ref-bud_consengcons)-[SLOs and error budgets](07-SRE-Engagement-Models.md#ref-id1489)
- bugs (software), [Incidents, Outages, and Bugs](10-Incident-Management-and-On-Call.md#ref-id1781)

  - data inconsistencies, [Application-level verification](16-Data-Management.md#ref-id2346)
- burn rate, [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1555)
- burnout, preventing, [Empowerment](04-The-Cultural-Context-of-SRE.md#ref-id1246)
- business continuity and disaster recovery (BC/DR) programs, [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1154), [Introduction to DiRT](14-Testing.md#ref-id2152)
- business growth, value of SRE, [To Business Growth](02-The-Value-of-Reliability.md#ref-id1081)
- business value metrics, [Capacity Efficiency](15-Capacity-Planning.md#ref-id2288)
-->

## B

- B2B SAAS 启动，改造 SRE 实践案例研究，[案例研究：快速扩张的企业级 SaaS 初创公司](22-sre-in-diverse-environments.md#ref-btb_retrofit) - [成果](22-sre-in-diverse-environments.md#ref-id2930)
- 备份计划，[制定备份计划](16-data-management.md#ref-id2406)

  - 配置，[为每类数据确定备份配置](16-data-management.md#ref-id2414)
  - 数据源目录，[对数据源进行分类](16-data-management.md#ref-id2410)
  - 实施，[实施备份计划](16-data-management.md#ref-id2421)
  - 生命周期组件，[规划框架](16-data-management.md#ref-id2408)
  - 设定目标，[为每类数据设定目标](16-data-management.md#ref-id2412)
  - 写作，[编写备份计划](16-data-management.md#ref-bckp_wrt) - [编写备份计划](16-data-management.md#ref-id2419)
- 备份

  - 3-2-1 战略，[快照与备份](16-data-management.md#ref-id2387)
  - 对比快照，[快照与备份](16-data-management.md#ref-bck_csnpshts) - [快照与备份](16-data-management.md#ref-id2391)
  - 智能比简单，[智能还是简单？](16-data-management.md#ref-bckups_smrtvsimp) - [智能还是简单？](16-data-management.md#ref-id2401)
  - 类型，[全量备份](16-data-management.md#ref-bkup_typs) - [差异备份](16-data-management.md#ref-id2399)
- 坏分钟型号，[背景噪声过高](08-service-level-objectives.md#ref-id1599)
- Bainbridge, Lisanne， [何时应该自动化，何时不应该](13-automation-and-tooling.md#ref-id2039)
- 银行，改造 SRE 做法案例研究，[案例研究：大型跨国投资与零售银行](22-sre-in-diverse-environments.md#ref-bnk_retrofit) - [成果](22-sre-in-diverse-environments.md#ref-id2932)
- 基准层级 （SRE 接触），[分层协作模式](07-sre-engagement-models.md#ref-id1507)
- BC / DR （业务连续性和灾后恢复）方案，[组织如何重新思考可靠性](03-trends-in-production.md#ref-id1155)，[DiRT 简介](14-testing.md#ref-id2153)
- Bernoulli 审判，[利用二项分布设置告警](09-observability-and-monitoring.md#ref-id1763)
- Bigtable（分布式存储系统），[Google 的生产环境](03-trends-in-production.md#ref-id1172)

  - 数据恢复政策，[制定数据恢复策略](16-data-management.md#ref-id2424)
  - 数据保留案例研究，[数据保留](16-data-management.md#ref-id2317)
- 二进制失败，[组织如何重新思考可靠性](03-trends-in-production.md#ref-id1160)
- 二元分布，告警，[利用二项分布设置告警](09-observability-and-monitoring.md#ref-binomdist_alrt) - [组合 SLO](09-observability-and-monitoring.md#ref-id1766)
- binomial 测试，告警，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1616)
- 责怪意识，[不追责及对责备行为的认识](04-the-cultural-context-of-sre.md#ref-id1237)
- 无责复盘，[引入无责复盘](04-the-cultural-context-of-sre.md#ref-id1292)，[原则与实践](11-learning-from-incidents.md#ref-id1868)
- 责无旁贷，[不追责及对责备行为的认识](04-the-cultural-context-of-sre.md#ref-id1236)

  - 与问责制保持平衡，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1880)
  - 事后复盘, [引入无责复盘](04-the-cultural-context-of-sre.md#ref-id1291)
- 混合 SRE 接触范围，[混合型](07-sre-engagement-models.md#ref-id1476)
- 博罗布斯托尔，[Google 的生产环境](03-trends-in-production.md#ref-id1175)
- Boq （开发平台），[平台化](03-trends-in-production.md#ref-id1194)
- Borg（集群操作系统），[Google 的生产环境](03-trends-in-production.md#ref-id1163)
- BoringSSL，[Fiat Cryptography 与 BoringSSL](14-testing.md#ref-id2229)
- Brewster, Benjamin， [测试](14-testing.md#ref-id2094)
- Brookbank, James， [有效性](18-platform-engineering-in-sre.md#ref-id2657)，[有效性](18-platform-engineering-in-sre.md#ref-id2664)
- 棕色田地系统

  - 采用最佳做法，限制风险，[新建项目与存量项目](18-platform-engineering-in-sre.md#ref-brnfld_bstprct_limrsk)-[新建项目与存量项目](18-platform-engineering-in-sre.md#ref-id2688)
  - 建筑可靠性重点文化，[改造已有系统：逐步提升可靠性](04-the-cultural-context-of-sre.md#ref-brwnfld_relfoccul) - [分享经验并持续迭代](04-the-cultural-context-of-sre.md#ref-id1294)
  - 与绿地系统的统一，[统一性的作用](17-designing-for-resilience.md#ref-id2439)
- 预算

  - 错误预算, [SLO 基础](08-service-level-objectives.md#ref-id1554)
  - SRE 参与考虑，[SLO 与错误预算](07-sre-engagement-models.md#ref-bud_consengcons) - [SLO 与错误预算](07-sre-engagement-models.md#ref-id1489)
- 错误（软件），[事件、服务中断与软件缺陷](10-incident-management-and-on-call.md#ref-id1781)

  - 数据不一致，[应用层验证](16-data-management.md#ref-id2346)
- 错误预算消耗速率，[SLO 基础](08-service-level-objectives.md#ref-id1555)
- 燃烧，防止，[授权](04-the-cultural-context-of-sre.md#ref-id1246)
- 业务连续性和灾后恢复（BC/DR）方案，[组织如何重新思考可靠性](03-trends-in-production.md#ref-id1154)，[DiRT 简介](14-testing.md#ref-id2152)
- 商业增长，价值 SRE，[对业务增长的价值](02-the-value-of-reliability.md#ref-id1081)
- 商业价值衡量标准，[容量效率](15-capacity-planning.md#ref-id2288)

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## C

- canary testing, [Canaries](14-Testing.md#ref-cantst)-[Canary analysis](14-Testing.md#ref-id2149)

  - rollout example, [An Example Rollout](14-Testing.md#ref-cantst_rolutex)-[An Example Rollout](14-Testing.md#ref-id2164)
- capabilities models, [Case study: Large financial services firm](06-Organizational-Structures-for-SRE.md#ref-id1441)
- capacity management, [Capacity Management 2.0](03-Trends-in-Production.md#ref-id1105)

  - infrastructure improvements, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1052)
- capacity planning, [Capacity Planning](15-Capacity-Planning.md#ref-capplnng)-[Capacity Planning](15-Capacity-Planning.md#ref-id2247)

  - accelerator hardware, [Utilization, Efficiency, and Capacity Planning](20-How-SRE-Supports-AI.md#ref-id2803)

    - centralized fleet management, [Centralized Fleet Management to Enable Agility](20-How-SRE-Supports-AI.md#ref-id2808)
    - utilization as metric for efficiency, [Accelerator Utilization and the Loss Framework](20-How-SRE-Supports-AI.md#ref-cappln_acchrdw_ume)-[Fragmentation loss](20-How-SRE-Supports-AI.md#ref-id2805)
  - AI systems, challenges, [Practical Observability and Capacity Challenges](20-How-SRE-Supports-AI.md#ref-id2778)
  - AI, Google case study, [Case Study: Scaling Google for the AI Age](15-Capacity-Planning.md#ref-caplnan_ai_gogcs)-[Lessons Learned](15-Capacity-Planning.md#ref-id2308)
  - automating, [Automating Capacity Planning](20-How-SRE-Supports-AI.md#ref-id2811)
  - business-driven, implementation, [Business-Driven Demand](15-Capacity-Planning.md#ref-capln_busdrv_impl)-[Business-Driven Demand](15-Capacity-Planning.md#ref-id2259)
  - capacity isolation, [Capacity Isolation and Failure Domains](15-Capacity-Planning.md#ref-cappln_capiso)-[Capacity Isolation and Failure Domains](15-Capacity-Planning.md#ref-id2272)

    - anticipating demand as a customer, [Capacity isolation as a customer](15-Capacity-Planning.md#ref-id2274)
    - anticipating failure domains, [Failure domains](15-Capacity-Planning.md#ref-capplnn_antfds), [Advanced failure domains](15-Capacity-Planning.md#ref-id2276)
    - recommendations, [Good enough capacity isolation](15-Capacity-Planning.md#ref-id2273)
  - demand forecasting, [Demand Forecasting](15-Capacity-Planning.md#ref-capppln_demfor)-[Demand Forecasting](15-Capacity-Planning.md#ref-id2254)
  - Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1015)
  - efficiency considerations, [Capacity Efficiency](15-Capacity-Planning.md#ref-caplng_effcons)-[Capacity Efficiency](15-Capacity-Planning.md#ref-id2291)
  - Google Meet case study, [Case Study: Throwing the Plan out the Window (Google Meet During COVID-19)](15-Capacity-Planning.md#ref-caplnan_gogmetcs)-[Lessons Learned](15-Capacity-Planning.md#ref-id2306)
  - greenfield SRE implementations, [Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1303)
  - iron triangle, [Introduction to Core Concepts](15-Capacity-Planning.md#ref-id2249)
  - outage and incident planning, [Planning for Outages and Incidents](15-Capacity-Planning.md#ref-capln_outincpln)-[Planning for Outages and Incidents](15-Capacity-Planning.md#ref-id2283)
  - overload mitigation, [Overload Mitigation Strategies](15-Capacity-Planning.md#ref-id2277)
  - overprovisioning, [Capacity Efficiency](15-Capacity-Planning.md#ref-id2290)
  - principles, [Capacity Planning Principles](15-Capacity-Planning.md#ref-capplanng_princpls)-[Capacity Planning Principles](15-Capacity-Planning.md#ref-id2310)
  - probabilistic forecasting, [Quantify Uncertainty](15-Capacity-Planning.md#ref-id2256)
  - reclaiming stranded capacity, [Reclaiming Stranded Capacity](15-Capacity-Planning.md#ref-caplng_reclmstcap)-[Reclaiming Stranded Capacity](15-Capacity-Planning.md#ref-id2303)
  - reducing need for, [Engineering Ourselves Out of Capacity Planning](15-Capacity-Planning.md#ref-cappln_rednedf)-[Engineering Ourselves Out of Capacity Planning](15-Capacity-Planning.md#ref-id2248)
  - resource pooling

    - Flex, [Flex: Google’s resource pooling system](15-Capacity-Planning.md#ref-id2296)
    - peak of sums, [The theory: Sum of peaks versus peak of sums](15-Capacity-Planning.md#ref-id2292)
  - scaling composite services, Flex, [Scaling composite services](15-Capacity-Planning.md#ref-caplng_sclcompsev_flx)-[The value of a unified abstraction](15-Capacity-Planning.md#ref-id2300)
  - supply planning, implementation, [Supply Planning](15-Capacity-Planning.md#ref-capln_supln_impl)-[Supply Planning](15-Capacity-Planning.md#ref-id2263)
  - traffic management, [Traffic Management and Tagging](15-Capacity-Planning.md#ref-caplnng_trafman)-[Traffic Management and Tagging](15-Capacity-Planning.md#ref-id2270)
  - traffic management demand shaping, [Crumple zones](15-Capacity-Planning.md#ref-capln_trfcman_demshp)-[Crumple zones](15-Capacity-Planning.md#ref-id2281)
  - traffic management overload mitigation strategies, [Criticality and load shedding](15-Capacity-Planning.md#ref-capln_trfcman_olms)-[Criticality and load shedding](15-Capacity-Planning.md#ref-id2279)
  - traffic requirements, [Understanding Traffic Requirements](15-Capacity-Planning.md#ref-id2265)
- CapEx (capital expenditure), [Capacity Management 2.0](03-Trends-in-Production.md#ref-id1107)
- career management

  - attrition and retention, [Attrition and Retention](05-SRE-Hiring-Training-and-Career-Management.md#ref-carman_attret)-[Attrition and Retention](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1383)
  - centralized SRE teams, [Career path](06-Organizational-Structures-for-SRE.md#ref-id1394)
  - core skills, [The Keys to a Successful SRE Career](05-SRE-Hiring-Training-and-Career-Management.md#ref-cman_cskil)-[Teamwork](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1380)
  - individual contributors, [The Individual Contributor’s Career Path in SRE](05-SRE-Hiring-Training-and-Career-Management.md#ref-cman_ic)-[The Individual Contributor’s Career Path in SRE](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1381)
- Carollo, Jeff, [Getting Started with Testing](14-Testing.md#ref-id2123)
- CAS (complex adaptive system), [Theoretical Research in the Field of Safety Science](11-Learning-from-Incidents.md#ref-id1893)

  - failure considerations, [How Complex Systems Fail](11-Learning-from-Incidents.md#ref-cas_fcons)-[How Complex Systems Fail](11-Learning-from-Incidents.md#ref-id1919)
  - resilience, [Four Concepts for Resilience](11-Learning-from-Incidents.md#ref-cas_resil)-[Four Concepts for Resilience](11-Learning-from-Incidents.md#ref-id1923)
  - Swiss cheese model, [The Swiss Cheese Model](11-Learning-from-Incidents.md#ref-id1900)
- cascading failures, [Avoiding Cascading Failures](17-Designing-for-Resilience.md#ref-id2529)
- CAST (Causal Analysis based on Systems Theory), [CAST: Backward-Looking Accident Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1956), [Applying STPA to the Maps Data Updates Approval Process](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1973)

  - advantages, [Why CAST?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-castadvant)-[Why CAST?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2004)
  - compared to SRE methods, [Contrasting Traditional SRE Methods with STPA/CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2007)
  - Google Maps misnamed cities incident, [The Case of the Misnamed Cities](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1986)

    - analysis process, [Applying CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-cast_gmmnci_aproc)-[Step 5: Create an improvement plan](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1992)
    - root causes, [The Case of the Misnamed Cities](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-cast_gmmnci_rtcs)-[The Case of the Misnamed Cities](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1988)
  - introducing to an organization, demonstrating methods, [Adopting CAST: Overcoming Tradition](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-cast_introrg_demonst)-[Efficiency](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2015)
  - postmortems, [CAST: A New Method for Postmortems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1983)
- causal factors, [STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-cslfact)-[STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1951)
- causal scenarios, hazard analysis, [Step 4: Build Causal Scenarios](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1971)
- causality models, [Safety Engineering for SRE with STPA and CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1941)

  - analysis methods, [STPA and CAST: Analysis Methods Based on STAMP](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-causmod_analysmeth)-[CAST: Backward-Looking Accident Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1957)
  - linear chain of events, [Limits of Traditional Causality Models](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-causmod_lce)-[Limits of Traditional Causality Models](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1947)
  - STAMP, [STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-causmods_stmp)-[STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1954)
- centralized alert configuration service, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-cacs)-[Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1612)
- centralized organization, [Centralization Versus Decentralization](06-Organizational-Structures-for-SRE.md#ref-cenorg)-[Economies of scale](06-Organizational-Structures-for-SRE.md#ref-id1396)
- CFOs, value of SRE to, [To the CFO](02-The-Value-of-Reliability.md#ref-id1077)
- change management

  - adaptive, [Adaptive Change Management](21-How-AI-Supports-SRE.md#ref-id2876)
  - risk management, [Change Management](17-Designing-for-Resilience.md#ref-chngman_rskman)-[Change Management](17-Designing-for-Resilience.md#ref-id2459)

    - change supervision, [Change Supervision](17-Designing-for-Resilience.md#ref-chngman_rskman_supv)-[Change Supervision](17-Designing-for-Resilience.md#ref-id2469)
    - defense in depth, [Defense in Depth](17-Designing-for-Resilience.md#ref-id2479)
    - multiple changes, [Change Concurrency](17-Designing-for-Resilience.md#ref-id2466)
    - progressive rollouts, [Progressive Rollout](17-Designing-for-Resilience.md#ref-chngman_rskman_progrol)-[Progressive Rollout](17-Designing-for-Resilience.md#ref-id2463)
    - reverting changes, [Safe Mitigations](17-Designing-for-Resilience.md#ref-chngman_rskman_rev)-[Safe Mitigations](17-Designing-for-Resilience.md#ref-id2472)
    - risk sensitivity, [Risk Tolerance](17-Designing-for-Resilience.md#ref-id2476)
- charter documents, [Team Design](06-Organizational-Structures-for-SRE.md#ref-id1404)
- charter template

  - SRE teams, [Mission](Appendix-B-SRE-Team-Charter-Template.md#ref-id2962)
  - team example, [Mission](Appendix-C-SRE-Team-Charter-Team-Example.md#ref-id2964)
- checksums, [Checksums](16-Data-Management.md#ref-chksms)-[Checksums](16-Data-Management.md#ref-id2344)

  - file corruption case study, [Checksums](16-Data-Management.md#ref-chksms_cs)-[Checksums](16-Data-Management.md#ref-id2341)
- churn, [Direct Costs](02-The-Value-of-Reliability.md#ref-id1085)
- Clang Static Analyzer, [Analysis of C++ code via Tricorder, Clang-Tidy, and Clang Static Analyzer](14-Testing.md#ref-id2234)
- Clang-Tidy, [Analysis of C++ code via Tricorder, Clang-Tidy, and Clang Static Analyzer](14-Testing.md#ref-id2232)
- client-focused change supervision, [Client-Focused Change Supervision](14-Testing.md#ref-id2160)

  - benefits, [Benefits Realized by Google](14-Testing.md#ref-id2176)
  - challenges, [Challenges with This Approach](14-Testing.md#ref-id2174)
  - implementation, [The simple approach](14-Testing.md#ref-id2165)
  - metrics discoverability, [Using This Data](14-Testing.md#ref-id2171)
  - rollout example, [An Example Rollout](14-Testing.md#ref-cfcs_rolotex)-[An Example Rollout](14-Testing.md#ref-id2162)
  - tracking through multiple hops, [Handling multiple hops](14-Testing.md#ref-id2168)
- client-side SLOs, [Client-Side SLOs](08-Service-Level-Objectives.md#ref-id1595)

  - addressing undefined denominators, [Undefined Denominators](08-Service-Level-Objectives.md#ref-csslo_undenom)-[Undefined Denominators](08-Service-Level-Objectives.md#ref-id1604)
  - high noise floor considerations, [High Noise Floor](08-Service-Level-Objectives.md#ref-csslo_nfc)-[High Noise Floor](08-Service-Level-Objectives.md#ref-id1601)
  - instrumentation, [Complex Instrumentation](08-Service-Level-Objectives.md#ref-id1597)
- client-side telemetry, [Client-Side Telemetry](09-Observability-and-Monitoring.md#ref-cstel)-[Client-Side Telemetry](09-Observability-and-Monitoring.md#ref-id1703)

  - advantages, [Why Client Monitoring](09-Observability-and-Monitoring.md#ref-cstel_adv)-[Why Client Monitoring](09-Observability-and-Monitoring.md#ref-id1704)
  - architecture, [Client Telemetry Architecture Overview](09-Observability-and-Monitoring.md#ref-id1707)
  - device considerations, [Device considerations](09-Observability-and-Monitoring.md#ref-cstel_arch_dev)
  - implementing, [Implementation](09-Observability-and-Monitoring.md#ref-id1705)
  - privacy and security, [Privacy and security in client telemetry collection](09-Observability-and-Monitoring.md#ref-id1712)
  - scaling, [Scaling](09-Observability-and-Monitoring.md#ref-cstel_scl)-[Scaling to the ecosystem](09-Observability-and-Monitoring.md#ref-id1715)
- cloud computing, [The Cloud Computing Era](03-Trends-in-Production.md#ref-cldcomp)-[The Cloud Computing Era](03-Trends-in-Production.md#ref-id1103)

  - capacity management, [Capacity Management 2.0](03-Trends-in-Production.md#ref-id1104)
  - distributed request tracing, [Distributed Tracing as a Critical Primitive](03-Trends-in-Production.md#ref-id1143)
  - managed services, [Managed Services and Open Standards](03-Trends-in-Production.md#ref-id1112)
  - observability, value of open approach to, [Democratization of Access](03-Trends-in-Production.md#ref-id1153)
  - open standards, [Managed Services and Open Standards](03-Trends-in-Production.md#ref-cldcmp_opstnd)-[Managed Services and Open Standards](03-Trends-in-Production.md#ref-id1114), [The Mythical Single Pane of Glass](03-Trends-in-Production.md#ref-id1141)
  - shared state, [Shared State](03-Trends-in-Production.md#ref-id1116)
  - shift of infrastructure to, [From Components to Context](03-Trends-in-Production.md#ref-id1140)
- cluster operating systems, Borg, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1164)
- cluster-level file systems, Colossus, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1167)
- collaboration, [SRE Is a Dedicated Voice for Reliability](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1000), [Collaboration](06-Organizational-Structures-for-SRE.md#ref-id1413)

  - incident response, [Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-colab_incidresp)-[Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-id1831)
  - product development, [Product Development](06-Organizational-Structures-for-SRE.md#ref-colab_proddev)-[Product Development](06-Organizational-Structures-for-SRE.md#ref-id1415)
  - product management, [SRE and Product Management](07-SRE-Engagement-Models.md#ref-id1537)
  - service lifecycle engagement, [Service Lifecycle Engagement](07-SRE-Engagement-Models.md#ref-cloab_srvlfeng)-[Service Lifecycle Engagement](07-SRE-Engagement-Models.md#ref-id1542)
  - SRE and development functions, [Outside SRE](04-The-Cultural-Context-of-SRE.md#ref-colab_sredev)-[Outside SRE](04-The-Cultural-Context-of-SRE.md#ref-id1232)
  - SRE engagement, [How SRE Collaborates with Its Partners](07-SRE-Engagement-Models.md#ref-id1534)
  - SRE engagement with development teams, [Effective Communication and Collaboration](07-SRE-Engagement-Models.md#ref-id1453)
  - within SRE organizations, [Within the broader SRE organization](04-The-Cultural-Context-of-SRE.md#ref-id1227)
  - SRE small teams, [Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-colabor)-[Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-id2917)
  - SRE-internal, [SRE-Internal Collaboration](06-Organizational-Structures-for-SRE.md#ref-colab_sreint)-[SRE-Internal Collaboration](06-Organizational-Structures-for-SRE.md#ref-id1421)
  - within teams, [Within a team](04-The-Cultural-Context-of-SRE.md#ref-id1223)
- Colossus (cluster-level file system), [Google’s Production Environment](03-Trends-in-Production.md#ref-id1166)
- communication, incident response, [Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-comms_incdntres)-[Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-id1832)
- complex adaptive system (see CAS)
- compliance, trends, [Digital Sovereignty and Embedded Compliance](03-Trends-in-Production.md#ref-id1198)
- compute abstraction, [Infrastructure Trends](03-Trends-in-Production.md#ref-id1123)
- confidence, assessing, [Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-conf_asing)-[Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-id1281)
- config as code, [Configuration basics](14-Testing.md#ref-id2128)
- configuration

  - drift, [Configuration drift](14-Testing.md#ref-id2139)
  - management, infrastructure improvements, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1049)
  - testing considerations, [Configuration basics](14-Testing.md#ref-conf_tstcons)-[Configuration basics](14-Testing.md#ref-id2133)
  - tests, [Configuration tests](14-Testing.md#ref-id2135)
- consensus-driven incident response, [Alternatives](10-Incident-Management-and-On-Call.md#ref-id1810)
- consistency, software engineering mindset, [A Software Engineering Approach to Operations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1004)
- consulting, SRE engagement scope, [Consulting](07-SRE-Engagement-Models.md#ref-id1475)
- consumer products, engagement model, [SRE for Consumers Versus Enterprises](07-SRE-Engagement-Models.md#ref-con_engmod)-[Organizing Teams](07-SRE-Engagement-Models.md#ref-id1497)
- context windows, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2740)
- continuous education, [Continuous education](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1372)

  - incident response training, [Training and Development](10-Incident-Management-and-On-Call.md#ref-id1840)
- continuous integration pipelines, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1185)
- continuous preparedness

  - hierarchy of production health, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1020)
  - incident response, [Continuous Preparedness](21-How-AI-Supports-SRE.md#ref-contprp_incidresp)-[Learning from Failure](21-How-AI-Supports-SRE.md#ref-id2871)
  - production health, [Continuous Preparedness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-conprep_prodhlth)-[Continuous Preparedness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1046)
- continuous profiling, observability, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1640)
- continuous training, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2734)
- Conway’s law, [The Social SDLC](19-SRE-at-the-Tipping-Point.md#ref-id2699)
- Cook, Richard, [How Complex Systems Fail](11-Learning-from-Incidents.md#ref-id1915)
- core competencies, SRE, [Identifying your target audiences and their training needs](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1347)
- cost-based view of ecosystem risks, [Probabilities](17-Designing-for-Resilience.md#ref-id2452)
- cost-effectiveness, incident hazard analysis, [Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1996)
- coupling, building platforms, [Abstractions and Coupling](18-Platform-Engineering-in-SRE.md#ref-id2631)
- criticality, traffic tagging, [Traffic Management and Tagging](15-Capacity-Planning.md#ref-id2266)
- Crowdstrike, software update incident response, [IT Disruptions After Crowdstrike Software Update](22-SRE-in-Diverse-Environments.md#ref-id2950)
- CUIs (critical user interactions), [Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-id1720)

  - supporting infrastructure, [Supporting infrastructure](09-Observability-and-Monitoring.md#ref-cuis_supinf)-[Supporting infrastructure](09-Observability-and-Monitoring.md#ref-id1738)
- CUJ (critical user journey), [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1557)

  - automated change supervision, [Automated CUJ change supervision](09-Observability-and-Monitoring.md#ref-cuj_acs)-[Automated CUJ change supervision](09-Observability-and-Monitoring.md#ref-id1729)
  - client experience monitoring, [Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-id1719)
  - CUJ-focused SLOs, [CUJ-focused SLOs](09-Observability-and-Monitoring.md#ref-cuj_cujslo)-[CUJ-focused SLOs](09-Observability-and-Monitoring.md#ref-id1732)
  - importance of, [Critical User Journeys](08-Service-Level-Objectives.md#ref-id1574)
  - incident response, [Response CUJs](17-Designing-for-Resilience.md#ref-cuj_incres)-[Response CUJs](17-Designing-for-Resilience.md#ref-id2587)

    - training, [Training and Practicing](17-Designing-for-Resilience.md#ref-cuj_incres_trn)-[Training and Practicing](17-Designing-for-Resilience.md#ref-id2590)
  - measuring experienced reliability, [Critical User Journeys](08-Service-Level-Objectives.md#ref-id1575)
  - supporting infrastructure, [Supporting infrastructure](09-Observability-and-Monitoring.md#ref-cuj_supinf)-[Supporting infrastructure](09-Observability-and-Monitoring.md#ref-id1739)
- cultural principles, [SRE Is a Dedicated Voice for Reliability](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1001)
- cultural tenets, production health, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1031)
- culture, [Key Elements of a Reliability-Focused Culture](04-The-Cultural-Context-of-SRE.md#ref-id1216)

  - (see also organizational culture)
  - importance for production health, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1029)
- customer data, managing, [Data Categorization](09-Observability-and-Monitoring.md#ref-custdat_man)-[Data Categorization](09-Observability-and-Monitoring.md#ref-id1753)
- customer-centric alerting, [The Motivation for Per-Customer Reliability](08-Service-Level-Objectives.md#ref-id1579)
- customer-centric monitoring, [Customer-Centric Monitoring](09-Observability-and-Monitoring.md#ref-id1718)

  - CUJ-focused SLOs, [CUJ-focused SLOs](09-Observability-and-Monitoring.md#ref-ccm_cujslo)-[CUJ-focused SLOs](09-Observability-and-Monitoring.md#ref-id1731)
  - measuring reliability, [Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-custcen_mon_rel)-[Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-id1724)
  - outage prevention and detection, [Defense in Depth](09-Observability-and-Monitoring.md#ref-id1726)

    - automated CUJ change supervision, [Automated CUJ change supervision](09-Observability-and-Monitoring.md#ref-ccm_opd_acuj)-[Automated CUJ change supervision](09-Observability-and-Monitoring.md#ref-id1728)
  - supporting infrastructure, [Supporting infrastructure](09-Observability-and-Monitoring.md#ref-ccm_supinf)-[Supporting infrastructure](09-Observability-and-Monitoring.md#ref-id1736)
- customers, value of SRE to, [To Customers](02-The-Value-of-Reliability.md#ref-cust_sre_valto)-[To Customers](02-The-Value-of-Reliability.md#ref-id1076)
- Cynefin framework, decision-making domains, [Complexity](18-Platform-Engineering-in-SRE.md#ref-cynfin_decmkdom)-[Complexity](18-Platform-Engineering-in-SRE.md#ref-id2618)
-->

## C

- 金丝雀测试，[金丝雀测试](14-testing.md#ref-cantst) - [金丝雀分析](14-testing.md#ref-id2149)。

  - 推出实例，[发布示例](14-testing.md#ref-cantst_rolutex) - [发布示例](14-testing.md#ref-id2164)
- 能力模型，[案例研究：大型金融服务公司](06-organizational-structures-for-sre.md#ref-id1441)
- 能力管理，[容量管理 2.0](03-trends-in-production.md#ref-id1105)

  - 基础设施的改进，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1052)
- 容量规划, [容量规划](15-capacity-planning.md#ref-capplnng)-[容量规划](15-capacity-planning.md#ref-id2247)

  - 加速器硬件，[利用率、效率与容量规划](20-how-sre-supports-ai.md#ref-id2803)

    - 集中式车队管理，[通过集中管理集群提高敏捷性](20-how-sre-supports-ai.md#ref-id2808)
    - 将使用作为衡量效率的尺度，[加速器利用率与损耗分析框架](20-how-sre-supports-ai.md#ref-cappln_acchrdw_ume) - [碎片化损失](20-how-sre-supports-ai.md#ref-id2805)
  - AI 系统，挑战，[可观测性与容量方面的实际挑战](20-how-sre-supports-ai.md#ref-id2778)
  - AI，Google 案例研究，[案例研究：面向 AI 时代的 Google 扩容实践](15-capacity-planning.md#ref-caplnan_ai_gogcs) - [经验教训](15-capacity-planning.md#ref-id2308)
  - 自动化，[容量规划自动化](20-how-sre-supports-ai.md#ref-id2811)
  - 由企业驱动，实施，[业务驱动的需求](15-capacity-planning.md#ref-capln_busdrv_impl) - [业务驱动的需求](15-capacity-planning.md#ref-id2259)
  - 能力隔离，[容量隔离与故障域](15-capacity-planning.md#ref-cappln_capiso) - [容量隔离与故障域](15-capacity-planning.md#ref-id2272)

    - 预测需求作为客户，[从客户角度看容量隔离](15-capacity-planning.md#ref-id2274)
    - 预测故障域，[故障域](15-capacity-planning.md#ref-capplnn_antfds)，[高级故障域](15-capacity-planning.md#ref-id2276)
    - [适度的容量隔离](15-capacity-planning.md#ref-id2273)
  - 需求预测，[需求预测](15-capacity-planning.md#ref-capppln_demfor) - [需求预测](15-capacity-planning.md#ref-id2254)
  - 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1015)
  - 效率考虑，[容量效率](15-capacity-planning.md#ref-caplng_effcons) - [容量效率](15-capacity-planning.md#ref-id2291)
  - Google 见案例研究，[案例研究：放弃原有计划（新冠疫情期间的 Google Meet）](15-capacity-planning.md#ref-caplnan_gogmetcs) - [经验教训](15-capacity-planning.md#ref-id2306)
  - 绿地 SRE 实施，[从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1303)
  - 铁三角形，[核心概念简介](15-capacity-planning.md#ref-id2249)
  - 服务中断和事件规划，[为服务中断和事件做好规划](15-capacity-planning.md#ref-capln_outincpln) - [为服务中断和事件做好规划](15-capacity-planning.md#ref-id2283)
  - 减轻超载，[过载缓解策略](15-capacity-planning.md#ref-id2277)
  - 过度供给，[容量效率](15-capacity-planning.md#ref-id2290)
  - 原则，[容量规划原则](15-capacity-planning.md#ref-capplanng_princpls) - [容量规划原则](15-capacity-planning.md#ref-id2310)
  - 概率预测，[量化不确定性](15-capacity-planning.md#ref-id2256)
  - 回收被困能力，[回收闲置容量](15-capacity-planning.md#ref-caplng_reclmstcap) - [回收闲置容量](15-capacity-planning.md#ref-id2303)
  - 减少[用工程手段减少容量规划工作](15-capacity-planning.md#ref-cappln_rednedf) - [用工程手段减少容量规划工作](15-capacity-planning.md#ref-id2248)的需要
  - 资源集成

    - 飞力，[Flex：Google 的资源池化系统](15-capacity-planning.md#ref-id2296)
    - 最高金额，[理论：峰值之和与总和的峰值](15-capacity-planning.md#ref-id2292)
  - 缩放复合服务，Flex，[扩展复合服务](15-capacity-planning.md#ref-caplng_sclcompsev_flx) - [统一抽象的价值](15-capacity-planning.md#ref-id2300)
  - 供应规划、实施[供给规划](15-capacity-planning.md#ref-capln_supln_impl) - [供给规划](15-capacity-planning.md#ref-id2263)
  - 交通管理，[流量管理与标记](15-capacity-planning.md#ref-caplnng_trafman) - [流量管理与标记](15-capacity-planning.md#ref-id2270)
  - 交通管理需求塑造，[缓冲区](15-capacity-planning.md#ref-capln_trfcman_demshp)-[缓冲区](15-capacity-planning.md#ref-id2281)
  - 交通管理超载减缓战略，[关键程度与负载卸载](15-capacity-planning.md#ref-capln_trfcman_olms) - [关键程度与负载卸载](15-capacity-planning.md#ref-id2279)
  - 交通要求，[理解流量需求](15-capacity-planning.md#ref-id2265)
- CapEx（资本支出），[容量管理 2.0](03-trends-in-production.md#ref-id1107)
- 职业管理

  - 自然减员和保留，[人员流失与留任](05-sre-hiring-training-and-career-management.md#ref-carman_attret) - [人员流失与留任](05-sre-hiring-training-and-career-management.md#ref-id1383)
  - SRE 集中制团队，[职业发展路径](06-organizational-structures-for-sre.md#ref-id1394)
  - 核心技能，[SRE 职业发展的关键](05-sre-hiring-training-and-career-management.md#ref-cman_cskil) - [团队合作](05-sre-hiring-training-and-career-management.md#ref-id1380)
  - 个人贡献者，[SRE 的个人贡献者职业路径](05-sre-hiring-training-and-career-management.md#ref-cman_ic) - [SRE 的个人贡献者职业路径](05-sre-hiring-training-and-career-management.md#ref-id1381)
- Carollo，Jeff，[测试入门](14-testing.md#ref-id2123) （中文（简体） ）。
- CAS （复杂的适应系统），[安全科学领域的理论研究](11-learning-from-incidents.md#ref-id1893)

  - 失败考虑，[复杂系统如何失效](11-learning-from-incidents.md#ref-cas_fcons) - [复杂系统如何失效](11-learning-from-incidents.md#ref-id1919)
  - 韧性, [关于韧性的四个概念](11-learning-from-incidents.md#ref-cas_resil)-[关于韧性的四个概念](11-learning-from-incidents.md#ref-id1923)
  - 瑞士奶酪模型，[瑞士奶酪模型](11-learning-from-incidents.md#ref-id1900)
- 连锁失败，[避免级联故障](17-designing-for-resilience.md#ref-id2529)
- CAST （基于系统理论的剖面分析），[CAST：回顾性事故分析](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1956)，[将 STPA 用于地图数据更新审批流程](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1973)

  - 优点，[为什么选择 CAST？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-castadvant) - [为什么选择 CAST？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2004)
  - 与 SRE 方法相对应，[传统 SRE 方法与 STPA、CAST 的对比](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2007)
  - Google 地图误名城市事件，[城市名称标注错误案例](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1986)。

    - 分析过程，[应用 CAST](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-cast_gmmnci_aproc) - [步骤 5：制定改进计划](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1992)
    - 根本原因, [城市名称标注错误案例](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-cast_gmmnci_rtcs)-[城市名称标注错误案例](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1988)
  - 向一个组织介绍，示范方法，[采用 CAST：突破传统做法](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-cast_introrg_demonst) - [效率](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2015)
  - 事后复盘, [CAST：一种新的复盘方法](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1983)
- 因果关系，[STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-cslfact) - [STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1951)
- 因果关系，危害分析，[步骤 4：构建因果场景](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1971)
- 因果关系模型，[运用 STPA 和 CAST 开展 SRE 安全工程](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1941)

  - 分析方法，[STPA 和 CAST：基于 STAMP 的分析方法](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-causmod_analysmeth) - [CAST：回顾性事故分析](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1957)
  - 线性事件链，[传统因果模型的局限](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-causmod_lce) - [传统因果模型的局限](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1947)
  - STAMP, [STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-causmods_stmp)-[STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1954)
- 集中式告警配置服务，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-cacs) - [基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1612)
- 集中组织，[集中式与分散式组织](06-organizational-structures-for-sre.md#ref-cenorg) - [规模经济](06-organizational-structures-for-sre.md#ref-id1396)
- CFOs，值 SRE 至[对首席财务官的价值](02-the-value-of-reliability.md#ref-id1077)
- 改革管理

  - 适应性，[自适应变更管理](21-how-ai-supports-sre.md#ref-id2876)
  - 风险管理，[变更管理](17-designing-for-resilience.md#ref-chngman_rskman) - [变更管理](17-designing-for-resilience.md#ref-id2459)

    - 更改监管，[变更监管](17-designing-for-resilience.md#ref-chngman_rskman_supv) - [变更监管](17-designing-for-resilience.md#ref-id2469)
    - 深度防御，[纵深防御](17-designing-for-resilience.md#ref-id2479)
    - 多个更改，[并发变更](17-designing-for-resilience.md#ref-id2466)
    - 渐进式发布，[渐进式发布](17-designing-for-resilience.md#ref-chngman_rskman_progrol) - [渐进式发布](17-designing-for-resilience.md#ref-id2463)
    - 恢复更改，[安全的缓解措施](17-designing-for-resilience.md#ref-chngman_rskman_rev) - [安全的缓解措施](17-designing-for-resilience.md#ref-id2472)
    - 风险敏感性，[风险承受能力](17-designing-for-resilience.md#ref-id2476)
- 包机文件，[团队设计](06-organizational-structures-for-sre.md#ref-id1404)
- 包机模板

  - SRE 团队，[使命](appendix-b-sre-team-charter-template.md#ref-id2962)
  - 团队实例，[使命](appendix-c-sre-team-charter-team-example.md#ref-id2964)
- 校验和，[校验和](16-data-management.md#ref-chksms) - [校验和](16-data-management.md#ref-id2344)

  - 反腐败案例研究，[校验和](16-data-management.md#ref-chksms_cs) - [校验和](16-data-management.md#ref-id2341)
- churn，[直接成本](02-the-value-of-reliability.md#ref-id1085) （中文（简体） ）。
- Clang 静态分析器，[通过 Tricorder、Clang-Tidy 和 Clang 静态分析器分析 C++ 代码](14-testing.md#ref-id2234)
- 克朗蒂迪，[通过 Tricorder、Clang-Tidy 和 Clang 静态分析器分析 C++ 代码](14-testing.md#ref-id2232)
- 以客户为重点的变革监督，[以客户端为中心的变更监管](14-testing.md#ref-id2160)

  - 福利，[Google 获得的收益](14-testing.md#ref-id2176)
  - 挑战，[这种方法面临的挑战](14-testing.md#ref-id2174)
  - 执行，[简单方法](14-testing.md#ref-id2165)
  - 测量可发现性，[使用这些数据](14-testing.md#ref-id2171)
  - 推出实例，[发布示例](14-testing.md#ref-cfcs_rolotex) - [发布示例](14-testing.md#ref-id2162)
  - 通过多跳跟踪，[处理多跳请求](14-testing.md#ref-id2168)
- 客户侧 SLO，[客户侧 SLO](08-service-level-objectives.md#ref-id1595)

  - 处理未定义分母，[分母未定义](08-service-level-objectives.md#ref-csslo_undenom) - [分母未定义](08-service-level-objectives.md#ref-id1604)
  - 高噪音地板考虑，[背景噪声过高](08-service-level-objectives.md#ref-csslo_nfc) - [背景噪声过高](08-service-level-objectives.md#ref-id1601)
  - 仪器，[复杂的监测埋点](08-service-level-objectives.md#ref-id1597)
- 客户端遥测，[客户端遥测](09-observability-and-monitoring.md#ref-cstel) - [客户端遥测](09-observability-and-monitoring.md#ref-id1703)

  - 优点，[为什么要监控客户端](09-observability-and-monitoring.md#ref-cstel_adv) - [为什么要监控客户端](09-observability-and-monitoring.md#ref-id1704)
  - 架构，[客户端遥测架构概览](09-observability-and-monitoring.md#ref-id1707)
  - 设备考虑，[设备方面的考虑](09-observability-and-monitoring.md#ref-cstel_arch_dev)
  - 实施，[实现方式](09-observability-and-monitoring.md#ref-id1705)
  - 隐私与安全，[客户端遥测数据采集中的隐私与安全](09-observability-and-monitoring.md#ref-id1712)
  - 缩放，[扩展规模](09-observability-and-monitoring.md#ref-cstel_scl) - [扩展到整个生态系统](09-observability-and-monitoring.md#ref-id1715)
- 云计算，[云计算时代](03-trends-in-production.md#ref-cldcomp) - [云计算时代](03-trends-in-production.md#ref-id1103)

  - 能力管理，[容量管理 2.0](03-trends-in-production.md#ref-id1104)
  - 分布式请求追踪，[分布式追踪这一关键基础能力](03-trends-in-production.md#ref-id1143)
  - 管理服务，[托管服务与开放标准](03-trends-in-production.md#ref-id1112)
  - 可观测性，开放方法的价值，[让更多人能够访问数据](03-trends-in-production.md#ref-id1153)
  - 开放标准，[托管服务与开放标准](03-trends-in-production.md#ref-cldcmp_opstnd) - [托管服务与开放标准](03-trends-in-production.md#ref-id1114)，[单一监控界面的迷思](03-trends-in-production.md#ref-id1141)
  - 共享状态，[共享状态](03-trends-in-production.md#ref-id1116)
  - （b） 基础设施向[从组件到使用场景](03-trends-in-production.md#ref-id1140)的转移
- 分组操作系统，Borg，[Google 的生产环境](03-trends-in-production.md#ref-id1164)
- 集群级文件系统，Colosus，[Google 的生产环境](03-trends-in-production.md#ref-id1167)
- 协作，[SRE 专注于为可靠性发声](01-introduction-modeling-what-we-do-and-why.md#ref-id1000)，[协作](06-organizational-structures-for-sre.md#ref-id1413)

  - 事件响应, [协作与沟通](10-incident-management-and-on-call.md#ref-colab_incidresp)-[协作与沟通](10-incident-management-and-on-call.md#ref-id1831)
  - 产品开发，[产品开发](06-organizational-structures-for-sre.md#ref-colab_proddev) - [产品开发](06-organizational-structures-for-sre.md#ref-id1415)
  - 产品管理，[SRE 与产品管理](07-sre-engagement-models.md#ref-id1537)
  - 服务生命周期约定，[贯穿服务生命周期的协作](07-sre-engagement-models.md#ref-cloab_srvlfeng) - [贯穿服务生命周期的协作](07-sre-engagement-models.md#ref-id1542)
  - SRE 和发展功能，[SRE 组织以外](04-the-cultural-context-of-sre.md#ref-colab_sredev) - [SRE 组织以外](04-the-cultural-context-of-sre.md#ref-id1232)
  - SRE 参与，[SRE 如何与合作方协作](07-sre-engagement-models.md#ref-id1534)
  - SRE 与发展团队的接触，[有效沟通与协作](07-sre-engagement-models.md#ref-id1453)
  - SRE 个组织内部，[整个 SRE 组织内部](04-the-cultural-context-of-sre.md#ref-id1227)
  - SRE 小队，[提高个人工作效率](22-sre-in-diverse-environments.md#ref-colabor) - [提高个人工作效率](22-sre-in-diverse-environments.md#ref-id2917)
  - SRE- 内部，[SRE 内部协作](06-organizational-structures-for-sre.md#ref-colab_sreint) - [SRE 内部协作](06-organizational-structures-for-sre.md#ref-id1421)
  - [团队内部](04-the-cultural-context-of-sre.md#ref-id1223) 团队内部
- Colosus（集群级文件系统），[Google 的生产环境](03-trends-in-production.md#ref-id1166)
- 通信，事件响应，[协作与沟通](10-incident-management-and-on-call.md#ref-comms_incdntres) - [协作与沟通](10-incident-management-and-on-call.md#ref-id1832)
- 复杂的适应系统（见 CAS）
- 遵约，趋势，[数字主权与内嵌式合规](03-trends-in-production.md#ref-id1198)
- 计算抽象，[基础设施的发展趋势](03-trends-in-production.md#ref-id1123)
- 信心，评估，[通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-conf_asing) - [通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-id1281)
- 配置为代码，[配置基础](14-testing.md#ref-id2128)
- 配置

  - 漂流，[配置漂移](14-testing.md#ref-id2139)
  - 管理、基础设施的改进，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1049)
  - 测试考虑，[配置基础](14-testing.md#ref-conf_tstcons)-[配置基础](14-testing.md#ref-id2133)
  - 测试，[配置测试](14-testing.md#ref-id2135)
- 协商一致驱动 事件响应，[替代方案](10-incident-management-and-on-call.md#ref-id1810)
- 一致性，软件工程 心态，[用软件工程方法解决运维问题](01-introduction-modeling-what-we-do-and-why.md#ref-id1004)
- 咨询，SRE 参与范围，[咨询型](07-sre-engagement-models.md#ref-id1475)
- 消费品，参与模式，[面向消费者和企业的 SRE 有何不同](07-sre-engagement-models.md#ref-con_engmod)-[团队组织方式](07-sre-engagement-models.md#ref-id1497)
- 上下文窗口，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2740)
- 继续教育，[持续教育](05-sre-hiring-training-and-career-management.md#ref-id1372)

  - 事件响应 培训，[培训与发展](10-incident-management-and-on-call.md#ref-id1840)
- 连续集成管道，[Google 的生产环境](03-trends-in-production.md#ref-id1185)
- 持续准备

  - 生产卫生等级，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1020)
  - 事件响应, [持续准备](21-how-ai-supports-sre.md#ref-contprp_incidresp)-[从失败中学习](21-how-ai-supports-sre.md#ref-id2871)
  - 生产健康，[持续准备](01-introduction-modeling-what-we-do-and-why.md#ref-conprep_prodhlth) - [持续准备](01-introduction-modeling-what-we-do-and-why.md#ref-id1046)
- 持续剖面分析，可观测性，[可观测性与监控](09-observability-and-monitoring.md#ref-id1640)
- 持续培训，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2734)
- Conway 的律法，[软件开发生命周期中的社会因素](19-sre-at-the-tipping-point.md#ref-id2699)
- Cook，Richard，[复杂系统如何失效](11-learning-from-incidents.md#ref-id1915)
- 核心能力，SRE，[明确培训对象及其需求](05-sre-hiring-training-and-career-management.md#ref-id1347)
- 基于成本的生态系统风险观点，[概率](17-designing-for-resilience.md#ref-id2452)
- （a）成本效益、事件危害分析，[为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1996)
- 组合，建设平台，[抽象与耦合](18-platform-engineering-in-sre.md#ref-id2631)
- 临界，交通标记，[流量管理与标记](15-capacity-planning.md#ref-id2266)
- 人群冲击，软件更新事件响应，[CrowdStrike 软件更新引发的 IT 服务中断](22-sre-in-diverse-environments.md#ref-id2950)
- CUIs （关键用户交互），[衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-id1720)

  - 支持基础设施，[配套基础设施](09-observability-and-monitoring.md#ref-cuis_supinf) - [配套基础设施](09-observability-and-monitoring.md#ref-id1738)
- CUJ （关键用户路径），[SLO 基础](08-service-level-objectives.md#ref-id1557)

  - 自动更改监督，[自动监管关键用户路径的变化](09-observability-and-monitoring.md#ref-cuj_acs) - [自动监管关键用户路径的变化](09-observability-and-monitoring.md#ref-id1729)
  - 客户经验监控，[衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-id1719)
  - CUJ- 聚焦 SLO，[以关键用户路径为中心的 SLO](09-observability-and-monitoring.md#ref-cuj_cujslo) - [以关键用户路径为中心的 SLO](09-observability-and-monitoring.md#ref-id1732)
  - 重要，[关键用户路径](08-service-level-objectives.md#ref-id1574)
  - 事件响应, [事件响应中的关键用户路径](17-designing-for-resilience.md#ref-cuj_incres)-[事件响应中的关键用户路径](17-designing-for-resilience.md#ref-id2587)

    - 培训，[培训与演练](17-designing-for-resilience.md#ref-cuj_incres_trn) - [培训与演练](17-designing-for-resilience.md#ref-id2590)
  - 测量经验的可靠性，[关键用户路径](08-service-level-objectives.md#ref-id1575)
  - 支持基础设施，[配套基础设施](09-observability-and-monitoring.md#ref-cuj_supinf) - [配套基础设施](09-observability-and-monitoring.md#ref-id1739)
- 文化原则，[SRE 专注于为可靠性发声](01-introduction-modeling-what-we-do-and-why.md#ref-id1001)
- 文化信条、生产卫生，[社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1031)
- 文化，[重视可靠性的文化有哪些关键要素](04-the-cultural-context-of-sre.md#ref-id1216)号

  - （另见组织文化）
  - [社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1029)
- 客户数据，管理，[数据分类](09-observability-and-monitoring.md#ref-custdat_man) - [数据分类](09-observability-and-monitoring.md#ref-id1753)
- 以客户为中心告警，[为什么要衡量单个客户体验到的可靠性](08-service-level-objectives.md#ref-id1579)
- 以客户为中心的监控，[以客户为中心的监控](09-observability-and-monitoring.md#ref-id1718)

  - CUJ- 聚焦 SLO，[以关键用户路径为中心的 SLO](09-observability-and-monitoring.md#ref-ccm_cujslo) - [以关键用户路径为中心的 SLO](09-observability-and-monitoring.md#ref-id1731)
  - 可靠性测量，[衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-custcen_mon_rel) - [衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-id1724)
  - 服务中断 预防和检测，[纵深防御](09-observability-and-monitoring.md#ref-id1726)

    - 自动 CUJ 更改监管，[自动监管关键用户路径的变化](09-observability-and-monitoring.md#ref-ccm_opd_acuj) - [自动监管关键用户路径的变化](09-observability-and-monitoring.md#ref-id1728)
  - 支持基础设施，[配套基础设施](09-observability-and-monitoring.md#ref-ccm_supinf) - [配套基础设施](09-observability-and-monitoring.md#ref-id1736)
- 客户，SRE 至[对客户的价值](02-the-value-of-reliability.md#ref-cust_sre_valto) - [对客户的价值](02-the-value-of-reliability.md#ref-id1076)
- Cynefin 框架，决策领域，[复杂性](18-platform-engineering-in-sre.md#ref-cynfin_decmkdom) - [复杂性](18-platform-engineering-in-sre.md#ref-id2618)

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## D

- dashboards

  - creating automatically, [From Investigation to Automatic Mitigation](09-Observability-and-Monitoring.md#ref-id1665)
  - templates, [From Manual to Out-of-the-Box Dashboards](09-Observability-and-Monitoring.md#ref-dshbrdtemp_observ)-[From Manual to Out-of-the-Box Dashboards](09-Observability-and-Monitoring.md#ref-id1659)
- data

  - categorization, [Data Categorization](09-Observability-and-Monitoring.md#ref-dat_cata)-[Data Categorization](09-Observability-and-Monitoring.md#ref-id1752)
  - Google approach to retention, [Google’s Strategic Approach to Data Retention](09-Observability-and-Monitoring.md#ref-dat_gogappret)-[Google’s Strategic Approach to Data Retention](09-Observability-and-Monitoring.md#ref-id1743)
  - inconsistencies, causes, [Application-level verification](16-Data-Management.md#ref-id2345)
  - observability, value versus cost, [Observability Data—Value Versus Cost](09-Observability-and-Monitoring.md#ref-dat_obsrv_valvcst)-[Adapting for the Future](09-Observability-and-Monitoring.md#ref-id1748)
  - regulatory compliance, [Observability Data: Privacy, Compliance and Security Concerns](09-Observability-and-Monitoring.md#ref-id1750), [Compliance by Design](09-Observability-and-Monitoring.md#ref-dat_comp)-[Encrypted data](09-Observability-and-Monitoring.md#ref-id1757)
- data classification, [Data Classification](16-Data-Management.md#ref-id2326)

  - high-value personal data, [High-Value Personal Data](16-Data-Management.md#ref-datcls_hvpd)-[High-Value Personal Data](16-Data-Management.md#ref-id2333)
  - original data compared to derived data, [Original Data Versus Derived Data](16-Data-Management.md#ref-datcls_odvdd)-[Original Data Versus Derived Data](16-Data-Management.md#ref-id2328), [Identifiable Versus Nonidentifiable Data](16-Data-Management.md#ref-id2330)
- data ingestion, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1204)
- data integrity, [The Hierarchy of Data Needs](16-Data-Management.md#ref-datint)-[Data Integrity](16-Data-Management.md#ref-id2336)

  - application-level verification, [Application-level verification](16-Data-Management.md#ref-datint_applvlverif)-[Application-level verification](16-Data-Management.md#ref-id2347)
  - checksums, [Checksums](16-Data-Management.md#ref-datint_chksms)-[Checksums](16-Data-Management.md#ref-id2343)
  - consistency, [Consistency checks](16-Data-Management.md#ref-id2338)
  - resiliency, [Data resiliency](16-Data-Management.md#ref-id2337)
- data lakes, observability, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1642)
- data management

  - backup plans, [Creating a Backup Plan](16-Data-Management.md#ref-id2407)

    - configuration, [Decide on the Backup Configuration for Each Bucket](16-Data-Management.md#ref-id2415)
    - data source catalog, [Classify Your Data Sources](16-Data-Management.md#ref-id2411)
    - implementing, [Implement the Backup Plan](16-Data-Management.md#ref-id2422)
    - lifecycle components, [The Planning Framework](16-Data-Management.md#ref-id2409)
    - setting objectives, [Set the Objectives for Each Bucket](16-Data-Management.md#ref-id2413)
    - writing, [Write the Backup Plan](16-Data-Management.md#ref-datman_bkpn_wrt)-[Write the Backup Plan](16-Data-Management.md#ref-id2420)
  - backups

    - smart compared to simple, [Smart or Simple?](16-Data-Management.md#ref-datman_smrtvsimp)-[Smart or Simple?](16-Data-Management.md#ref-id2400)
    - types, [Full backups](16-Data-Management.md#ref-datman_bckups_typ)-[Differential backups](16-Data-Management.md#ref-id2398)
  - change management, [Progressive Rollout](17-Designing-for-Resilience.md#ref-id2460)
  - data availability, [Data Availability](16-Data-Management.md#ref-datman_dataval)-[Data Availability](16-Data-Management.md#ref-id2358)
  - data classification, [Data Classification](16-Data-Management.md#ref-id2325)

    - high-value personal data, [High-Value Personal Data](16-Data-Management.md#ref-datman_datcls_hvpd)-[High-Value Personal Data](16-Data-Management.md#ref-id2332)
    - identifiable data compared to nonidentifiable data, [Identifiable Versus Nonidentifiable Data](16-Data-Management.md#ref-id2329)
    - original data compared to derived data, [Original Data Versus Derived Data](16-Data-Management.md#ref-datman_datcls_odvdd)-[Original Data Versus Derived Data](16-Data-Management.md#ref-id2327)
  - data efficiency, [Data Efficiency](16-Data-Management.md#ref-datman_dateff)-[Striping data across regions](16-Data-Management.md#ref-id2361)
  - ethics, [Ethical Concerns](16-Data-Management.md#ref-datman_eth)
  - failure scenario defenses

    - hardware failures, [Data Unavailability or Loss Due to Hardware Failure](16-Data-Management.md#ref-datman_fsdef_hdf)-[Data Unavailability or Loss Due to Hardware Failure](16-Data-Management.md#ref-id2368)
    - operator error or malice, [Operator Error or Malicious Action](16-Data-Management.md#ref-id2364)
    - region failures, [Data Unavailability or Loss Due to Region Failure](16-Data-Management.md#ref-id2369)
    - software bugs, [Bad Data Written by Applications](16-Data-Management.md#ref-id2365)
    - storage system corruption, [Data Destroyed or Corrupted by a Storage System](16-Data-Management.md#ref-id2366)
  - failure scenarios, [What Failure Scenarios Do You Need to Consider?](16-Data-Management.md#ref-id2363)
  - hierarchy of data needs, [The Hierarchy of Data Needs](16-Data-Management.md#ref-id2334)
  - infrastructure improvements, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1051)
  - legal issues

    - data residency, [Data residency](16-Data-Management.md#ref-id2318)
    - data retention, [Data retention](16-Data-Management.md#ref-id2312)
    - data usage, [Restrictions on usage of data](16-Data-Management.md#ref-datman_legiss_datus)-[Restrictions on usage of data](16-Data-Management.md#ref-id2322)
    - user age, [Age of your users](16-Data-Management.md#ref-id2311)
  - PITR (point-in-time-recovery), [Point-in-Time Recovery](16-Data-Management.md#ref-id2392)
  - restore policy, creating, [Creating a Data Recovery Policy](16-Data-Management.md#ref-datman_restpol_creat)-[Creating a Data Recovery Policy](16-Data-Management.md#ref-id2425)
  - restores, testing, [Restore Testing](16-Data-Management.md#ref-datman_rest_tst)-[Restore Testing](16-Data-Management.md#ref-id2404), [Decide How You Will Perform Restore Testing](16-Data-Management.md#ref-id2416)
  - SLOs, [SLOs](16-Data-Management.md#ref-datman_slo)-[Restore Time Objective](16-Data-Management.md#ref-id2374)

    - Restore Window Objective (RWO), [Restore Window Objective (RWO)](16-Data-Management.md#ref-datman_slo_rwo)-[Restore Window Objective (RWO)](16-Data-Management.md#ref-id2376)
  - snapshots compared to backups, [Snapshots Versus Backups](16-Data-Management.md#ref-datman_snpsts_bcup)-[Snapshots Versus Backups](16-Data-Management.md#ref-id2389)
- data processing, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1205)
- data replication, [Replication](16-Data-Management.md#ref-id2378)

  - asynchronous replication, [Considerations When Deciding Whether to Use Replication](16-Data-Management.md#ref-id2383)
  - handling replica loss, [Single-leader topologies](16-Data-Management.md#ref-adtrep_replos_sinldr)-[Single-leader topologies](16-Data-Management.md#ref-id2385)
  - implementation considerations, [Considerations When Deciding Whether to Use Replication](16-Data-Management.md#ref-datrep_impcons)-[Considerations When Deciding Whether to Use Replication](16-Data-Management.md#ref-id2384)
  - multileader topology, [Considerations When Deciding Whether to Use Replication](16-Data-Management.md#ref-id2381)
  - single-leader topology, [Considerations When Deciding Whether to Use Replication](16-Data-Management.md#ref-id2380)
  - synchronous replication, [Considerations When Deciding Whether to Use Replication](16-Data-Management.md#ref-id2382)
- data security, [The Hierarchy of Data Needs](16-Data-Management.md#ref-id2335), [Data Security](16-Data-Management.md#ref-id2349)

  - data access considerations, [Data access](16-Data-Management.md#ref-datsec_datacc)-[Data access](16-Data-Management.md#ref-id2352)
  - test data considerations, [Test data](16-Data-Management.md#ref-id2353)
- data sources, observability, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1635)
- databases, Spanner, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1170)
- datacenters, large-scale fault-tolerance scenarios, [Modeling Large-Scale Outages](14-Testing.md#ref-id2197)
- debugging

  - production scaling issues, [Production Debugging](19-SRE-at-the-Tipping-Point.md#ref-id2713)
  - as training, [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1358)
- decentralized organization, [Centralization Versus Decentralization](06-Organizational-Structures-for-SRE.md#ref-decenorg)-[Economies of scale](06-Organizational-Structures-for-SRE.md#ref-id1397)
- decision-making domains, [Complexity](18-Platform-Engineering-in-SRE.md#ref-decmakdoms)-[Complexity](18-Platform-Engineering-in-SRE.md#ref-id2619)
- defense in depth, [Limits of Traditional Causality Models](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1942), [Defense in Depth](17-Designing-for-Resilience.md#ref-id2480)

  - Swiss cheese model, [The Swiss Cheese Model](11-Learning-from-Incidents.md#ref-id1903)
- demand forecasting, [Demand Forecasting](15-Capacity-Planning.md#ref-demforcst)-[Demand Forecasting](15-Capacity-Planning.md#ref-id2255)
- dependency management, [Dependency Management](17-Designing-for-Resilience.md#ref-id2483)

  - controls, [Representations and Controls](17-Designing-for-Resilience.md#ref-id2486)
  - dependency failures, [Resilience to Dependency Failures](17-Designing-for-Resilience.md#ref-id2496)
  - fallback availability, [Managing Fallbacks](17-Designing-for-Resilience.md#ref-id2502)
  - system representation, [Representations and Controls](17-Designing-for-Resilience.md#ref-depman_sysrep)-[Representations and Controls](17-Designing-for-Resilience.md#ref-id2491)
- dependency modeling, [Representations and Controls](17-Designing-for-Resilience.md#ref-depmod)-[Representations and Controls](17-Designing-for-Resilience.md#ref-id2492)
- dependency relationships, attributes, [Representations and Controls](17-Designing-for-Resilience.md#ref-id2488)
- dependents, risk management, [Defense of Dependents](17-Designing-for-Resilience.md#ref-dep_rskmanag)-[Defense of Dependents](17-Designing-for-Resilience.md#ref-id2499)
- deployments

  - automated, [Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1299)
  - fixed-cadence compared to SLO-gated, [From cadenced deployments to SLO-gated deployments](04-The-Cultural-Context-of-SRE.md#ref-id1311)
  - models, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1208)
- developer platform, Boq, [Platformization](03-Trends-in-Production.md#ref-id1193)
- development

  - Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1016)
  - products, collaboration, [Product Development](06-Organizational-Structures-for-SRE.md#ref-dev_prod_cloab)-[Product Development](06-Organizational-Structures-for-SRE.md#ref-id1417)
- devices, client telemetry, [Device considerations](09-Observability-and-Monitoring.md#ref-dev_clntel)-[Device considerations](09-Observability-and-Monitoring.md#ref-id1711)
- DevOps, [SRE Is a Dedicated Voice for Reliability](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1069)

  - shift left principle, [Platforms as Ecosystems](18-Platform-Engineering-in-SRE.md#ref-id2651)
- Dickerson, Mikey, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1007)
- Dickerson’s hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-dichosr)-[What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1018)
- differential backups, [Differential backups](16-Data-Management.md#ref-id2397)
- Digital Markets Act (DMA), [Restrictions on usage of data](16-Data-Management.md#ref-id2320)
- digital sovereignty, [Infrastructure Trends](03-Trends-in-Production.md#ref-id1126), [Digital Sovereignty and Embedded Compliance](03-Trends-in-Production.md#ref-id1197), [Data residency](16-Data-Management.md#ref-id2319)
- DiRT (Disaster Resilience Testing), [Training and Development](10-Incident-Management-and-On-Call.md#ref-id1835), [Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1995), [Introduction to DiRT](14-Testing.md#ref-dirtovrvw)-[Introduction to DiRT](14-Testing.md#ref-id2155)

  - service-level resilience testing, [Modeling service-level tests](14-Testing.md#ref-dirt_serlevres)-[Modeling service-level tests](14-Testing.md#ref-id2157)
- disaster recovery, [Snapshots Versus Backups](16-Data-Management.md#ref-id2388)

  - (see also backups; restores, testing; snapshots compared to backups)
- distributed request tracing, [Distributed Tracing as a Critical Primitive](03-Trends-in-Production.md#ref-id1144)
- DMA (Digital Markets Act), [Restrictions on usage of data](16-Data-Management.md#ref-id2321)
- documentation

  - team charters, [Team Design](06-Organizational-Structures-for-SRE.md#ref-id1405)
  - value of, [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1360)
- DORA, [DORA’s Findings on Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-dora)-[DORA’s Findings on Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-id1250)

  - benefits of healthy culture, [The Empirical Link: Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-dora_benhlth)-[SRE Practices, Reliability, and Practitioner Well-Being](04-The-Cultural-Context-of-SRE.md#ref-id1260)
  - culture and performance, [The Empirical Link: Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-id1252)
  - getting stakeholder buy-in, [Getting Executive Support](04-The-Cultural-Context-of-SRE.md#ref-id1316)
- downtime, cost of, [Opportunity Costs](02-The-Value-of-Reliability.md#ref-id1088)
- Drucker, Peter, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1025)
- dynamic dashboard templates, [From Manual to Out-of-the-Box Dashboards](09-Observability-and-Monitoring.md#ref-ddshtmp)-[From Manual to Out-of-the-Box Dashboards](09-Observability-and-Monitoring.md#ref-id1657)
- dynamic testing, [Configuration tests](14-Testing.md#ref-id2138)
-->

## D

- 仪表板

  - 自动创建，[从排查问题到自动缓解故障](09-observability-and-monitoring.md#ref-id1665)
  - 模板，[从手工搭建到开箱即用的仪表盘](09-observability-and-monitoring.md#ref-dshbrdtemp_observ) - [从手工搭建到开箱即用的仪表盘](09-observability-and-monitoring.md#ref-id1659)
- 数据

  - 分类，[数据分类](09-observability-and-monitoring.md#ref-dat_cata) - [数据分类](09-observability-and-monitoring.md#ref-id1752)
  - Google 保留办法，[Google 的数据保留策略](09-observability-and-monitoring.md#ref-dat_gogappret) - [Google 的数据保留策略](09-observability-and-monitoring.md#ref-id1743)
  - 不一致，原因，[应用层验证](16-data-management.md#ref-id2345)
  - 可观测性，价值与成本，[可观测性数据的价值与成本](09-observability-and-monitoring.md#ref-dat_obsrv_valvcst) - [适应未来的需求](09-observability-and-monitoring.md#ref-id1748)
  - 遵守规章，[可观测性数据涉及的隐私、合规与安全问题](09-observability-and-monitoring.md#ref-id1750)，[在设计中落实合规要求](09-observability-and-monitoring.md#ref-dat_comp)-[加密数据](09-observability-and-monitoring.md#ref-id1757)
- 数据分类，[数据分类](16-data-management.md#ref-id2326)

  - 高值个人数据，[高价值个人数据](16-data-management.md#ref-datcls_hvpd) - [高价值个人数据](16-data-management.md#ref-id2333)
  - 原始数据与衍生数据比较，[原始数据与衍生数据](16-data-management.md#ref-datcls_odvdd) - [原始数据与衍生数据](16-data-management.md#ref-id2328)，[可识别与不可识别的数据](16-data-management.md#ref-id2330)
- 数据摄入，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1204)
- 数据完整性，[数据需求的层次](16-data-management.md#ref-datint) - [数据完整性](16-data-management.md#ref-id2336)

  - 应用级别验证，[应用层验证](16-data-management.md#ref-datint_applvlverif) - [应用层验证](16-data-management.md#ref-id2347)
  - 校验和，[校验和](16-data-management.md#ref-datint_chksms) - [校验和](16-data-management.md#ref-id2343)
  - 一致性，[一致性检查](16-data-management.md#ref-id2338)
  - 复原，[数据韧性](16-data-management.md#ref-id2337)
- 数据湖，可观测性，[可观测性与监控](09-observability-and-monitoring.md#ref-id1642)
- 数据管理

  - 备份计划，[制定备份计划](16-data-management.md#ref-id2407)

    - 配置，[为每类数据确定备份配置](16-data-management.md#ref-id2415)
    - 数据源目录，[对数据源进行分类](16-data-management.md#ref-id2411)
    - 实施，[实施备份计划](16-data-management.md#ref-id2422)
    - 生命周期组件，[规划框架](16-data-management.md#ref-id2409)
    - 设定目标，[为每类数据设定目标](16-data-management.md#ref-id2413)
    - 写作，[编写备份计划](16-data-management.md#ref-datman_bkpn_wrt) - [编写备份计划](16-data-management.md#ref-id2420)
  - 备份

    - 智能比简单，[智能还是简单？](16-data-management.md#ref-datman_smrtvsimp) - [智能还是简单？](16-data-management.md#ref-id2400)
    - 类型，[全量备份](16-data-management.md#ref-datman_bckups_typ) - [差异备份](16-data-management.md#ref-id2398)
  - 变更管理，[渐进式发布](17-designing-for-resilience.md#ref-id2460)
  - 数据 可用性，[数据可用性](16-data-management.md#ref-datman_dataval) - [数据可用性](16-data-management.md#ref-id2358)
  - 数据分类，[数据分类](16-data-management.md#ref-id2325)

    - 高值个人数据，[高价值个人数据](16-data-management.md#ref-datman_datcls_hvpd) - [高价值个人数据](16-data-management.md#ref-id2332)
    - 与不可识别数据相比可识别数据，[可识别与不可识别的数据](16-data-management.md#ref-id2329)
    - 原始数据与衍生数据比较，[原始数据与衍生数据](16-data-management.md#ref-datman_datcls_odvdd) - [原始数据与衍生数据](16-data-management.md#ref-id2327)
  - 数据效率，[数据效率](16-data-management.md#ref-datman_dateff) - [跨区域数据条带化](16-data-management.md#ref-id2361)
  - 道德，[伦理问题](16-data-management.md#ref-datman_eth)
  - 失败情景辩护

    - 硬件故障，[硬件故障导致数据不可用或丢失](16-data-management.md#ref-datman_fsdef_hdf) - [硬件故障导致数据不可用或丢失](16-data-management.md#ref-id2368)
    - 操作员错误或恶意，[操作人员失误或恶意操作](16-data-management.md#ref-id2364)
    - 区域失败，[区域故障导致数据不可用或丢失](16-data-management.md#ref-id2369)
    - 软件错误，[应用程序写入错误数据](16-data-management.md#ref-id2365)
    - 存储系统腐败，[存储系统破坏或损坏数据](16-data-management.md#ref-id2366)
  - 失败情况，[需要考虑哪些故障场景？](16-data-management.md#ref-id2363)
  - 数据需求等级，[数据需求的层次](16-data-management.md#ref-id2334)
  - 基础设施的改进，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1051)
  - 法律问题

    - 数据驻留情况，[数据驻留](16-data-management.md#ref-id2318)
    - 数据保留，[数据保留](16-data-management.md#ref-id2312)
    - 数据使用，[数据使用限制](16-data-management.md#ref-datman_legiss_datus) - [数据使用限制](16-data-management.md#ref-id2322)
    - 用户年龄，[用户年龄](16-data-management.md#ref-id2311)
  - PITR （点-时-时回收），[按时间点恢复](16-data-management.md#ref-id2392)
  - 恢复策略，创建，[制定数据恢复策略](16-data-management.md#ref-datman_restpol_creat) - [制定数据恢复策略](16-data-management.md#ref-id2425)
  - 恢复、测试、[恢复测试](16-data-management.md#ref-datman_rest_tst)-[恢复测试](16-data-management.md#ref-id2404)、[确定恢复测试的执行方式](16-data-management.md#ref-id2416)
  - SLO, [服务等级目标](16-data-management.md#ref-datman_slo)-[恢复时间目标](16-data-management.md#ref-id2374)

    - 恢复窗口目标 （RWO），[恢复窗口目标（RWO）](16-data-management.md#ref-datman_slo_rwo) - [恢复窗口目标（RWO）](16-data-management.md#ref-id2376)
  - 与备份相比的快照，[快照与备份](16-data-management.md#ref-datman_snpsts_bcup) - [快照与备份](16-data-management.md#ref-id2389)
- 数据处理，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1205)
- 数据复制，[复制](16-data-management.md#ref-id2378)

  - （a） 同步复制，[决定是否使用复制时的考虑因素](16-data-management.md#ref-id2383)
  - 处理复制品损失，[单主拓扑](16-data-management.md#ref-adtrep_replos_sinldr) - [单主拓扑](16-data-management.md#ref-id2385)
  - 执行方面的考虑，[决定是否使用复制时的考虑因素](16-data-management.md#ref-datrep_impcons)-[决定是否使用复制时的考虑因素](16-data-management.md#ref-id2384)
  - 多铅地形学，[决定是否使用复制时的考虑因素](16-data-management.md#ref-id2381)
  - 单领地形学，[决定是否使用复制时的考虑因素](16-data-management.md#ref-id2380)
  - 同步复制，[决定是否使用复制时的考虑因素](16-data-management.md#ref-id2382)
- 数据安全，[数据需求的层次](16-data-management.md#ref-id2335)，[数据安全性](16-data-management.md#ref-id2349)

  - 数据存取考虑因素，[数据访问](16-data-management.md#ref-datsec_datacc)-[数据访问](16-data-management.md#ref-id2352)
  - 测试数据考虑因素，[测试数据](16-data-management.md#ref-id2353)
- 数据来源，可观测性，[可观测性与监控](09-observability-and-monitoring.md#ref-id1635)
- 数据库，Spanner，[Google 的生产环境](03-trends-in-production.md#ref-id1170)
- 数据中心，大规模过失容忍设想，[模拟大规模服务中断](14-testing.md#ref-id2197)
- 调试

  - 生产规模问题，[生产环境调试](19-sre-at-the-tipping-point.md#ref-id2713)
  - 培训，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1358)
- 分散组织，[集中式与分散式组织](06-organizational-structures-for-sre.md#ref-decenorg) - [规模经济](06-organizational-structures-for-sre.md#ref-id1397)
- 决策领域，[复杂性](18-platform-engineering-in-sre.md#ref-decmakdoms) - [复杂性](18-platform-engineering-in-sre.md#ref-id2619)
- 防御深度，[传统因果模型的局限](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1942)，[纵深防御](17-designing-for-resilience.md#ref-id2480)

  - 瑞士奶酪模型，[瑞士奶酪模型](11-learning-from-incidents.md#ref-id1903)
- 需求预测，[需求预测](15-capacity-planning.md#ref-demforcst) - [需求预测](15-capacity-planning.md#ref-id2255)
- 扶养管理，[依赖管理](17-designing-for-resilience.md#ref-id2483)

  - 控制，[表示方式与控制措施](17-designing-for-resilience.md#ref-id2486)
  - 依赖失败，[应对依赖项故障的韧性](17-designing-for-resilience.md#ref-id2496)
  - 倒计时 可用性，[管理回退方案](17-designing-for-resilience.md#ref-id2502)
  - 系统代表，[表示方式与控制措施](17-designing-for-resilience.md#ref-depman_sysrep) - [表示方式与控制措施](17-designing-for-resilience.md#ref-id2491)
- 依赖模型，[表示方式与控制措施](17-designing-for-resilience.md#ref-depmod) - [表示方式与控制措施](17-designing-for-resilience.md#ref-id2492)
- 依赖关系，属性，[表示方式与控制措施](17-designing-for-resilience.md#ref-id2488)
- 受抚养人，风险管理，[保护下游使用方](17-designing-for-resilience.md#ref-dep_rskmanag) - [保护下游使用方](17-designing-for-resilience.md#ref-id2499)
- 部署

  - 自动，[从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1299)
  - 固定的空间与 SLO-门，[从定期部署转向由 SLO 把关的部署](04-the-cultural-context-of-sre.md#ref-id1311)
  - 型号，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1208)
- 开发者平台，Boq，[平台化](03-trends-in-production.md#ref-id1193)
- 发展

  - 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1016)
  - 产品，合作，[产品开发](06-organizational-structures-for-sre.md#ref-dev_prod_cloab) - [产品开发](06-organizational-structures-for-sre.md#ref-id1417)
- 设备，客户端遥测，[设备方面的考虑](09-observability-and-monitoring.md#ref-dev_clntel) - [设备方面的考虑](09-observability-and-monitoring.md#ref-id1711)
- DevOps, [SRE 专注于为可靠性发声](01-introduction-modeling-what-we-do-and-why.md#ref-id1069)

  - 左转原理，[把平台看作生态系统](18-platform-engineering-in-sre.md#ref-id2651)
- Dickerson，Mikey，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1007) （中文（简体） ）。
- 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-dichosr) - [SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1018)
- 差分备份，[差异备份](16-data-management.md#ref-id2397)
- 数字市场法（DMA），[数据使用限制](16-data-management.md#ref-id2320)
- 数字主权，[基础设施的发展趋势](03-trends-in-production.md#ref-id1126)，[数字主权与内嵌式合规](03-trends-in-production.md#ref-id1197)，[数据驻留](16-data-management.md#ref-id2319)
- DIRT （灾难韧性测试），[培训与发展](10-incident-management-and-on-call.md#ref-id1835)，[为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1995)，[DiRT 简介](14-testing.md#ref-dirtovrvw) - [DiRT 简介](14-testing.md#ref-id2155)

  - 服务级别 韧性 测试，[为服务级测试建模](14-testing.md#ref-dirt_serlevres) - [为服务级测试建模](14-testing.md#ref-id2157)
- 灾后恢复，[快照与备份](16-data-management.md#ref-id2388)

  - （另见备份；恢复、测试；与备份相比较的快照）
- 分布式请求追踪，[分布式追踪这一关键基础能力](03-trends-in-production.md#ref-id1144)
- DMA （数字市场法），[数据使用限制](16-data-management.md#ref-id2321)
- 文档

  - 团队章程，[团队设计](06-organizational-structures-for-sre.md#ref-id1405)
  - 值为，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1360)
- DORA, [DORA 关于文化与绩效的研究成果](04-the-cultural-context-of-sre.md#ref-dora)-[DORA 关于文化与绩效的研究成果](04-the-cultural-context-of-sre.md#ref-id1250)

  - [实证研究揭示文化与绩效的关系](04-the-cultural-context-of-sre.md#ref-dora_benhlth) - [SRE 实践、可靠性与从业者福祉](04-the-cultural-context-of-sre.md#ref-id1260)
  - 文化和表演，[实证研究揭示文化与绩效的关系](04-the-cultural-context-of-sre.md#ref-id1252)
  - 利益相关方 买入，[争取高管支持](04-the-cultural-context-of-sre.md#ref-id1316)
- 停机时间，费用，[机会成本](02-the-value-of-reliability.md#ref-id1088)
- Drucker，Peter，[社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1025)
- 动态仪表板模板，[从手工搭建到开箱即用的仪表盘](09-observability-and-monitoring.md#ref-ddshtmp) - [从手工搭建到开箱即用的仪表盘](09-observability-and-monitoring.md#ref-id1657)
- 动态测试，[配置测试](14-testing.md#ref-id2138)

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## E

- early-stage organizations, SRE practices, [Early-Stage and Smaller Organizations](02-The-Value-of-Reliability.md#ref-esorgs_sreprct)-[Design review](02-The-Value-of-Reliability.md#ref-id1098)
- eBPF (Extended Berkeley Packet Filters), [The Opportunity of eBPF with Observability](09-Observability-and-Monitoring.md#ref-id1699)
- education (see continuous education)
- efficiency, software engineering, [A Software Engineering Approach to Operations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1003)
- embedded regulatory logic, [The Trend Toward Intent-Based Coordination Systems](03-Trends-in-Production.md#ref-id1135)
- embedded SRE engagement scope, [Embedded](07-SRE-Engagement-Models.md#ref-id1471)
- emergency mode

  - incident modes, [Incident Modes](17-Designing-for-Resilience.md#ref-ememod_incmod)-[Incident Modes](17-Designing-for-Resilience.md#ref-id2578)
  - incident responders, [For Incident Responders](17-Designing-for-Resilience.md#ref-ememod_incresp)-[For Incident Responders](17-Designing-for-Resilience.md#ref-id2582)
  - incident response, [Emergency Mode](17-Designing-for-Resilience.md#ref-id2575)
  - leadership, [For Leadership](17-Designing-for-Resilience.md#ref-id2584)
  - system developers, [For System Developers](17-Designing-for-Resilience.md#ref-ememod_sysdev)-[For System Developers](17-Designing-for-Resilience.md#ref-id2580)
- emergent properties, systems theory, [STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1950)
- emergent reliability

  - business process changes, [The Organizational Shift](21-How-AI-Supports-SRE.md#ref-emrgnt_bpc)-[The Organizational Shift](21-How-AI-Supports-SRE.md#ref-id2896)
  - hierarchy of production health, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1023)
  - levels of autonomy, [The Path to Autonomy](21-How-AI-Supports-SRE.md#ref-emrgnt_auton)-[The Path to Autonomy](21-How-AI-Supports-SRE.md#ref-id2891)

    - AI Operator case study, [Case Study: AI Operator](21-How-AI-Supports-SRE.md#ref-emrgnt_aiop)-[Case Study: AI Operator](21-How-AI-Supports-SRE.md#ref-id2893)
  - production infrastructure, [Emergent Reliability](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1063)
- empowerment, [Empowerment](04-The-Cultural-Context-of-SRE.md#ref-empwr)-[Empowerment](04-The-Cultural-Context-of-SRE.md#ref-id1248)
- encrypted data, observability, [Encrypted data](09-Observability-and-Monitoring.md#ref-id1755)
- energy consumption, AI infrastructure, [Energy Consumption and Sustainability](20-How-SRE-Supports-AI.md#ref-enrgcons_aiinfr)-[Safety Principles](20-How-SRE-Supports-AI.md#ref-id2828)
- engagement models, [What Is an SRE Engagement Model?](07-SRE-Engagement-Models.md#ref-engagmods)-[What Is an SRE Engagement Model?](07-SRE-Engagement-Models.md#ref-id1448), [SRE for Consumers Versus Enterprises](07-SRE-Engagement-Models.md#ref-id1483)

  - (see also SRE engagement models)
  - communication and collaboration, [Effective Communication and Collaboration](07-SRE-Engagement-Models.md#ref-engagmods_cac)-[Effective Communication and Collaboration](07-SRE-Engagement-Models.md#ref-id1455)
  - focus, [Scoping SRE Engagements](07-SRE-Engagement-Models.md#ref-id1468)
  - impact, [The “What”: Impact](07-SRE-Engagement-Models.md#ref-id1463)
  - mode, [The “How”: Intent](07-SRE-Engagement-Models.md#ref-engagmods_mod)-[The “How”: Intent](07-SRE-Engagement-Models.md#ref-id1461)
  - organizational maturity, [Maturity Matrices](06-Organizational-Structures-for-SRE.md#ref-id1424)
  - roles, [Improved Understanding of Roles](07-SRE-Engagement-Models.md#ref-id1458)
  - scope, [Scoping SRE Engagements](07-SRE-Engagement-Models.md#ref-engagmods_scp)-[Blended](07-SRE-Engagement-Models.md#ref-id1478)

    - implementation considerations, [Scoping Considerations](07-SRE-Engagement-Models.md#ref-engagmods_scp_impcons)-[Scoping Considerations](07-SRE-Engagement-Models.md#ref-id1481)
  - shared understanding of goals, [Shared Understanding of Objectives](07-SRE-Engagement-Models.md#ref-id1451)
  - value, [The “Why”: Value](07-SRE-Engagement-Models.md#ref-engagmods_val)-[The “Why”: Value](07-SRE-Engagement-Models.md#ref-id1465)
- enterprise products, engagement model, [SRE for Consumers Versus Enterprises](07-SRE-Engagement-Models.md#ref-entprd_engmod)-[Organizing Teams](07-SRE-Engagement-Models.md#ref-id1498)
- environments

  - heterogenous, applying SRE practices, [Heterogeneity and silos](22-SRE-in-Diverse-Environments.md#ref-env_het_srepract)-[Heterogeneity and silos](22-SRE-in-Diverse-Environments.md#ref-id2928)
  - hybrid and legacy, [SRE Applied in Hybrid and Legacy Environments](22-SRE-in-Diverse-Environments.md#ref-id2919)
  - testing, [Testing Basics](14-Testing.md#ref-env_tst)-[Testing Basics](14-Testing.md#ref-id2101)
- error budgets, [Error Budgets: SLO-Driven Operations](04-The-Cultural-Context-of-SRE.md#ref-id1308), [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1553)

  - key weakness, [Weaknesses of the SLO Model](08-Service-Level-Objectives.md#ref-id1623)
  - SRE engagement considerations, [SLOs and error budgets](07-SRE-Engagement-Models.md#ref-erbud_consengcons)-[SLOs and error budgets](07-SRE-Engagement-Models.md#ref-id1488)
- error rates

  - alerting with machine learning model, [Handling Cyclical Metrics with Machine Learning](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-id2975)
  - post-alert analysis, [A Cost-Effective Application: Post-Alert Analysis](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-id2977)
  - Wilson’s confidence interval, [A Statistical Approach for Error Rates](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-id2971)
- errors, client-side SLOs, [High Noise Floor](08-Service-Level-Objectives.md#ref-err_csslo)-[High Noise Floor](08-Service-Level-Objectives.md#ref-id1598)
- escalation rotations, on-call rotation, [Escalation Rotations](10-Incident-Management-and-On-Call.md#ref-id1796)
- escape hatches, production platform policy exceptions, [Exceptions](18-Platform-Engineering-in-SRE.md#ref-id2641)
- ethics, data management, [Ethical Concerns](16-Data-Management.md#ref-id2324)
- Etsy case study, incident response, [Case Study: Incident Response and Management at Etsy](10-Incident-Management-and-On-Call.md#ref-etsycs)-[Takeaways](10-Incident-Management-and-On-Call.md#ref-id1865)
- European Union's General Data Protection Regulation (GDPR), [Data retention](16-Data-Management.md#ref-id2313)
- evals, model testing, [Agentic Testing](14-Testing.md#ref-id2236)
- everything SRE engagement scope, [Kitchen Sink](07-SRE-Engagement-Models.md#ref-id1470)
- executive support for SRE, [Getting Executive Support](04-The-Cultural-Context-of-SRE.md#ref-sre_execsupt)-[Getting Executive Support](04-The-Cultural-Context-of-SRE.md#ref-id1317)
- expectations management, [Expecting perfection](04-The-Cultural-Context-of-SRE.md#ref-expctman)-[Believing it’s one and done](04-The-Cultural-Context-of-SRE.md#ref-id1320)
- Extended Berkeley Packet Filters (eBPF), [The Opportunity of eBPF with Observability](09-Observability-and-Monitoring.md#ref-id1698)
-->

## E

- 早期组织，SRE 做法，[初创组织与小型组织](02-the-value-of-reliability.md#ref-esorgs_sreprct)-[设计评审](02-the-value-of-reliability.md#ref-id1098)
- eBPF（ 外加伯克利包过滤器），[eBPF 为可观测性带来的机会](09-observability-and-monitoring.md#ref-id1699)
- 教育（见继续教育）
- 效率，软件工程，[用软件工程方法解决运维问题](01-introduction-modeling-what-we-do-and-why.md#ref-id1003)
- 嵌入式监管逻辑，[向基于意图的协调系统演进](03-trends-in-production.md#ref-id1135)
- 嵌入式 SRE 接触范围，[嵌入型](07-sre-engagement-models.md#ref-id1471)
- 紧急模式

  - 事件模式，[事件模式](17-designing-for-resilience.md#ref-ememod_incmod) - [事件模式](17-designing-for-resilience.md#ref-id2578)
  - 事件应对器，[面向事件响应人员](17-designing-for-resilience.md#ref-ememod_incresp) - [面向事件响应人员](17-designing-for-resilience.md#ref-id2582)
  - 事件响应, [应急模式](17-designing-for-resilience.md#ref-id2575)
  - 领导，[面向领导层](17-designing-for-resilience.md#ref-id2584)
  - 系统开发者，[面向系统开发人员](17-designing-for-resilience.md#ref-ememod_sysdev) - [面向系统开发人员](17-designing-for-resilience.md#ref-id2580)
- 涌现属性，系统理论，[STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1950)
- 涌现的可靠性

  - 业务流程的改变，[组织转型](21-how-ai-supports-sre.md#ref-emrgnt_bpc) - [组织转型](21-how-ai-supports-sre.md#ref-id2896)
  - 生产卫生等级，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1023)
  - 自治程度，[走向自主运行的路径](21-how-ai-supports-sre.md#ref-emrgnt_auton)-[走向自主运行的路径](21-how-ai-supports-sre.md#ref-id2891)

    - AI 运营商案例研究，[案例研究：AI Operator](21-how-ai-supports-sre.md#ref-emrgnt_aiop) - [案例研究：AI Operator](21-how-ai-supports-sre.md#ref-id2893)
  - 生产基础设施，[涌现的可靠性](01-introduction-modeling-what-we-do-and-why.md#ref-id1063)
- 增强权能，[授权](04-the-cultural-context-of-sre.md#ref-empwr)-[授权](04-the-cultural-context-of-sre.md#ref-id1248)
- 加密数据，可观测性，[加密数据](09-observability-and-monitoring.md#ref-id1755)
- 能源消耗，AI 基础设施，[能源消耗与可持续性](20-how-sre-supports-ai.md#ref-enrgcons_aiinfr) - [安全原则](20-how-sre-supports-ai.md#ref-id2828)
- 交战模式，[什么是 SRE 协作模式？](07-sre-engagement-models.md#ref-engagmods) - [什么是 SRE 协作模式？](07-sre-engagement-models.md#ref-id1448)，[面向消费者和企业的 SRE 有何不同](07-sre-engagement-models.md#ref-id1483)

  - （另见 SRE 协作模式）
  - 交流与合作，[有效沟通与协作](07-sre-engagement-models.md#ref-engagmods_cac) - [有效沟通与协作](07-sre-engagement-models.md#ref-id1455)
  - 焦点，[界定 SRE 的协作范围](07-sre-engagement-models.md#ref-id1468)
  - 撞击，[做什么：影响](07-sre-engagement-models.md#ref-id1463)
  - 模式，[如何做：意图](07-sre-engagement-models.md#ref-engagmods_mod) - [如何做：意图](07-sre-engagement-models.md#ref-id1461)
  - 组织成熟，[成熟度矩阵](06-organizational-structures-for-sre.md#ref-id1424)
  - 角色，[加深对角色的理解](07-sre-engagement-models.md#ref-id1458)
  - 范围，[界定 SRE 的协作范围](07-sre-engagement-models.md#ref-engagmods_scp) - [混合型](07-sre-engagement-models.md#ref-id1478)

    - 执行方面的考虑，[界定范围时的注意事项](07-sre-engagement-models.md#ref-engagmods_scp_impcons)-[界定范围时的注意事项](07-sre-engagement-models.md#ref-id1481)
  - （b）对目标的共同理解，[对目标达成共识](07-sre-engagement-models.md#ref-id1451)
  - 值，[为何做：价值](07-sre-engagement-models.md#ref-engagmods_val) - [为何做：价值](07-sre-engagement-models.md#ref-id1465)
- 企业产品，业务约定模式，[面向消费者和企业的 SRE 有何不同](07-sre-engagement-models.md#ref-entprd_engmod) - [团队组织方式](07-sre-engagement-models.md#ref-id1498)
- 环境

  - 异质，应用 SRE 做法，[异构环境与信息孤岛](22-sre-in-diverse-environments.md#ref-env_het_srepract) - [异构环境与信息孤岛](22-sre-in-diverse-environments.md#ref-id2928)
  - 混合遗产，[混合环境与遗留环境中的 SRE 实践](22-sre-in-diverse-environments.md#ref-id2919)
  - 测试，[测试基础](14-testing.md#ref-env_tst) - [测试基础](14-testing.md#ref-id2101)
- 错误预算, [错误预算：以 SLO 驱动运维](04-the-cultural-context-of-sre.md#ref-id1308), [SLO 基础](08-service-level-objectives.md#ref-id1553)

  - 键弱，[SLO 模型的局限](08-service-level-objectives.md#ref-id1623)
  - SRE 参与考虑，[SLO 与错误预算](07-sre-engagement-models.md#ref-erbud_consengcons) - [SLO 与错误预算](07-sre-engagement-models.md#ref-id1488)
- 错误率

  - 告警 与 机器学习 型号，[用机器学习处理周期性指标](appendix-g-modern-observability-statistics-and-ml.md#ref-id2975)
  - 告警 分析，[高性价比的应用：告警后分析](appendix-g-modern-observability-statistics-and-ml.md#ref-id2977)
  - Wilson 的信心间隔，[用统计方法分析错误率](appendix-g-modern-observability-statistics-and-ml.md#ref-id2971)
- 错误，客户侧 SLO，[背景噪声过高](08-service-level-objectives.md#ref-err_csslo) - [背景噪声过高](08-service-level-objectives.md#ref-id1598)
- 升级旋转，轮值，[升级响应轮值](10-incident-management-and-on-call.md#ref-id1796)
- 逃生舱，生产平台政策例外，[例外情况](18-platform-engineering-in-sre.md#ref-id2641)
- 道德操守、数据管理，[伦理问题](16-data-management.md#ref-id2324)
- Etsy 案例研究，事件响应，[案例研究：Etsy 的事件响应与管理](10-incident-management-and-on-call.md#ref-etsycs) - [要点](10-incident-management-and-on-call.md#ref-id1865)
- 欧洲联盟一般数据保护条例（GDPR），[数据保留](16-data-management.md#ref-id2313)
- evals，模型测试，[智能体测试](14-testing.md#ref-id2236)
- SRE 接触范围，[全包型](07-sre-engagement-models.md#ref-id1470)
- 行政支持 SRE，[争取高管支持](04-the-cultural-context-of-sre.md#ref-sre_execsupt) - [争取高管支持](04-the-cultural-context-of-sre.md#ref-id1317)
- 期望管理，[追求完美](04-the-cultural-context-of-sre.md#ref-expctman) - [以为可以一劳永逸](04-the-cultural-context-of-sre.md#ref-id1320)
- 扩展伯克利包过滤器（eBPF），[eBPF 为可观测性带来的机会](09-observability-and-monitoring.md#ref-id1698)

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
## F

- failure domains, [Failure Domains](17-Designing-for-Resilience.md#ref-faildoms)-[Failure Domains](17-Designing-for-Resilience.md#ref-id2504)

  - aligning deployments to, [Aligning Failure Domains](17-Designing-for-Resilience.md#ref-faildoms_algndeps)-[Aligning Failure Domains](17-Designing-for-Resilience.md#ref-id2513)
  - global state loss prevention, [Preventing Loss](17-Designing-for-Resilience.md#ref-id2520)
  - recovering, [Recovering Failure Domains](17-Designing-for-Resilience.md#ref-faildoms_recvr)-[Recovering Failure Domains](17-Designing-for-Resilience.md#ref-id2517)
  - types, [Type of Failures and Domains](17-Designing-for-Resilience.md#ref-faildoms_tps)-[Type of Failures and Domains](17-Designing-for-Resilience.md#ref-id2508)
- failure probabilities, risk management, [Probabilities](17-Designing-for-Resilience.md#ref-failprob_rskman)-[Probabilities](17-Designing-for-Resilience.md#ref-id2456)
- Falzone, Tim, [Step 1: Scope the Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1962)
- fast burn alerts, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-fba)-[Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1610)
- fault injection testing, [Resilience tests](14-Testing.md#ref-id2111), [Fault Injection Testing](14-Testing.md#ref-id2178)

  - infrastructure testing, [Testing Infrastructure](14-Testing.md#ref-id2187)
  - service dependencies testing, [Testing Dependencies](14-Testing.md#ref-id2191)
  - test design, [Getting Started with Fault Injection Testing](14-Testing.md#ref-fit_tstdsgn)-[Getting Started with Fault Injection Testing](14-Testing.md#ref-id2185)
  - usefulness, [Why Fault Injection?](14-Testing.md#ref-id2182)
- fault-tolerance simulation, large-scale, [Modeling Large-Scale Outages](14-Testing.md#ref-id2195)
- feature velocity, reduction in unreliable systems, [Reduced Velocity](02-The-Value-of-Reliability.md#ref-id1090)
- features, role of SLOs, [Feature promises versus reliability guarantees](04-The-Cultural-Context-of-SRE.md#ref-id1313)
- feedback, production platform users, [Feedback](18-Platform-Engineering-in-SRE.md#ref-fdbk_prodpltusr)-[Feedback](18-Platform-Engineering-in-SRE.md#ref-id2646)
- Fiat Cryptography, [Fiat Cryptography and BoringSSL](14-Testing.md#ref-id2228)
- file corruption case study, [Checksums](16-Data-Management.md#ref-fc_cs)-[Checksums](16-Data-Management.md#ref-id2342)
- financial impact, reduction in unreliable systems, [Penalties](02-The-Value-of-Reliability.md#ref-id1092)
- financial management, capacity planning, [Capacity Management 2.0](03-Trends-in-Production.md#ref-id1106)
- FinOps (financial operations), [Capacity Management 2.0](03-Trends-in-Production.md#ref-id1110)
- five nines, [The Case for Culture](04-The-Cultural-Context-of-SRE.md#ref-id1215)
- fixed-cadence deployments compared to SLO-gated deployments, [From cadenced deployments to SLO-gated deployments](04-The-Cultural-Context-of-SRE.md#ref-id1309)
- Flex, [Flex: Google’s resource pooling system](15-Capacity-Planning.md#ref-id2298)

  - scaling composite services, [Scaling composite services](15-Capacity-Planning.md#ref-flx_scl)-[The value of a unified abstraction](15-Capacity-Planning.md#ref-id2302)
- formal testing methods, [Formal Methods](14-Testing.md#ref-id2199)

  - at Google, [Use of Formal Methods at Google](14-Testing.md#ref-ftmthds_google)-[Agentic tool use (level 3)](14-Testing.md#ref-id2242)
  - reliability of, [Formal Methods](19-SRE-at-the-Tipping-Point.md#ref-id2721)
  - TLA+, [Using Formal Methods](14-Testing.md#ref-frmthd)-[Using Formal Methods](14-Testing.md#ref-id2205)
- formal training programs, SRE EDU Orientation, [Formal training programs](05-SRE-Hiring-Training-and-Career-Management.md#ref-frmltrnprog_sreedu)-[On-call curriculum](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1369)
- foundational offerings, SRE engagement, [An Outcome-Focused Approach](07-SRE-Engagement-Models.md#ref-id1514)
- four golden signals of monitoring, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1631)
- full backups, [Full backups](16-Data-Management.md#ref-id2395)
- full tier (SRE engagement), [A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-id1509)
- functional requirements (FRs), [Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-frs)-[Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-id1721)

  - software development, [The SDLC and Non-Functional Requirements](19-SRE-at-the-Tipping-Point.md#ref-id2696)
- funding model, [The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-id1503)
- future of SRE, [Leadership and the Interpretation of Value](19-SRE-at-the-Tipping-Point.md#ref-id2723), [What Won’t Change](23-Future-of-SRE.md#ref-id2953)
- fuzzing, [Other kinds of tests](14-Testing.md#ref-id2114)
-->

## F

- 故障域，[故障域](17-designing-for-resilience.md#ref-faildoms) - [故障域](17-designing-for-resilience.md#ref-id2504)

  - 将部署对齐到，[对齐故障域](17-designing-for-resilience.md#ref-faildoms_algndeps) - [对齐故障域](17-designing-for-resilience.md#ref-id2513)
  - （a）全球国家损失预防，[防止损失](17-designing-for-resilience.md#ref-id2520)
  - 恢复，[恢复故障域](17-designing-for-resilience.md#ref-faildoms_recvr) - [恢复故障域](17-designing-for-resilience.md#ref-id2517)
  - 类型，[故障类型与故障域](17-designing-for-resilience.md#ref-faildoms_tps) - [故障类型与故障域](17-designing-for-resilience.md#ref-id2508)
- 故障概率，风险管理，[概率](17-designing-for-resilience.md#ref-failprob_rskman) - [概率](17-designing-for-resilience.md#ref-id2456)
- Falzone，Tim，[步骤 1：界定分析范围](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1962)
- 快烧告警，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-fba) - [基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1610)
- 过错注射测试，[韧性测试](14-testing.md#ref-id2111)，[故障注入测试](14-testing.md#ref-id2178)

  - 基础设施测试，[测试基础设施](14-testing.md#ref-id2187)
  - 服务依赖性测试，[测试依赖项](14-testing.md#ref-id2191)
  - 试验设计，[故障注入测试入门](14-testing.md#ref-fit_tstdsgn) - [故障注入测试入门](14-testing.md#ref-id2185)
  - 有用，[为什么要注入故障？](14-testing.md#ref-id2182)
- 过错容忍模拟，大规模，[模拟大规模服务中断](14-testing.md#ref-id2195)
- 特性速度，减少不可靠的系统，[交付速度下降](02-the-value-of-reliability.md#ref-id1090)
- 特性，角色 SLO，[功能承诺与可靠性保证](04-the-cultural-context-of-sre.md#ref-id1313)
- 反馈，生产平台用户，[反馈](18-platform-engineering-in-sre.md#ref-fdbk_prodpltusr) - [反馈](18-platform-engineering-in-sre.md#ref-id2646)
- 菲亚特密码学，[Fiat Cryptography 与 BoringSSL](14-testing.md#ref-id2228)
- 反腐败案例研究，[校验和](16-data-management.md#ref-fc_cs) - [校验和](16-data-management.md#ref-id2342)
- 财务影响，减少不可靠的系统，[违约处罚](02-the-value-of-reliability.md#ref-id1092)
- 财务管理，容量规划，[容量管理 2.0](03-trends-in-production.md#ref-id1106)
- FinOps （金融业务），[容量管理 2.0](03-trends-in-production.md#ref-id1110)
- 5 9s，[为什么文化很重要](04-the-cultural-context-of-sre.md#ref-id1215) （中文（简体） ）。
- 固定式舱门部署与 SLO-门部署，[从定期部署转向由 SLO 把关的部署](04-the-cultural-context-of-sre.md#ref-id1309)
- 飞力，[Flex：Google 的资源池化系统](15-capacity-planning.md#ref-id2298)

  - 缩放复合服务，[扩展复合服务](15-capacity-planning.md#ref-flx_scl) - [统一抽象的价值](15-capacity-planning.md#ref-id2302)
- 正式测试方法，[形式化方法](14-testing.md#ref-id2199)

  - 载于 Google，[Google 对形式化方法的应用](14-testing.md#ref-ftmthds_google)-[智能体使用工具（第 3 级）](14-testing.md#ref-id2242)
  - 可靠性，[形式化方法](19-sre-at-the-tipping-point.md#ref-id2721)
  - TLA+, [使用形式化方法](14-testing.md#ref-frmthd)-[使用形式化方法](14-testing.md#ref-id2205)
- 正式培训方案，SREEDU 方向，[正式培训计划](05-sre-hiring-training-and-career-management.md#ref-frmltrnprog_sreedu) - [值班培训课程](05-sre-hiring-training-and-career-management.md#ref-id1369)
- 基础祭，SRE 订婚，[以结果为导向的方法](07-sre-engagement-models.md#ref-id1514)
- 4 个黄金信号的监控，[可观测性与监控](09-observability-and-monitoring.md#ref-id1631)
- 完整备份，[全量备份](16-data-management.md#ref-id2395)
- 完整级 （SRE 接触），[分层协作模式](07-sre-engagement-models.md#ref-id1509)
- 职能要求 （FRs），[衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-frs) - [衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-id1721)

  - 软件开发，[软件开发生命周期与非功能性需求](19-sre-at-the-tipping-point.md#ref-id2696)
- 供资模式，[早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-id1503)
- SRE，[领导力与价值解读](19-sre-at-the-tipping-point.md#ref-id2723)，[哪些方面不会改变](23-future-of-sre.md#ref-id2953)
- 模糊，[其他类型的测试](14-testing.md#ref-id2114)

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
## G

- GDPR (European Union's General Data Protection Regulation), [Data retention](16-Data-Management.md#ref-id2314)
- generative organizational culture, characteristics, [Characteristics of a Generative Culture](04-The-Cultural-Context-of-SRE.md#ref-genorgcult_charst)-[Characteristics of a Generative Culture](04-The-Cultural-Context-of-SRE.md#ref-id1270)
- geopatriation, [Infrastructure Trends](03-Trends-in-Production.md#ref-id1127)

  - digital sovereignty, [Digital Sovereignty and Embedded Compliance](03-Trends-in-Production.md#ref-id1195)
- global IRTs, [Large organizations: Federating incident response](10-Incident-Management-and-On-Call.md#ref-id1803)
- Global Software Load Balancer (GSLB), [Google’s Production Environment](03-Trends-in-Production.md#ref-id1179)
- golden path workflows, [The Rise of the Self-Service Ecosystem (2016–2026)](03-Trends-in-Production.md#ref-id1133), [Paths and Guardrails](18-Platform-Engineering-in-SRE.md#ref-gldnpthwrkflws)-[Paths and Guardrails](18-Platform-Engineering-in-SRE.md#ref-id2640)
- goodness thresholds, SLIs, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1564)
- Google

  - Bigtable data retention case study, [Data retention](16-Data-Management.md#ref-id2316)
  - capacity planning case study, [Case Study: Scaling Google for the AI Age](15-Capacity-Planning.md#ref-gog_capplncs)-[Lessons Learned](15-Capacity-Planning.md#ref-id2307)
  - data retention approach, [Google’s Strategic Approach to Data Retention](09-Observability-and-Monitoring.md#ref-gog_datretapp)-[Google’s Strategic Approach to Data Retention](09-Observability-and-Monitoring.md#ref-id1744)
  - Google Maps customer-centric monitoring case study, [How Customer-Centric Monitoring Improves the User Experience: A Google Maps Case Study](09-Observability-and-Monitoring.md#ref-gog_mpsccmon_cstd)-[How Customer-Centric Monitoring Improves the User Experience: A Google Maps Case Study](09-Observability-and-Monitoring.md#ref-id1740)
  - Google Maps data updates incident, [Applying STPA to the Maps Data Updates Approval Process](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-gog_mduainc)-[The Google Maps Incident in Japan](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1975)

    - applying STPA, [Applying STPA](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-gogmap_appstpa)-[Step 4](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1978)
    - return on investment, [Results and return on investment](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1980)
  - Google Maps misnamed cities incident, [The Case of the Misnamed Cities](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1985)

    - CAST analysis, [Applying CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-gogmci_cast)-[Step 5: Create an improvement plan](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1991)
    - root causes, [The Case of the Misnamed Cities](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-gogmci_rtcs)-[The Case of the Misnamed Cities](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1987)
  - Google Meet, capacity planning case study, [Case Study: Throwing the Plan out the Window (Google Meet During COVID-19)](15-Capacity-Planning.md#ref-gog_met_capplancs)-[Lessons Learned](15-Capacity-Planning.md#ref-id2305)
  - ProdEx program, [Case Study: ProdEx—Google’s Production Excellence Program](06-Organizational-Structures-for-SRE.md#ref-id1438)
  - production infrastructure, [Google’s Production Environment](03-Trends-in-Production.md#ref-gogl_infrastr)-[Google’s Production Environment](03-Trends-in-Production.md#ref-id1188)

    - platformization, [Platformization](03-Trends-in-Production.md#ref-id1190)
  - resilience and reliability principles, [Google’s Principles for Reliability and Resilience](17-Designing-for-Resilience.md#ref-gog_resilareliabprinc)-[Google’s Principles for Reliability and Resilience](17-Designing-for-Resilience.md#ref-id2433)
  - SRE approach, [Why SRE Is Right for Google](02-The-Value-of-Reliability.md#ref-gogl_sreappr)-[Why SRE Is Right for Google](02-The-Value-of-Reliability.md#ref-id1072)
  - SRE EDU Orientation program, [Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-id1276)
  - SRE mission statement, [The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-id1502)
- graceful degradation, overload management, [Server-Side Controls](17-Designing-for-Resilience.md#ref-id2534)
- gray failures, [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1161)
- greenfield systems

  - applying best practices, limiting risk, [Green Fields and Brown Fields](18-Platform-Engineering-in-SRE.md#ref-grnfld_bstprct_limrsk)-[Green Fields and Brown Fields](18-Platform-Engineering-in-SRE.md#ref-id2687)
  - building reliability-focused culture, [The Greenfield Design: Engineering Reliability from Day Zero](04-The-Cultural-Context-of-SRE.md#ref-grnfld_relfoccul)-[Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1306)
  - uniformity with brownfield systems, [The Role of Uniformity](17-Designing-for-Resilience.md#ref-id2440)
- growing organizations, SRE practices, [Growing and Mature Organizations](02-The-Value-of-Reliability.md#ref-grwlorgs_sreprct)-[Centrally maintained tools](02-The-Value-of-Reliability.md#ref-id1099)
- gRPC (language-agnostic data exchange), [Google’s Production Environment](03-Trends-in-Production.md#ref-id1177)
- GSLB (Global Software Load Balancer), [Google’s Production Environment](03-Trends-in-Production.md#ref-id1180)
-->

## G

- GDPR （欧洲联盟一般数据保护条例），[数据保留](16-data-management.md#ref-id2314)
- 遗传性组织文化，特征，[创生型文化的特点](04-the-cultural-context-of-sre.md#ref-genorgcult_charst)-[创生型文化的特点](04-the-cultural-context-of-sre.md#ref-id1270)
- 地球生物学，[基础设施的发展趋势](03-trends-in-production.md#ref-id1127)

  - 数字主权，[数字主权与内嵌式合规](03-trends-in-production.md#ref-id1195)
- 环球 IRTs，[大型组织：联合开展事件响应](10-incident-management-and-on-call.md#ref-id1803)
- 全球软件负载均衡 （GSLB），[Google 的生产环境](03-trends-in-production.md#ref-id1179)
- 金色路径工作流程，[自助服务生态系统的兴起（2016—2026 年）](03-trends-in-production.md#ref-id1133)，[路径与防护措施](18-platform-engineering-in-sre.md#ref-gldnpthwrkflws) - [路径与防护措施](18-platform-engineering-in-sre.md#ref-id2640)
- 善良的阈值，SLI，[给初学者的建议](08-service-level-objectives.md#ref-id1564)
- Google

  - （b） 数据保留案例研究[数据保留](16-data-management.md#ref-id2316)
  - 容量规划 案例研究，[案例研究：面向 AI 时代的 Google 扩容实践](15-capacity-planning.md#ref-gog_capplncs)-[经验教训](15-capacity-planning.md#ref-id2307)
  - 数据保留办法，[Google 的数据保留策略](09-observability-and-monitoring.md#ref-gog_datretapp) - [Google 的数据保留策略](09-observability-and-monitoring.md#ref-id1744)
  - Google 地图-以客户为中心的监控案例研究，[以客户为中心的监控如何改善用户体验：Google 地图案例研究](09-observability-and-monitoring.md#ref-gog_mpsccmon_cstd) - [以客户为中心的监控如何改善用户体验：Google 地图案例研究](09-observability-and-monitoring.md#ref-id1740)
  - Google 地图数据更新事件，[将 STPA 用于地图数据更新审批流程](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-gog_mduainc) - [Google 地图在日本发生的事件](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1975)

    - 应用 STPA，[应用 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-gogmap_appstpa) - [步骤 4](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1978)
    - 投资回报，[成果与投资回报率](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1980)
  - Google 地图误名城市事件，[城市名称标注错误案例](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1985)。

    - CAST 分析，[应用 CAST](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-gogmci_cast) - [步骤 5：制定改进计划](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1991)
    - 根本原因, [城市名称标注错误案例](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-gogmci_rtcs)-[城市名称标注错误案例](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1987)
  - Google 见面，容量规划 案例研究，[案例研究：放弃原有计划（新冠疫情期间的 Google Meet）](15-capacity-planning.md#ref-gog_met_capplancs) - [经验教训](15-capacity-planning.md#ref-id2305)
  - ProdEx 程序，[案例研究：Google 卓越生产计划 ProdEx](06-organizational-structures-for-sre.md#ref-id1438)
  - 生产基础设施，[Google 的生产环境](03-trends-in-production.md#ref-gogl_infrastr) - [Google 的生产环境](03-trends-in-production.md#ref-id1188)

    - 平台化，[平台化](03-trends-in-production.md#ref-id1190)
  - 韧性和可靠性原则，[Google 的可靠性与韧性原则](17-designing-for-resilience.md#ref-gog_resilareliabprinc)-[Google 的可靠性与韧性原则](17-designing-for-resilience.md#ref-id2433)
  - SRE 办法，[为什么 SRE 适合 Google](02-the-value-of-reliability.md#ref-gogl_sreappr) - [为什么 SRE 适合 Google](02-the-value-of-reliability.md#ref-id1072)
  - SRE EDU 定向程序，[通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-id1276)
  - SRE 任务说明，[早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-id1502)
- 优雅降级，超载管理，[服务端控制措施](17-designing-for-resilience.md#ref-id2534)
- 灰色失败，[组织如何重新思考可靠性](03-trends-in-production.md#ref-id1161)
- 绿地系统

  - 采用最佳做法，限制风险，[新建项目与存量项目](18-platform-engineering-in-sre.md#ref-grnfld_bstprct_limrsk)-[新建项目与存量项目](18-platform-engineering-in-sre.md#ref-id2687)
  - 建筑可靠性重点文化，[设计全新系统：从第一天起就构建可靠性](04-the-cultural-context-of-sre.md#ref-grnfld_relfoccul) - [从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1306)
  - 与棕田系统的统一，[统一性的作用](17-designing-for-resilience.md#ref-id2440)
- 组织、SRE 做法、[成长型与成熟型组织](02-the-value-of-reliability.md#ref-grwlorgs_sreprct) - [集中维护的工具](02-the-value-of-reliability.md#ref-id1099)
- gRPC（语言不可知数据交换），[Google 的生产环境](03-trends-in-production.md#ref-id1177)
- GSLB （全球软件负载均衡 ），[Google 的生产环境](03-trends-in-production.md#ref-id1180)

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## H

- hardware

  - accelerator, [Product Lifecycle Integration](20-How-SRE-Supports-AI.md#ref-hrdw_acc_qfp)-[What It Means for Accelerators to be SLO-Eligible](20-How-SRE-Supports-AI.md#ref-id2793)
  - continuous hardware qualification, [Continuous Hardware Qualification](20-How-SRE-Supports-AI.md#ref-id2790)
  - fungibility, [Accelerator Hardware Fungibility](20-How-SRE-Supports-AI.md#ref-hdwr_fng)-[Accelerator Hardware Fungibility](20-How-SRE-Supports-AI.md#ref-id2810)
- Hargreaves, Leah, [Effectiveness](18-Platform-Engineering-in-SRE.md#ref-id2659)
- hazard analysis, [STPA and CAST: Analysis Methods Based on STAMP](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-hazanalys)

  - STPA, [STPA: A Method for Anticipating Incidents](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-hazana_stpa)-[Results and return on investment](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1981)

    - advantages, [Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-haza_stpa_advs)-[Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2002)
- hazard states, [Step 1: Scope the Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1961)
- hermetic tests, [Where canaries are particularly valuable](14-Testing.md#ref-id2145)
- Hidalgo, Alex, [Implicit SLOs](08-Service-Level-Objectives.md#ref-id1589)
- Hidalgo’s corollary to Hyrum’s law, [Implicit SLOs](08-Service-Level-Objectives.md#ref-id1590)
- hierarchical control structure model, [Step 2: Model the System](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-hcsm)-[Step 2: Model the System](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1966)
- hierarchy of production health, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-hierprodhlth)-[What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1024), [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1028), [The Hierarchy of Production Health](21-How-AI-Supports-SRE.md#ref-id2844)

  - (see also production health)
  - continuous preparedness

    - incident complexity, [Managing Incident Complexity](21-How-AI-Supports-SRE.md#ref-hier_contprp_inccom)-[Managing Incident Complexity](21-How-AI-Supports-SRE.md#ref-id2862)
    - incident response goals, [Mitigation Versus Root Cause Analysis](21-How-AI-Supports-SRE.md#ref-hier_contprp_incresgls)-[Mitigation Versus Root Cause Analysis](21-How-AI-Supports-SRE.md#ref-id2868)
    - learning, [Learning from Failure](21-How-AI-Supports-SRE.md#ref-id2870)
  - emergent reliability

    - AI Operator case study, [Case Study: AI Operator](21-How-AI-Supports-SRE.md#ref-hier_emerrel_aiop)-[Case Study: AI Operator](21-How-AI-Supports-SRE.md#ref-id2892)
    - business process changes, [The Organizational Shift](21-How-AI-Supports-SRE.md#ref-hier_emerrel_bpc)-[The Organizational Shift](21-How-AI-Supports-SRE.md#ref-id2895)
    - levels of autonomy, [The Path to Autonomy](21-How-AI-Supports-SRE.md#ref-hier_emerrel_auton)-[The Path to Autonomy](21-How-AI-Supports-SRE.md#ref-id2890)
  - infrastructure design, [Infrastructure Design](21-How-AI-Supports-SRE.md#ref-id2872)

    - adaptive change management, [Adaptive Change Management](21-How-AI-Supports-SRE.md#ref-id2874)
    - elimination of toil, [Eliminating Toil](21-How-AI-Supports-SRE.md#ref-hier_infstr_toil)-[Eliminating Toil](21-How-AI-Supports-SRE.md#ref-id2877)
    - verifying resilience, [Verifying Resilience](21-How-AI-Supports-SRE.md#ref-hier_infstr_resil)-[Verifying Resilience](21-How-AI-Supports-SRE.md#ref-id2881)
  - resilient products, [Resilient Products](21-How-AI-Supports-SRE.md#ref-id2884)

    - design and launch reviews, [AI Design and Launch Reviews](21-How-AI-Supports-SRE.md#ref-id2888)
    - SRE automation considerations, [AI as an SRE Force Multiplier](21-How-AI-Supports-SRE.md#ref-id2886)
  - situational awareness, [From Metrics to Meaning](21-How-AI-Supports-SRE.md#ref-hier_sitawar)-[AI Impact Assessment](21-How-AI-Supports-SRE.md#ref-id2861)
  - sociotechnical foundations, [The Hierarchy of Production Health](21-How-AI-Supports-SRE.md#ref-id2843), [Sociotechnical Foundations](21-How-AI-Supports-SRE.md#ref-id2845)

    - AI performance as service reliability problem, [The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-hier_stf_rel)-[The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-id2855)
    - changes to system risk, [The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-hierprodh_soctech_rsk)-[The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-id2849)
    - role of humans, [The Role of Humans](21-How-AI-Supports-SRE.md#ref-hierprodh_soctech_hum)-[The Role of Humans](21-How-AI-Supports-SRE.md#ref-id2847)
    - safety architecture considerations, [The Safety and Reliability of AI Solutions](21-How-AI-Supports-SRE.md#ref-id2852)
- hierarchy of tests, [Models of Testing](14-Testing.md#ref-hiertst)-[Models of Testing](14-Testing.md#ref-id2103)
- high-availability monitoring systems

  - design considerations, [High-availability monitoring systems](09-Observability-and-Monitoring.md#ref-id1675)
  - user experience considerations, [Seamless User Experience](09-Observability-and-Monitoring.md#ref-id1680)
- high-availability telemetry, [High-Availability Telemetry](09-Observability-and-Monitoring.md#ref-havtelem)-[High-Availability Telemetry](09-Observability-and-Monitoring.md#ref-id1669)
- high-cardinality data, [Quality over Quantity](03-Trends-in-Production.md#ref-id1149)
- hiring

  - challenges, [SRE Hiring Antipatterns](05-SRE-Hiring-Training-and-Career-Management.md#ref-hir_progchlngs)-[SRE Hiring Antipatterns](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1337)
  - incident response training, [Training and Development](10-Incident-Management-and-On-Call.md#ref-id1839)
  - new graduates, [Hiring New Graduates into SRE: A Case Study in Ireland](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1330)

    - building skills, [Raising awareness and skill building](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1332)
    - challenges, [Identifying the challenges](05-SRE-Hiring-Training-and-Career-Management.md#ref-hrng_nwgrad_chlngs)-[Identifying the challenges](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1331)
    - implementing hiring program, [Collaborating effectively with staffing teams](05-SRE-Hiring-Training-and-Career-Management.md#ref-hir_nwgrads_impprog)-[Collaborating effectively with staffing teams](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1336)
    - introducing to SRE, [Strategies for forging new SREs from new graduates](05-SRE-Hiring-Training-and-Career-Management.md#ref-hir_nwgrads_plcmntstrat)-[Strategies for forging new SREs from new graduates](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1334)
    - placement strategies, [Strategies for forging new SREs from new graduates](05-SRE-Hiring-Training-and-Career-Management.md#ref-sre_hng_plcmntstrat)-[Strategies for forging new SREs from new graduates](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1333)
  - SREs, [Hiring SREs](05-SRE-Hiring-Training-and-Career-Management.md#ref-hir_sres)-[Hiring SREs](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1321)

    - candidate attributes, [Attributes of a Successful SRE](05-SRE-Hiring-Training-and-Career-Management.md#ref-hir_sres_canatt)-[Attributes of a Successful SRE](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1322)
    - process, [The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-hir_sres_procs)-[The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1329)
- HMD (Horizontal Monitoring Data), [Horizontal Monitoring Data: A Centralized Approach](09-Observability-and-Monitoring.md#ref-hmd)-[Horizontal Monitoring Data: A Centralized Approach](09-Observability-and-Monitoring.md#ref-id1746)
- Hollnagel, Erik, [A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-id1909)
- horizontal alerts, [From Static Thresholds to Intelligent Alerting](09-Observability-and-Monitoring.md#ref-id1660)
- Horizontal Monitoring Data (HMD), [Horizontal Monitoring Data: A Centralized Approach](09-Observability-and-Monitoring.md#ref-hormondat)-[Horizontal Monitoring Data: A Centralized Approach](09-Observability-and-Monitoring.md#ref-id1747)
- horizontal view of ecosystem risks, [The Role of Leadership](17-Designing-for-Resilience.md#ref-id2451)
- human actions, hazard analysis, [Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-humact_hazana)-[Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1998)
- hybrid and legacy environments, [SRE Applied in Hybrid and Legacy Environments](22-SRE-in-Diverse-Environments.md#ref-id2918)
- Hyrum's law, [Implicit SLOs](08-Service-Level-Objectives.md#ref-id1587)

  - qualifying ML models, [How SRE Qualifies New Architectures and Models](20-How-SRE-Supports-AI.md#ref-id2786)
-->

## H

- 硬件

  - 加速器，[融入产品生命周期](20-how-sre-supports-ai.md#ref-hrdw_acc_qfp) - [加速器满足 SLO 要求意味着什么](20-how-sre-supports-ai.md#ref-id2793)
  - 连续硬件资格，[持续验证硬件](20-how-sre-supports-ai.md#ref-id2790)
  - 可替换性，[加速器硬件的可替代性](20-how-sre-supports-ai.md#ref-hdwr_fng) - [加速器硬件的可替代性](20-how-sre-supports-ai.md#ref-id2810)
- Hagreaves，Leah，[有效性](18-platform-engineering-in-sre.md#ref-id2659)
- 危害分析，[STPA 和 CAST：基于 STAMP 的分析方法](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-hazanalys)

  - STPA, [STPA：预判事件的方法](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-hazana_stpa)-[成果与投资回报率](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1981)

    - 优点，[为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-haza_stpa_advs) - [为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2002)
- 危险状态，[步骤 1：界定分析范围](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1961)
- 乳房检查，[金丝雀测试尤其有价值的场景](14-testing.md#ref-id2145)
- Hidalgo，Alex，[隐式 SLO](08-service-level-objectives.md#ref-id1589)
- Hidalgo 对海伦律法的必然结果，[隐式 SLO](08-service-level-objectives.md#ref-id1590)
- 级控制结构模型，[步骤 2：建立系统模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-hcsm) - [步骤 2：建立系统模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1966)
- 生产卫生等级，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-hierprodhlth) - [SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1024)，[社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1028)，[生产系统健康度的层次](21-how-ai-supports-sre.md#ref-id2844)

  - （另见生产健康）
  - 持续准备

    - 事件复杂，[管理事件的复杂性](21-how-ai-supports-sre.md#ref-hier_contprp_inccom) - [管理事件的复杂性](21-how-ai-supports-sre.md#ref-id2862)
    - 事件响应 目标，[缓解影响与根因分析](21-how-ai-supports-sre.md#ref-hier_contprp_incresgls) - [缓解影响与根因分析](21-how-ai-supports-sre.md#ref-id2868)
    - 学习，[从失败中学习](21-how-ai-supports-sre.md#ref-id2870)
  - 涌现的可靠性

    - AI 运营商案例研究，[案例研究：AI Operator](21-how-ai-supports-sre.md#ref-hier_emerrel_aiop) - [案例研究：AI Operator](21-how-ai-supports-sre.md#ref-id2892)
    - 业务流程的改变，[组织转型](21-how-ai-supports-sre.md#ref-hier_emerrel_bpc) - [组织转型](21-how-ai-supports-sre.md#ref-id2895)
    - 自治程度，[走向自主运行的路径](21-how-ai-supports-sre.md#ref-hier_emerrel_auton)-[走向自主运行的路径](21-how-ai-supports-sre.md#ref-id2890)
  - 基础设施设计，[基础设施设计](21-how-ai-supports-sre.md#ref-id2872)

    - 适应性变革管理，[自适应变更管理](21-how-ai-supports-sre.md#ref-id2874)
    - 消除琐务，[消除琐务](21-how-ai-supports-sre.md#ref-hier_infstr_toil)-[消除琐务](21-how-ai-supports-sre.md#ref-id2877)
    - 核查 韧性，[验证韧性](21-how-ai-supports-sre.md#ref-hier_infstr_resil) - [验证韧性](21-how-ai-supports-sre.md#ref-id2881)
  - 具有弹性的产品，[有韧性的产品](21-how-ai-supports-sre.md#ref-id2884)

    - （a）设计和发布审查，[AI 设计与上线评审](21-how-ai-supports-sre.md#ref-id2888)
    - SRE 自动化考虑，[用 AI 提高 SRE 工作效率](21-how-ai-supports-sre.md#ref-id2886)
  - 了解情况，[从指标到实际含义](21-how-ai-supports-sre.md#ref-hier_sitawar) - [评估 AI 的影响](21-how-ai-supports-sre.md#ref-id2861)
  - 社会技术 基金会，[生产系统健康度的层次](21-how-ai-supports-sre.md#ref-id2843)，[社会技术基础](21-how-ai-supports-sre.md#ref-id2845)

    - AI 性能作为服务可靠性问题，[AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-hier_stf_rel) - [AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-id2855)
    - 系统风险的改变，[AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-hierprodh_soctech_rsk) - [AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-id2849)
    - 人类角色，[人的作用](21-how-ai-supports-sre.md#ref-hierprodh_soctech_hum) - [人的作用](21-how-ai-supports-sre.md#ref-id2847)
    - 安全架构考虑，[AI 解决方案的安全性与可靠性](21-how-ai-supports-sre.md#ref-id2852)
- 等级测试，[测试模型](14-testing.md#ref-hiertst) - [测试模型](14-testing.md#ref-id2103)
- 可用性 高监控系统

  - 设计方面的考虑，[高可用性监控系统](09-observability-and-monitoring.md#ref-id1675)
  - 用户体验考虑，[流畅的用户体验](09-observability-and-monitoring.md#ref-id1680)
- 高可用性遥测，[高可用性遥测](09-observability-and-monitoring.md#ref-havtelem) - [高可用性遥测](09-observability-and-monitoring.md#ref-id1669)
- 高基数数据，[重质不重量](03-trends-in-production.md#ref-id1149)
- 雇用

  - 挑战，[SRE 招聘中的反模式](05-sre-hiring-training-and-career-management.md#ref-hir_progchlngs) - [SRE 招聘中的反模式](05-sre-hiring-training-and-career-management.md#ref-id1337)
  - 事件响应 培训，[培训与发展](10-incident-management-and-on-call.md#ref-id1839)
  - 新毕业生，[招聘应届毕业生担任 SRE：爱尔兰案例研究](05-sre-hiring-training-and-career-management.md#ref-id1330)

    - 建筑技能，[提升认识与培养技能](05-sre-hiring-training-and-career-management.md#ref-id1332)
    - 挑战，[识别挑战](05-sre-hiring-training-and-career-management.md#ref-hrng_nwgrad_chlngs) - [识别挑战](05-sre-hiring-training-and-career-management.md#ref-id1331)
    - 执行雇用方案，[与招聘团队有效协作](05-sre-hiring-training-and-career-management.md#ref-hir_nwgrads_impprog)-[与招聘团队有效协作](05-sre-hiring-training-and-career-management.md#ref-id1336)
    - 介绍 SRE，[将应届毕业生培养为 SRE 的策略](05-sre-hiring-training-and-career-management.md#ref-hir_nwgrads_plcmntstrat) - [将应届毕业生培养为 SRE 的策略](05-sre-hiring-training-and-career-management.md#ref-id1334)
    - 安置战略，[将应届毕业生培养为 SRE 的策略](05-sre-hiring-training-and-career-management.md#ref-sre_hng_plcmntstrat) - [将应届毕业生培养为 SRE 的策略](05-sre-hiring-training-and-career-management.md#ref-id1333)
  - SRE, [招聘 SRE](05-sre-hiring-training-and-career-management.md#ref-hir_sres)-[招聘 SRE](05-sre-hiring-training-and-career-management.md#ref-id1321)

    - 候选属性，[优秀 SRE 的特质](05-sre-hiring-training-and-career-management.md#ref-hir_sres_canatt) - [优秀 SRE 的特质](05-sre-hiring-training-and-career-management.md#ref-id1322)
    - 工艺，[招聘流程](05-sre-hiring-training-and-career-management.md#ref-hir_sres_procs) - [招聘流程](05-sre-hiring-training-and-career-management.md#ref-id1329)
- HMD （Horizontal 监控数据），[横向监控数据的集中管理](09-observability-and-monitoring.md#ref-hmd) - [横向监控数据的集中管理](09-observability-and-monitoring.md#ref-id1746)
- Hollnagel，Erik，[两种安全观](11-learning-from-incidents.md#ref-id1909)
- 水平 告警，[从静态阈值到智能告警](09-observability-and-monitoring.md#ref-id1660)
- 水平监控数据 （HMD），[横向监控数据的集中管理](09-observability-and-monitoring.md#ref-hormondat) - [横向监控数据的集中管理](09-observability-and-monitoring.md#ref-id1747)
- 生态系统风险的横向观点，[领导层的作用](17-designing-for-resilience.md#ref-id2451)
- 人类行动，危害分析，[为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-humact_hazana)-[为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1998)
- 混合环境和遗产环境，[混合环境与遗留环境中的 SRE 实践](22-sre-in-diverse-environments.md#ref-id2918)
- 希鲁姆的法律，[隐式 SLO](08-service-level-objectives.md#ref-id1587)

  - ML 型号，[SRE 如何验证新架构和新模型](20-how-sre-supports-ai.md#ref-id2786)

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
## I

- idle capacity (efficiency metric), [Capacity Efficiency](15-Capacity-Planning.md#ref-id2287)
- IMAG (Incident Management at Google), [Escalation Rotations](10-Incident-Management-and-On-Call.md#ref-IMAG)-[Escalation Rotations](10-Incident-Management-and-On-Call.md#ref-id1798), [SRE Managing Real-World Safety: An Example with Waymo](22-SRE-in-Diverse-Environments.md#ref-id2935)

  - crisis coordination considerations, [When SRE is—and is not—a good fit for crisis coordinator](22-SRE-in-Diverse-Environments.md#ref-imag_ccordcons)-[When SRE is—and is not—a good fit for crisis coordinator](22-SRE-in-Diverse-Environments.md#ref-id2943)
  - Waymo

    - incident response model, [SRE coordinating a large-scale crisis](22-SRE-in-Diverse-Environments.md#ref-imag_wmirmod)-[SRE coordinating a large-scale crisis](22-SRE-in-Diverse-Environments.md#ref-id2939)
    - on-call rotation, [Traditional role of SRE on-call](22-SRE-in-Diverse-Environments.md#ref-id2937)
    - safety-forward, non-engineering emergencies, [Why SRE can manage a crisis and not just an outage](22-SRE-in-Diverse-Environments.md#ref-imag_wmirsaf)-[Why SRE can manage a crisis and not just an outage](22-SRE-in-Diverse-Environments.md#ref-id2941)
- implicit SLOs, [Implicit SLOs](08-Service-Level-Objectives.md#ref-ompslo_imp)-[Implicit SLOs](08-Service-Level-Objectives.md#ref-id1593)
- incident analysis, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1879)
- incident detection and analysis, [From Metrics to Meaning](21-How-AI-Supports-SRE.md#ref-incdetanal)-[From Metrics to Meaning](21-How-AI-Supports-SRE.md#ref-id2857)

  - Detectr platform, [Case Study: Detectr](21-How-AI-Supports-SRE.md#ref-incdetanal_dp)-[Case Study: Detectr](21-How-AI-Supports-SRE.md#ref-id2859)
- incident investigation, analytics telemetry, [Analytics Telemetry](09-Observability-and-Monitoring.md#ref-incinv_anatelem)-[Analytics Telemetry](09-Observability-and-Monitoring.md#ref-id1673)
- incident management, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1652)

  - automation, [Example: Incident Management](13-Automation-and-Tooling.md#ref-incmanlifec)-[Example: Incident Management](13-Automation-and-Tooling.md#ref-id2038)
  - crisis coordination considerations, [When SRE is—and is not—a good fit for crisis coordinator](22-SRE-in-Diverse-Environments.md#ref-ir_cordcons)-[When SRE is—and is not—a good fit for crisis coordinator](22-SRE-in-Diverse-Environments.md#ref-id2944)
  - human skills, [The Ghost in the Machine](10-Incident-Management-and-On-Call.md#ref-id1842)
  - IMAG, [Escalation Rotations](10-Incident-Management-and-On-Call.md#ref-incdntman_imag)-[Escalation Rotations](10-Incident-Management-and-On-Call.md#ref-id1799)
  - judgment, [Developing judgment](10-Incident-Management-and-On-Call.md#ref-id1843)
  - leadership skills, [Adapting leadership skills](10-Incident-Management-and-On-Call.md#ref-id1845)
  - rotations, [Foundations of On-Call](10-Incident-Management-and-On-Call.md#ref-id1785)

    - (see also on-call requirement)
  - SRE engagement considerations, [Incident management](07-SRE-Engagement-Models.md#ref-id1490)
  - staying calm, [Staying calm in crisis](10-Incident-Management-and-On-Call.md#ref-id1844)
  - systems thinking, [Cultivating systems thinking](10-Incident-Management-and-On-Call.md#ref-id1846)
  - training, [Training and Development](10-Incident-Management-and-On-Call.md#ref-id1833)
  - Waymo safety-forward, non-engineering emergencies, [Why SRE can manage a crisis and not just an outage](22-SRE-in-Diverse-Environments.md#ref-ir_wmsaft)-[Why SRE can manage a crisis and not just an outage](22-SRE-in-Diverse-Environments.md#ref-id2942)
- Incident Management at Google (see IMAG)
- incident mitigation, high-availability telemetry, [High-Availability Telemetry](09-Observability-and-Monitoring.md#ref-incmit_havtelem)-[High-Availability Telemetry](09-Observability-and-Monitoring.md#ref-id1670)
- incident response, [Continuous Preparedness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1044)

  - AI, [The Role of AI in Incident Response](10-Incident-Management-and-On-Call.md#ref-id1847)

    - change management considerations, [Autonomy in Production](10-Incident-Management-and-On-Call.md#ref-id1861)
    - detection and triage, [Detection and Triage](10-Incident-Management-and-On-Call.md#ref-id1849)
    - human oversight considerations, [A North Star for Agent Safety](10-Incident-Management-and-On-Call.md#ref-incres_ai_humovrcons)-[A North Star for Agent Safety](10-Incident-Management-and-On-Call.md#ref-id1863)
    - hypothesis generation, [Hypothesis Generation](10-Incident-Management-and-On-Call.md#ref-id1856)
    - investigation, [Investigation](10-Incident-Management-and-On-Call.md#ref-id1854)
    - on-call handoff, [On-call Handoff](10-Incident-Management-and-On-Call.md#ref-id1858)
    - outage communication, [Outage Communication](10-Incident-Management-and-On-Call.md#ref-id1851)
  - AI agents

    - generating incident-specific insights, [Managing Incident Complexity](21-How-AI-Supports-SRE.md#ref-incresp_aignt_incspc)-[Managing Incident Complexity](21-How-AI-Supports-SRE.md#ref-id2864)
    - response goals, [Mitigation Versus Root Cause Analysis](21-How-AI-Supports-SRE.md#ref-incresp_aignt_rspgls)-[Mitigation Versus Root Cause Analysis](21-How-AI-Supports-SRE.md#ref-id2869)
  - antipatterns, [Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-id1829)
  - collaboration and communication, [Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-incdresp_colabacomm)-[Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-id1830)
  - detection, [Detection](10-Incident-Management-and-On-Call.md#ref-id1813)
  - Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1010)
  - emergency mode, [Emergency Mode](17-Designing-for-Resilience.md#ref-id2574)
  - Etsy case study, [Case Study: Incident Response and Management at Etsy](10-Incident-Management-and-On-Call.md#ref-incresetsy)-[Takeaways](10-Incident-Management-and-On-Call.md#ref-id1866)
  - incident lifecycle, [The Lifecycle of an Incident](10-Incident-Management-and-On-Call.md#ref-id1812)
  - incident modes, [Incident Modes](17-Designing-for-Resilience.md#ref-incres_incmod)-[Incident Modes](17-Designing-for-Resilience.md#ref-id2577)
  - increase in system complexity, [Incidents](19-SRE-at-the-Tipping-Point.md#ref-id2716)
  - investigation, [Investigation](10-Incident-Management-and-On-Call.md#ref-id1816)
  - learning, [Learning](10-Incident-Management-and-On-Call.md#ref-id1825)
  - mitigation, [Mitigation](10-Incident-Management-and-On-Call.md#ref-id1823)
  - OODA model, [OODA](10-Incident-Management-and-On-Call.md#ref-id1819)
  - requirements for effective response, [Access and authority during incidents](22-SRE-in-Diverse-Environments.md#ref-inc_sreaccauth)-[Access and authority during incidents](22-SRE-in-Diverse-Environments.md#ref-id2921)
  - requirements for reliability and supportability, [Autonomy and authority to prevent incidents](22-SRE-in-Diverse-Environments.md#ref-inc_reqrelsup)-[Autonomy and authority to prevent incidents](22-SRE-in-Diverse-Environments.md#ref-id2924)
  - resolution, [Resolution](10-Incident-Management-and-On-Call.md#ref-id1824)
  - response CUJs, [Response CUJs](17-Designing-for-Resilience.md#ref-incresp_rspcuj)-[Response CUJs](17-Designing-for-Resilience.md#ref-id2586)

    - training, [Training and Practicing](17-Designing-for-Resilience.md#ref-incresp_rspcuj_trn)-[Training and Practicing](17-Designing-for-Resilience.md#ref-id2589)
  - root cause analysis, [Root cause analysis](10-Incident-Management-and-On-Call.md#ref-id1817)
  - triage, [Triage](10-Incident-Management-and-On-Call.md#ref-incid_lfc_trg)-[Triage](10-Incident-Management-and-On-Call.md#ref-id1815)
  - Waymo model, [SRE coordinating a large-scale crisis](22-SRE-in-Diverse-Environments.md#ref-ir_wmod)-[SRE coordinating a large-scale crisis](22-SRE-in-Diverse-Environments.md#ref-id2940)
- Incident Response Management (IRM) platform, [Example: Incident Management](13-Automation-and-Tooling.md#ref-id2035)
- incident response teams (see IRTs)
- incidents, [Incidents, Outages, and Bugs](10-Incident-Management-and-On-Call.md#ref-id1779)

  - approach to learning from, [Theoretical Research in the Field of Safety Science](11-Learning-from-Incidents.md#ref-incid_applrn)-[Theoretical Research in the Field of Safety Science](11-Learning-from-Incidents.md#ref-id1896)

    - failure in complex systems, [How Complex Systems Fail](11-Learning-from-Incidents.md#ref-inc_app_fics)-[How Complex Systems Fail](11-Learning-from-Incidents.md#ref-id1921)
    - Paris Data Center outage, [Case Study: Paris Data Center Outage](11-Learning-from-Incidents.md#ref-inc_app_pdco)-[Outcome](11-Learning-from-Incidents.md#ref-id1936)
    - resilience, [Four Concepts for Resilience](11-Learning-from-Incidents.md#ref-inc_app_resil)-[Four Concepts for Resilience](11-Learning-from-Incidents.md#ref-id1925)
    - risk management, [Risk Management in a Dynamic Society](11-Learning-from-Incidents.md#ref-id1906)
    - Safety I and Safety II systems, [A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-inc_app_safiii)-[A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-id1912)
    - Swiss cheese model, [The Swiss Cheese Model](11-Learning-from-Incidents.md#ref-id1899)
  - blameless postmortems, [Principles and Practices](11-Learning-from-Incidents.md#ref-id1867)
  - learning lifecycle, [Example: Incident Management](13-Automation-and-Tooling.md#ref-id2032)
  - mitigation as acceptable toil, [Toiling to mitigate](13-Automation-and-Tooling.md#ref-id2081)
  - planning for, [Planning for Outages and Incidents](15-Capacity-Planning.md#ref-incid_plnf)-[Planning for Outages and Incidents](15-Capacity-Planning.md#ref-id2285)
  - postmortems

    - operationalizing the principles, [Operationalizing the Principles](11-Learning-from-Incidents.md#ref-id1873)
    - principles, [Foundations](11-Learning-from-Incidents.md#ref-id1870)
    - sociotechnical system applied to learning, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-incid_pstmrt_sts)-[Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1886)
- incremental backups, [Incremental backups](16-Data-Management.md#ref-id2396)
- inference, model serving, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2735)
- informal learning methods, [Informal learning methods](05-SRE-Hiring-Training-and-Career-Management.md#ref-infrmllrnmthds)-[Informal learning methods](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1357)
- infrastructure

  - AI integration, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-infrst_integr)-[The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1212)
  - customer-centric monitoring, [Supporting infrastructure](09-Observability-and-Monitoring.md#ref-inf_ccmon)-[Supporting infrastructure](09-Observability-and-Monitoring.md#ref-id1737)
  - emergent reliability, [Emergent Reliability](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1064)
  - Google production infrastructure, [Google’s Production Environment](03-Trends-in-Production.md#ref-infrs)-[Google’s Production Environment](03-Trends-in-Production.md#ref-id1189)
  - SRE engagement scope, [Infrastructure](07-SRE-Engagement-Models.md#ref-id1473)
  - tests, [Test infrastructure and best practices](14-Testing.md#ref-id2125)
  - trends, [Infrastructure Trends](03-Trends-in-Production.md#ref-infrstr_trnds)-[Infrastructure Trends](03-Trends-in-Production.md#ref-id1129)
- infrastructure design, [Infrastructure Design](21-How-AI-Supports-SRE.md#ref-id2873)

  - adaptive change management, [Adaptive Change Management](21-How-AI-Supports-SRE.md#ref-id2875)
  - elimination of toil, [Eliminating Toil](21-How-AI-Supports-SRE.md#ref-infstr_toil)-[Eliminating Toil](21-How-AI-Supports-SRE.md#ref-id2878)
  - hierarchy of production health, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1021)
  - production health, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-infrdsgn_prodhlth)-[Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1059)
  - verifying resilience, [Verifying Resilience](21-How-AI-Supports-SRE.md#ref-infstr_resil)-[Verifying Resilience](21-How-AI-Supports-SRE.md#ref-id2882)
- inorganic capacity demand, [Demand Forecasting](15-Capacity-Planning.md#ref-id2251)
- instructional design, [Designing Effective Training Content](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1375)
- integration tests, [Integration tests](14-Testing.md#ref-id2106)
- intelligent alerts, [From Static Thresholds to Intelligent Alerting](09-Observability-and-Monitoring.md#ref-intalrt_obsrv)-[From Static Thresholds to Intelligent Alerting](09-Observability-and-Monitoring.md#ref-id1663)
- internal technical teams, value of SRE to, [To Other Internal Technical Teams](02-The-Value-of-Reliability.md#ref-inttechtms_sre_valto)-[To Other Internal Technical Teams](02-The-Value-of-Reliability.md#ref-id1079)
- interview process, hiring SREs, [The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1326)
- intrinsic product metrics, capacity planning, [Business-Driven Demand](15-Capacity-Planning.md#ref-id2258)
- IRM (Incident Response Management) platform, [Example: Incident Management](13-Automation-and-Tooling.md#ref-id2034)
- IRTs (incident response teams), [Incident Response Teams](10-Incident-Management-and-On-Call.md#ref-id1801)

  - alternatives

    - consensus-driven response, [Alternatives](10-Incident-Management-and-On-Call.md#ref-id1809)
    - executives as incident commanders, [Executives as incident commanders](10-Incident-Management-and-On-Call.md#ref-id1811)
  - organization

    - federating incident response, [Organization](10-Incident-Management-and-On-Call.md#ref-irt_org_fed)-[Large organizations: Federating incident response](10-Incident-Management-and-On-Call.md#ref-id1805)
    - per-incident swarm model, [Small organizations: Bootstrapping the first IRT](10-Incident-Management-and-On-Call.md#ref-irt_org_princmod)-[Small organizations: Bootstrapping the first IRT](10-Incident-Management-and-On-Call.md#ref-id1806)
  - technical policy influence, [Influence on Organizational Technical Policy](10-Incident-Management-and-On-Call.md#ref-id1807)
  - trade-offs, [Potential Drawbacks](10-Incident-Management-and-On-Call.md#ref-irts_trdofs)-[Potential Drawbacks](10-Incident-Management-and-On-Call.md#ref-id1808)
-->

## I

- 闲置能力（效率衡量标准），[容量效率](15-capacity-planning.md#ref-id2287)
- IMAG （事件管理 at Google），[升级响应轮值](10-incident-management-and-on-call.md#ref-IMAG) - [升级响应轮值](10-incident-management-and-on-call.md#ref-id1798)，[利用 SRE 管理现实世界的安全问题：以 Waymo 为例](22-sre-in-diverse-environments.md#ref-id2935)

  - 危机协调考虑，[SRE 何时适合担任危机协调员，何时不适合](22-sre-in-diverse-environments.md#ref-imag_ccordcons) - [SRE 何时适合担任危机协调员，何时不适合](22-sre-in-diverse-environments.md#ref-id2943)
  - 韦莫

    - 事件响应 型号，[SRE 协调大规模危机应对](22-sre-in-diverse-environments.md#ref-imag_wmirmod) - [SRE 协调大规模危机应对](22-sre-in-diverse-environments.md#ref-id2939)
    - 轮值，[值班 SRE 的传统职责](22-sre-in-diverse-environments.md#ref-id2937)
    - 安全前期、非工程紧急情况，[为什么 SRE 既能处理服务中断，也能管理危机](22-sre-in-diverse-environments.md#ref-imag_wmirsaf) - [为什么 SRE 既能处理服务中断，也能管理危机](22-sre-in-diverse-environments.md#ref-id2941)
- 隐式 SLO，[隐式 SLO](08-service-level-objectives.md#ref-ompslo_imp) - [隐式 SLO](08-service-level-objectives.md#ref-id1593)
- 事件分析，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1879)
- 事件发现和分析，[从指标到实际含义](21-how-ai-supports-sre.md#ref-incdetanal) - [从指标到实际含义](21-how-ai-supports-sre.md#ref-id2857)

  - 探测器平台，[案例研究：Detectr](21-how-ai-supports-sre.md#ref-incdetanal_dp) - [案例研究：Detectr](21-how-ai-supports-sre.md#ref-id2859)
- 事件调查，分析型遥测，[分析型遥测](09-observability-and-monitoring.md#ref-incinv_anatelem) - [分析型遥测](09-observability-and-monitoring.md#ref-id1673)
- 事件管理, [可观测性与监控](09-observability-and-monitoring.md#ref-id1652)

  - 自动化，[示例：事件管理](13-automation-and-tooling.md#ref-incmanlifec) - [示例：事件管理](13-automation-and-tooling.md#ref-id2038)
  - 危机协调考虑，[SRE 何时适合担任危机协调员，何时不适合](22-sre-in-diverse-environments.md#ref-ir_cordcons) - [SRE 何时适合担任危机协调员，何时不适合](22-sre-in-diverse-environments.md#ref-id2944)
  - 人的技能，[机器中的幽灵](10-incident-management-and-on-call.md#ref-id1842)
  - IMAG, [升级响应轮值](10-incident-management-and-on-call.md#ref-incdntman_imag)-[升级响应轮值](10-incident-management-and-on-call.md#ref-id1799)
  - 判决，[培养判断力](10-incident-management-and-on-call.md#ref-id1843)
  - 领导技能，[调整领导方式](10-incident-management-and-on-call.md#ref-id1845)
  - 旋转，[值班基础](10-incident-management-and-on-call.md#ref-id1785)

    - （另见值班要求）
  - SRE 参与方面的考虑，[事件管理](07-sre-engagement-models.md#ref-id1490)
  - 保持冷静，[在危机中保持冷静](10-incident-management-and-on-call.md#ref-id1844)
  - 系统思考，[培养系统思维](10-incident-management-and-on-call.md#ref-id1846)
  - 培训，[培训与发展](10-incident-management-and-on-call.md#ref-id1833)
  - Waymo 安全前期，非工程紧急情况，[为什么 SRE 既能处理服务中断，也能管理危机](22-sre-in-diverse-environments.md#ref-ir_wmsaft) - [为什么 SRE 既能处理服务中断，也能管理危机](22-sre-in-diverse-environments.md#ref-id2942)
- 事件管理 at Google （见 IMAG）
- 事件缓解，高可用性遥测，[高可用性遥测](09-observability-and-monitoring.md#ref-incmit_havtelem) - [高可用性遥测](09-observability-and-monitoring.md#ref-id1670)
- 事件响应, [持续准备](01-introduction-modeling-what-we-do-and-why.md#ref-id1044)

  - AI, [AI 在事件响应中的作用](10-incident-management-and-on-call.md#ref-id1847)

    - （a） 变革管理考虑，[生产环境中的自主决策](10-incident-management-and-on-call.md#ref-id1861)
    - 探测和分解，[发现事件与初步分诊](10-incident-management-and-on-call.md#ref-id1849)
    - 人类监督方面的考虑，[智能体安全的指导原则](10-incident-management-and-on-call.md#ref-incres_ai_humovrcons) - [智能体安全的指导原则](10-incident-management-and-on-call.md#ref-id1863)
    - 假说生成，[提出假设](10-incident-management-and-on-call.md#ref-id1856)
    - [调查](10-incident-management-and-on-call.md#ref-id1854)
    - 值班 交接，[值班交接](10-incident-management-and-on-call.md#ref-id1858)
    - 服务中断 通信，[服务中断期间的沟通](10-incident-management-and-on-call.md#ref-id1851)
  - AI 智能体

    - 产生针对具体事件的见解，[管理事件的复杂性](21-how-ai-supports-sre.md#ref-incresp_aignt_incspc) - [管理事件的复杂性](21-how-ai-supports-sre.md#ref-id2864)
    - 应对目标，[缓解影响与根因分析](21-how-ai-supports-sre.md#ref-incresp_aignt_rspgls) - [缓解影响与根因分析](21-how-ai-supports-sre.md#ref-id2869)
  - 反帕特尔人，[协作与沟通](10-incident-management-and-on-call.md#ref-id1829)
  - 合作与交流，[协作与沟通](10-incident-management-and-on-call.md#ref-incdresp_colabacomm)-[协作与沟通](10-incident-management-and-on-call.md#ref-id1830)
  - 探测，[发现事件](10-incident-management-and-on-call.md#ref-id1813)
  - 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1010)
  - 紧急模式，[应急模式](17-designing-for-resilience.md#ref-id2574)
  - Etsy 案例研究，[案例研究：Etsy 的事件响应与管理](10-incident-management-and-on-call.md#ref-incresetsy) - [要点](10-incident-management-and-on-call.md#ref-id1866)
  - 事件生命周期，[事件的生命周期](10-incident-management-and-on-call.md#ref-id1812)
  - 事件模式，[事件模式](17-designing-for-resilience.md#ref-incres_incmod) - [事件模式](17-designing-for-resilience.md#ref-id2577)
  - 系统复杂性的增加，[事件](19-sre-at-the-tipping-point.md#ref-id2716)
  - [调查](10-incident-management-and-on-call.md#ref-id1816)
  - 学习，[学习](10-incident-management-and-on-call.md#ref-id1825)
  - 缓解，[缓解影响](10-incident-management-and-on-call.md#ref-id1823)
  - OODA 型号，[OODA 循环](10-incident-management-and-on-call.md#ref-id1819)
  - （b） 有效反应要求，[事件期间的访问权与决策权](22-sre-in-diverse-environments.md#ref-inc_sreaccauth)[事件期间的访问权与决策权](22-sre-in-diverse-environments.md#ref-id2921)
  - [预防事件所需的自主权与权限](22-sre-in-diverse-environments.md#ref-inc_reqrelsup) - [预防事件所需的自主权与权限](22-sre-in-diverse-environments.md#ref-id2924)
  - 决议，[解决问题](10-incident-management-and-on-call.md#ref-id1824)
  - 反应 CUJs，[事件响应中的关键用户路径](17-designing-for-resilience.md#ref-incresp_rspcuj) - [事件响应中的关键用户路径](17-designing-for-resilience.md#ref-id2586)

    - 培训，[培训与演练](17-designing-for-resilience.md#ref-incresp_rspcuj_trn) - [培训与演练](17-designing-for-resilience.md#ref-id2589)
  - 根因分析，[根因分析](10-incident-management-and-on-call.md#ref-id1817)
  - 分划，[初步分诊](10-incident-management-and-on-call.md#ref-incid_lfc_trg) - [初步分诊](10-incident-management-and-on-call.md#ref-id1815)
  - Waymo 模型，[SRE 协调大规模危机应对](22-sre-in-diverse-environments.md#ref-ir_wmod) - [SRE 协调大规模危机应对](22-sre-in-diverse-environments.md#ref-id2940)
- 事件响应 管理 （IRM ） 平台，[示例：事件管理](13-automation-and-tooling.md#ref-id2035)
- 事件响应团队（参见 IRTs）。
- [事件、服务中断与软件缺陷](10-incident-management-and-on-call.md#ref-id1779) 事件

  - 学习方法，[安全科学领域的理论研究](11-learning-from-incidents.md#ref-incid_applrn) - [安全科学领域的理论研究](11-learning-from-incidents.md#ref-id1896)

    - 复杂系统中的失败，[复杂系统如何失效](11-learning-from-incidents.md#ref-inc_app_fics) - [复杂系统如何失效](11-learning-from-incidents.md#ref-id1921)
    - 巴黎数据中心 服务中断，[案例研究：巴黎数据中心服务中断](11-learning-from-incidents.md#ref-inc_app_pdco) - [结果](11-learning-from-incidents.md#ref-id1936)
    - 韧性, [关于韧性的四个概念](11-learning-from-incidents.md#ref-inc_app_resil)-[关于韧性的四个概念](11-learning-from-incidents.md#ref-id1925)
    - 风险管理，[动态社会中的风险管理](11-learning-from-incidents.md#ref-id1906)
    - 安全 I 和安全 II 系统，[两种安全观](11-learning-from-incidents.md#ref-inc_app_safiii) - [两种安全观](11-learning-from-incidents.md#ref-id1912)
    - 瑞士奶酪模型，[瑞士奶酪模型](11-learning-from-incidents.md#ref-id1899)
  - 无可指责 事后复盘，[原则与实践](11-learning-from-incidents.md#ref-id1867)
  - 学习生命周期，[示例：事件管理](13-automation-and-tooling.md#ref-id2032)
  - 缓解措施作为可接受的琐务，[为了缓解影响而处理琐务](13-automation-and-tooling.md#ref-id2081)
  - 规划，[为服务中断和事件做好规划](15-capacity-planning.md#ref-incid_plnf) - [为服务中断和事件做好规划](15-capacity-planning.md#ref-id2285)
  - 事后复盘

    - 将原则付诸实施，[将原则付诸实践](11-learning-from-incidents.md#ref-id1873)
    - 原则，[基础原则](11-learning-from-incidents.md#ref-id1870)
    - 社会技术 适用于学习的系统，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-incid_pstmrt_sts) - [改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1886)
- 递增备份，[增量备份](16-data-management.md#ref-id2396)
- 推论，模型服务，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2735)
- 非正规学习方法，[非正式学习方法](05-sre-hiring-training-and-career-management.md#ref-infrmllrnmthds) - [非正式学习方法](05-sre-hiring-training-and-career-management.md#ref-id1357)
- 基础设施

  - AI 整合，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-infrst_integr) - [AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1212)
  - 以客户为中心的监控，[配套基础设施](09-observability-and-monitoring.md#ref-inf_ccmon) - [配套基础设施](09-observability-and-monitoring.md#ref-id1737)
  - [涌现的可靠性](01-introduction-modeling-what-we-do-and-why.md#ref-id1064)
  - Google 生产基础设施，[Google 的生产环境](03-trends-in-production.md#ref-infrs) - [Google 的生产环境](03-trends-in-production.md#ref-id1189)
  - SRE 接触范围，[基础设施型](07-sre-engagement-models.md#ref-id1473)
  - 测试，[测试基础设施与最佳实践](14-testing.md#ref-id2125)
  - 趋势，[基础设施的发展趋势](03-trends-in-production.md#ref-infrstr_trnds) - [基础设施的发展趋势](03-trends-in-production.md#ref-id1129)
- 基础设施设计，[基础设施设计](21-how-ai-supports-sre.md#ref-id2873)

  - 适应性变革管理，[自适应变更管理](21-how-ai-supports-sre.md#ref-id2875)
  - 消除琐务，[消除琐务](21-how-ai-supports-sre.md#ref-infstr_toil)-[消除琐务](21-how-ai-supports-sre.md#ref-id2878)
  - 生产卫生等级，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1021)
  - 生产健康，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-infrdsgn_prodhlth) - [基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1059)
  - 核查 韧性，[验证韧性](21-how-ai-supports-sre.md#ref-infstr_resil) - [验证韧性](21-how-ai-supports-sre.md#ref-id2882)
- 无机容量需求，[需求预测](15-capacity-planning.md#ref-id2251)
- 教学设计，[设计有效的培训内容](05-sre-hiring-training-and-career-management.md#ref-id1375)
- 整合测试，[集成测试](14-testing.md#ref-id2106)
- 智能 告警，[从静态阈值到智能告警](09-observability-and-monitoring.md#ref-intalrt_obsrv) - [从静态阈值到智能告警](09-observability-and-monitoring.md#ref-id1663) （中文（简体） ）。
- 内部技术团队，值 SRE 至[对其他内部技术团队的价值](02-the-value-of-reliability.md#ref-inttechtms_sre_valto) - [对其他内部技术团队的价值](02-the-value-of-reliability.md#ref-id1079)
- 面试过程，聘用 SRE，[招聘流程](05-sre-hiring-training-and-career-management.md#ref-id1326)
- 内在产品衡量标准，容量规划，[业务驱动的需求](15-capacity-planning.md#ref-id2258)
- IRM （事件响应 管理）平台，[示例：事件管理](13-automation-and-tooling.md#ref-id2034)
- IRTs （事件响应 组），[事件响应团队](10-incident-management-and-on-call.md#ref-id1801)

  - 备选案文

    - 协商一致驱动的反应，[替代方案](10-incident-management-and-on-call.md#ref-id1809)
    - 行政主管为事件指挥官，[高管担任事件指挥官](10-incident-management-and-on-call.md#ref-id1811)
  - 组织

    - 联邦事件响应，[组织方式](10-incident-management-and-on-call.md#ref-irt_org_fed) - [大型组织：联合开展事件响应](10-incident-management-and-on-call.md#ref-id1805)
    - 偶发群模型，[小型组织：组建首支事件响应团队](10-incident-management-and-on-call.md#ref-irt_org_princmod) - [小型组织：组建首支事件响应团队](10-incident-management-and-on-call.md#ref-id1806)
  - （a）技术政策影响，[对组织技术政策的影响](10-incident-management-and-on-call.md#ref-id1807)
  - 权衡，[潜在弊端](10-incident-management-and-on-call.md#ref-irts_trdofs) - [潜在弊端](10-incident-management-and-on-call.md#ref-id1808)

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## J

- Jevons paradox, [The Role of Humans](21-How-AI-Supports-SRE.md#ref-id2846)
-->

## J

- Jevons 悖论，[人的作用](21-how-ai-supports-sre.md#ref-id2846)

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
## K

- kitchen sink engagement scope, [Kitchen Sink](07-SRE-Engagement-Models.md#ref-id1469)
- knowledge graphs, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-knowgrph_obs)-[Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1644)
- knowledge-sharing sessions, [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1362)
- KPIs (key performance indicators), scorecards, [Scorecards](06-Organizational-Structures-for-SRE.md#ref-kpi_scrcrd)-[Case study: National retail chain](06-Organizational-Structures-for-SRE.md#ref-id1445)
-->

## K

- 厨房水槽接触范围，[全包型](07-sre-engagement-models.md#ref-id1469)
- 知识图，[可观测性与监控](09-observability-and-monitoring.md#ref-knowgrph_obs) - [可观测性与监控](09-observability-and-monitoring.md#ref-id1644)
- 知识共享会议，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1362)
- KPIs （关键业绩指标），记分卡，[记分卡](06-organizational-structures-for-sre.md#ref-kpi_scrcrd) - [案例研究：全国性零售连锁企业](06-organizational-structures-for-sre.md#ref-id1445)

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
## L

- labels, SLOs, [SLO Taxonomy](08-Service-Level-Objectives.md#ref-lab_slo)-[SLO Taxonomy](08-Service-Level-Objectives.md#ref-id1620)
- large language models (LLMs), [How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-id2728)
- last-mile training, [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-lstmletrn)-[Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1365)
- latency

  - alerting, statistical techniques, [The Mathematics of Latency Alerting](Appendix-F-The-Mathematics-of-Latency-Alerting.md#ref-lat-alrtstats)-[The Mathematics of Latency Alerting](Appendix-F-The-Mathematics-of-Latency-Alerting.md#ref-id2968)
  - data availability requirements, [Data Availability](16-Data-Management.md#ref-id2356)
  - high-availability telemetry, [High-Availability Telemetry](09-Observability-and-Monitoring.md#ref-lat_hiavtel)
  - traffic tagging, [Traffic Management and Tagging](15-Capacity-Planning.md#ref-id2267)
- latency thresholds, SLIs, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1566)
- leadership, responsibilities for resilience, [The Role of Leadership](17-Designing-for-Resilience.md#ref-id2450)
- learner profiles, reliability-focused training, [Identifying your target audiences and their training needs](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1346)
- learning

  - approach to learning from incidents, [Theoretical Research in the Field of Safety Science](11-Learning-from-Incidents.md#ref-lrn_applrninc)-[Theoretical Research in the Field of Safety Science](11-Learning-from-Incidents.md#ref-id1894)

    - failure in complex systems, [How Complex Systems Fail](11-Learning-from-Incidents.md#ref-lrn_app_fics)-[How Complex Systems Fail](11-Learning-from-Incidents.md#ref-id1920)
    - Paris Data Center outage, [Case Study: Paris Data Center Outage](11-Learning-from-Incidents.md#ref-lrn_app_pdco)-[Outcome](11-Learning-from-Incidents.md#ref-id1935)
    - resilience, [Four Concepts for Resilience](11-Learning-from-Incidents.md#ref-lrn_app_resil)-[Four Concepts for Resilience](11-Learning-from-Incidents.md#ref-id1924)
    - risk management, [Risk Management in a Dynamic Society](11-Learning-from-Incidents.md#ref-id1905)
    - Safety I and Safety II systems, [A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-lrn_app_safiii)-[A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-id1911)
    - Swiss cheese model, [The Swiss Cheese Model](11-Learning-from-Incidents.md#ref-id1898)
  - incident postmortems, [Principles and Practices](11-Learning-from-Incidents.md#ref-id1869)

    - operationalizing the principles, [Operationalizing the Principles](11-Learning-from-Incidents.md#ref-id1875)
    - principles, [Foundations](11-Learning-from-Incidents.md#ref-id1872)
    - sociotechnical system, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-lrn_incpst_sts)-[Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1888)
  - incident response, [Learning](10-Incident-Management-and-On-Call.md#ref-id1826)
  - relationship to culture, [How Learning Drives Culture](04-The-Cultural-Context-of-SRE.md#ref-leng_relcult)-[How Learning Drives Culture](04-The-Cultural-Context-of-SRE.md#ref-id1274)
  - toil as, [Toiling to learn](13-Automation-and-Tooling.md#ref-id2084)
- legal issues, data management, [Age of your users](16-Data-Management.md#ref-lgliss_datman)-[Restrictions on usage of data](16-Data-Management.md#ref-id2323)
- Leveson, Nancy, [Engineering a Safer World](11-Learning-from-Incidents.md#ref-id1926)
- lifecycle management, AI models, [Model lifecycle](20-How-SRE-Supports-AI.md#ref-id2799)
- linear chain of events causality model, [Limits of Traditional Causality Models](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-lcecausmod)-[Limits of Traditional Causality Models](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1948)
- LLMs (large language models), [How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-id2727)
- load shedding

  - overload management, [Server-Side Controls](17-Designing-for-Resilience.md#ref-id2533)
  - traffic management, [Criticality and load shedding](15-Capacity-Planning.md#ref-id2278)
- local automation, [Levels of Automation](13-Automation-and-Tooling.md#ref-id2020)
- Log4j, vulnerability incident response, [Log4j Vulnerability](22-SRE-in-Diverse-Environments.md#ref-lg4j_vuln)-[Log4j Vulnerability](22-SRE-in-Diverse-Environments.md#ref-id2952)
- logging events, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1637)
- Looney, John, [Implicit SLOs](08-Service-Level-Objectives.md#ref-id1628)
- low-traffic services, alerts, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1611)
-->

## L

- 标签，SLO，[SLO 分类](08-service-level-objectives.md#ref-lab_slo) - [SLO 分类](08-service-level-objectives.md#ref-id1620)
- 大语言模型 （大语言模型），[SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-id2728)
- 最后几英里训练，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-lstmletrn) - [针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1365)
- 延迟

  - 告警，统计技术，[延迟告警的数学原理](appendix-f-the-mathematics-of-latency-alerting.md#ref-lat-alrtstats) - [延迟告警的数学原理](appendix-f-the-mathematics-of-latency-alerting.md#ref-id2968)
  - 可用性 要求，[数据可用性](16-data-management.md#ref-id2356)
  - 高可用性遥测，[高可用性遥测](09-observability-and-monitoring.md#ref-lat_hiavtel)
  - 交通标记，[流量管理与标记](15-capacity-planning.md#ref-id2267)
- 延迟 阈值，SLI，[给初学者的建议](08-service-level-objectives.md#ref-id1566)
- 领导，责任 韧性，[领导层的作用](17-designing-for-resilience.md#ref-id2450)
- 学习者简介，注重可靠性的培训，[明确培训对象及其需求](05-sre-hiring-training-and-career-management.md#ref-id1346)
- 学习

  - 采取从事件中学习的方法，[安全科学领域的理论研究](11-learning-from-incidents.md#ref-lrn_applrninc) - [安全科学领域的理论研究](11-learning-from-incidents.md#ref-id1894)

    - 复杂系统中的失败，[复杂系统如何失效](11-learning-from-incidents.md#ref-lrn_app_fics) - [复杂系统如何失效](11-learning-from-incidents.md#ref-id1920)
    - 巴黎数据中心 服务中断，[案例研究：巴黎数据中心服务中断](11-learning-from-incidents.md#ref-lrn_app_pdco) - [结果](11-learning-from-incidents.md#ref-id1935)
    - 韧性, [关于韧性的四个概念](11-learning-from-incidents.md#ref-lrn_app_resil)-[关于韧性的四个概念](11-learning-from-incidents.md#ref-id1924)
    - 风险管理，[动态社会中的风险管理](11-learning-from-incidents.md#ref-id1905)
    - 安全 I 和安全 II 系统，[两种安全观](11-learning-from-incidents.md#ref-lrn_app_safiii) - [两种安全观](11-learning-from-incidents.md#ref-id1911)
    - 瑞士奶酪模型，[瑞士奶酪模型](11-learning-from-incidents.md#ref-id1898)
  - 事件事后复盘，[原则与实践](11-learning-from-incidents.md#ref-id1869)

    - 将原则付诸实施，[将原则付诸实践](11-learning-from-incidents.md#ref-id1875)
    - 原则，[基础原则](11-learning-from-incidents.md#ref-id1872)
    - 社会技术 系统，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-lrn_incpst_sts) - [改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1888)
  - 事件响应, [学习](10-incident-management-and-on-call.md#ref-id1826)
  - 文化关系，[学习如何推动文化发展](04-the-cultural-context-of-sre.md#ref-leng_relcult)-[学习如何推动文化发展](04-the-cultural-context-of-sre.md#ref-id1274)
  - 琐务 与[为了学习而处理琐务](13-automation-and-tooling.md#ref-id2084)
- 法律问题，数据管理，[用户年龄](16-data-management.md#ref-lgliss_datman) - [数据使用限制](16-data-management.md#ref-id2323)
- Leveson，Nancy，[用工程方法构建更安全的世界](11-learning-from-incidents.md#ref-id1926)
- 生命周期管理，AI 模型，[模型生命周期](20-how-sre-supports-ai.md#ref-id2799)
- 线性事件链因果模型，[传统因果模型的局限](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-lcecausmod) - [传统因果模型的局限](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1948)
- 大语言模型 （大语言模型），[SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-id2727)
- 装入缓冲

  - 超载管理，[服务端控制措施](17-designing-for-resilience.md#ref-id2533)
  - 交通管理，[关键程度与负载卸载](15-capacity-planning.md#ref-id2278)
- 本地自动化，[自动化的层次](13-automation-and-tooling.md#ref-id2020)
- log4j，脆弱性 事件响应，[Log4j 漏洞](22-sre-in-diverse-environments.md#ref-lg4j_vuln) - [Log4j 漏洞](22-sre-in-diverse-environments.md#ref-id2952)
- 伐木活动，[可观测性与监控](09-observability-and-monitoring.md#ref-id1637)
- Looney，John，[隐式 SLO](08-service-level-objectives.md#ref-id1628)
- 低流量服务，告警，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1611)

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
## M

- machine learning (see ML)
- maintenance, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1210)
- managed services, [Managed Services and Open Standards](03-Trends-in-Production.md#ref-id1113)
- management costs, unreliable systems, [Cost to Manage](02-The-Value-of-Reliability.md#ref-id1093)
- management cybernetics, building sociotechnical systems, [Complexity](18-Platform-Engineering-in-SRE.md#ref-id2622)
- manager training, [Manager training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1374)
- managers, [Team Roles](06-Organizational-Structures-for-SRE.md#ref-id1407)
- Manshreck, Tom, [Getting Started with Testing](14-Testing.md#ref-id2120)
- Maslow’s hierarchy of needs, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1070)
- maturation testing, [Other kinds of tests](14-Testing.md#ref-id2116)
- mature organizations, SRE practices, [Growing and Mature Organizations](02-The-Value-of-Reliability.md#ref-matorgs_sreprct)-[Centrally maintained tools](02-The-Value-of-Reliability.md#ref-id1100)
- maturity matrices, [Maturity Matrices](06-Organizational-Structures-for-SRE.md#ref-matmat)-[Visionary](06-Organizational-Structures-for-SRE.md#ref-id1429)
- MBT (model-based testing), [Formal methods for testing](14-Testing.md#ref-id2221)
- measurement culture, [Data-driven mindset](04-The-Cultural-Context-of-SRE.md#ref-mesrcltr)-[Data-driven mindset](04-The-Cultural-Context-of-SRE.md#ref-id1221)
- meetings, types, [Product Development](06-Organizational-Structures-for-SRE.md#ref-mtgs_typ)-[Product Development](06-Organizational-Structures-for-SRE.md#ref-id1419)
- mentoring, [Informal learning methods](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1351)
- Menzies, Tim, [Testing](14-Testing.md#ref-id2246)
- metrics, [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1547)

  - business efficiency, [Max utilization loss](20-How-SRE-Supports-AI.md#ref-met_buseff)-[Fragmentation loss](20-How-SRE-Supports-AI.md#ref-id2806)
  - defining reliability, [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-met_defrel)-[Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1162)
  - relative, [Extending Confidence Intervals to Relative Metrics: Alerting on Latencies](09-Observability-and-Monitoring.md#ref-id1771)
- Microsoft Azure, outcome-focused engagement model example, [Case Study: The Microsoft Azure Model](07-SRE-Engagement-Models.md#ref-msaz_outfocex)-[Takeaways](07-SRE-Engagement-Models.md#ref-id1523)
- mission statement, [The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-id1501)
- mitigations

  - as acceptable toil, [Toiling to mitigate](13-Automation-and-Tooling.md#ref-id2082)
  - automatic dashboard creation, [From Investigation to Automatic Mitigation](09-Observability-and-Monitoring.md#ref-id1664)
  - high-availability telemetry, [High-Availability Telemetry](09-Observability-and-Monitoring.md#ref-miti_hiavtel)-[High-Availability Telemetry](09-Observability-and-Monitoring.md#ref-id1671)
  - incident response, [Mitigation](10-Incident-Management-and-On-Call.md#ref-id1822), [Mitigation Versus Root Cause Analysis](21-How-AI-Supports-SRE.md#ref-id2865)
  - network hardware faults, automating, [Automated hardware fault mitigation](13-Automation-and-Tooling.md#ref-id2046)
  - per-customer alerting, [The Motivation for Per-Customer Reliability](08-Service-Level-Objectives.md#ref-id1580)
  - reverting system changes, [Safe Mitigations](17-Designing-for-Resilience.md#ref-mit_revsyschng)-[Safe Mitigations](17-Designing-for-Resilience.md#ref-id2473)
  - SRE engagement considerations, [Generic mitigations](07-SRE-Engagement-Models.md#ref-id1491)
- ML (machine learning), [How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-id2725)

  - early support, [How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-ml_sre_erlsup)-[How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-id2731)
  - terminology, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-ml_term)-[Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2741)
- ML goodput, [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2764)
- ML jobs, optimizing, [Job-Specific Optimizations](20-How-SRE-Supports-AI.md#ref-id2818)
- ML model workflow evaluation, [AI Workflow Evaluation](20-How-SRE-Supports-AI.md#ref-id2801)
- ML models

  - qualifying

    - across model lifecycle, [Model lifecycle](20-How-SRE-Supports-AI.md#ref-id2798)
    - evaluating complete workflow, [AI Workflow Evaluation](20-How-SRE-Supports-AI.md#ref-id2800)
  - qualifying candidate models, [Qualification of Candidate Models](20-How-SRE-Supports-AI.md#ref-id2795)

    - performance and quality testing, [Performance and quality](20-How-SRE-Supports-AI.md#ref-id2796)
  - qualifying for production, [How SRE Qualifies New Architectures and Models](20-How-SRE-Supports-AI.md#ref-id2785)

    - accelerator hardware, [Product Lifecycle Integration](20-How-SRE-Supports-AI.md#ref-id2787)
    - continuous hardware qualification, [Continuous Hardware Qualification](20-How-SRE-Supports-AI.md#ref-id2789)
    - SLO-eligible accelerators, [What It Means for Accelerators to be SLO-Eligible](20-How-SRE-Supports-AI.md#ref-id2791)
  - stages of creation, [Model Creation](20-How-SRE-Supports-AI.md#ref-mlmod_stgcreat)-[Model Creation](20-How-SRE-Supports-AI.md#ref-id2758)
- ML system architecture, [Delivering AI and ML Systems](20-How-SRE-Supports-AI.md#ref-mlsysarch)-[Delivering AI and ML Systems](20-How-SRE-Supports-AI.md#ref-id2746)
- ML workloads

  - optimization, [Job-Specific Optimizations](20-How-SRE-Supports-AI.md#ref-id2817)
  - schedulers, features, [Scheduling Primitives](20-How-SRE-Supports-AI.md#ref-mlwrkld_shdlr_ftrs)-[Scheduling Primitives](20-How-SRE-Supports-AI.md#ref-id2814)
- mobile devices, monitoring, [Device considerations](09-Observability-and-Monitoring.md#ref-id1708)
- mobility of SREs, support for, [SRE-Internal Collaboration](06-Organizational-Structures-for-SRE.md#ref-id1420)
- model checking verifiers, [Model checking](14-Testing.md#ref-id2211)

  - compared to theorem proving, [Comparing the Two Approaches](14-Testing.md#ref-id2217)
- model deployment, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1207)
- model serving stacks, [Model Serving](20-How-SRE-Supports-AI.md#ref-id2752)
- model serving workloads, SLOs, [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-msw_slo)-[Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2773)
- model training, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1206)
- model-based testing (MBT), [Formal methods for testing](14-Testing.md#ref-id2220)
- models

  - dependency modeling, [Representations and Controls](17-Designing-for-Resilience.md#ref-mod_depmod)-[Representations and Controls](17-Designing-for-Resilience.md#ref-id2493)
  - hierarchy of tests, [Models of Testing](14-Testing.md#ref-mods_hiertsts)-[Models of Testing](14-Testing.md#ref-id2104)
  - performance, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2737)
  - quality, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2736)
  - stages of creation, [Model Creation](20-How-SRE-Supports-AI.md#ref-mod_stgcreat)-[Model Creation](20-How-SRE-Supports-AI.md#ref-id2757)
  - training, [Model Creation](20-How-SRE-Supports-AI.md#ref-mod_trn)-[Model Creation](20-How-SRE-Supports-AI.md#ref-id2759)
- Monarch, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1186)
- monitoring, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1634)

  - (see also observability)
  - AI considerations, [Observability and AI](09-Observability-and-Monitoring.md#ref-mon_aicons)-[AI Approaches to Proactive Monitoring](09-Observability-and-Monitoring.md#ref-id1775)
  - alerting systems, handling relative metrics, [Extending Confidence Intervals to Relative Metrics: Alerting on Latencies](09-Observability-and-Monitoring.md#ref-id1770)
  - alerting, binomial distribution, [Alerting with the Binomial Distribution](09-Observability-and-Monitoring.md#ref-mon_alrt_bidist)-[Composing SLOs](09-Observability-and-Monitoring.md#ref-id1764)
  - analytics systems

    - design considerations, [Analytics monitoring systems](09-Observability-and-Monitoring.md#ref-id1678)
    - user experience considerations, [Seamless User Experience](09-Observability-and-Monitoring.md#ref-id1683)
  - CUJ-focused SLOs, [CUJ-focused SLOs](09-Observability-and-Monitoring.md#ref-mon_cujslo)-[CUJ-focused SLOs](09-Observability-and-Monitoring.md#ref-id1730)
  - customer-centric, [Customer-Centric Monitoring](09-Observability-and-Monitoring.md#ref-id1717)

    - measuring reliability, [Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-mon_custcen_rel)-[Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-id1723)
  - Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1009)
  - four golden signals, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1632)
  - high-availability systems

    - design considerations, [High-availability monitoring systems](09-Observability-and-Monitoring.md#ref-id1676)
    - user experience considerations, [Seamless User Experience](09-Observability-and-Monitoring.md#ref-id1681)
  - imperfection of, [The Imperfect Lens of Monitoring](09-Observability-and-Monitoring.md#ref-id1761)
  - limitations, [Understanding the Limits: Cardinality and Noise](09-Observability-and-Monitoring.md#ref-id1762)
  - mobile devices, [Device considerations](09-Observability-and-Monitoring.md#ref-id1709)
  - outage prevention and detection, [Defense in Depth](09-Observability-and-Monitoring.md#ref-id1725)

    - automated CUJ change supervision, [Automated CUJ change supervision](09-Observability-and-Monitoring.md#ref-mon_opdet_autcuj)-[Automated CUJ change supervision](09-Observability-and-Monitoring.md#ref-id1727)
  - supporting infrastructure, [Supporting infrastructure](09-Observability-and-Monitoring.md#ref-mon_supinf)-[Supporting infrastructure](09-Observability-and-Monitoring.md#ref-id1735)
  - system state, [Seeing Like a State Machine](18-Platform-Engineering-in-SRE.md#ref-id2672)

    - making risk legible, [Legibility and Introspection](18-Platform-Engineering-in-SRE.md#ref-id2675)
    - remediating risk, [Remediation](18-Platform-Engineering-in-SRE.md#ref-id2681)
    - system health, [Legibility and Introspection](18-Platform-Engineering-in-SRE.md#ref-id2679)
  - toil reduction, [AI for Toil Reduction](09-Observability-and-Monitoring.md#ref-id1778)
  - traditional, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-mon_trad)-[Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1633)
- mortgage lenders, retrofitting SRE practices case study, [Case Study: Large-Scale Mortgage Lender](22-SRE-in-Diverse-Environments.md#ref-mortlndrs_retrofit)-[The results](22-SRE-in-Diverse-Environments.md#ref-id2934)
- multiple hypotheses approach, incident response, [Multiple hypotheses](10-Incident-Management-and-On-Call.md#ref-id1821)
-->

## M

- 机器学习 （见 ML）。
- 维护，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1210)
- 管理服务，[托管服务与开放标准](03-trends-in-production.md#ref-id1113)
- （b）管理费用，不可靠的系统，[管理成本](02-the-value-of-reliability.md#ref-id1093)
- 管理网络信息，建筑 社会技术 系统，[复杂性](18-platform-engineering-in-sre.md#ref-id2622)
- 管理人员培训，[管理者培训](05-sre-hiring-training-and-career-management.md#ref-id1374)
- 管理人员，[团队角色](06-organizational-structures-for-sre.md#ref-id1407)
- Manshreck，Tom，[测试入门](14-testing.md#ref-id2120)
- Maslow 的需求等级，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1070)
- 成熟测试，[其他类型的测试](14-testing.md#ref-id2116)
- 成熟组织，SRE 做法，[成长型与成熟型组织](02-the-value-of-reliability.md#ref-matorgs_sreprct)-[集中维护的工具](02-the-value-of-reliability.md#ref-id1100)
- 成熟矩阵，[成熟度矩阵](06-organizational-structures-for-sre.md#ref-matmat) - [前瞻阶段](06-organizational-structures-for-sre.md#ref-id1429)
- MBT （基于模型的测试），[用于测试的形式化方法](14-testing.md#ref-id2221)
- 测量文化，[数据驱动的思维方式](04-the-cultural-context-of-sre.md#ref-mesrcltr) - [数据驱动的思维方式](04-the-cultural-context-of-sre.md#ref-id1221)
- 会议，类型，[产品开发](06-organizational-structures-for-sre.md#ref-mtgs_typ) - [产品开发](06-organizational-structures-for-sre.md#ref-id1419)
- 辅导，[非正式学习方法](05-sre-hiring-training-and-career-management.md#ref-id1351)
- Mensies，Tim，[测试](14-testing.md#ref-id2246)
- 度量衡，[SLO 基础](08-service-level-objectives.md#ref-id1547)

  - 业务效率，[最大利用率损失](20-how-sre-supports-ai.md#ref-met_buseff) - [碎片化损失](20-how-sre-supports-ai.md#ref-id2806)
  - 定义可靠性，[组织如何重新思考可靠性](03-trends-in-production.md#ref-met_defrel) - [组织如何重新思考可靠性](03-trends-in-production.md#ref-id1162)
  - 相对，[将置信区间扩展到相对指标：延迟告警](09-observability-and-monitoring.md#ref-id1771)
- Microsoft Azure，注重结果的接触模式实例，[案例研究：Microsoft Azure 模式](07-sre-engagement-models.md#ref-msaz_outfocex) - [要点](07-sre-engagement-models.md#ref-id1523)
- 任务说明，[早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-id1501)
- 缓解

  - 以琐务，[为了缓解影响而处理琐务](13-automation-and-tooling.md#ref-id2082)为可接受值
  - 自动仪表板创建，[从排查问题到自动缓解故障](09-observability-and-monitoring.md#ref-id1664)
  - 高可用性遥测，[高可用性遥测](09-observability-and-monitoring.md#ref-miti_hiavtel) - [高可用性遥测](09-observability-and-monitoring.md#ref-id1671)
  - 事件响应, [缓解影响](10-incident-management-and-on-call.md#ref-id1822), [缓解影响与根因分析](21-how-ai-supports-sre.md#ref-id2865)
  - 网络硬件故障，自动化，[自动缓解硬件故障](13-automation-and-tooling.md#ref-id2046)
  - 每名客户告警，[为什么要衡量单个客户体验到的可靠性](08-service-level-objectives.md#ref-id1580)
  - 返回系统更改，[安全的缓解措施](17-designing-for-resilience.md#ref-mit_revsyschng) - [安全的缓解措施](17-designing-for-resilience.md#ref-id2473)
  - SRE 参与方面的考虑，[通用缓解措施](07-sre-engagement-models.md#ref-id1491)
- ML (机器学习), [SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-id2725)

  - 早期支持，[SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-ml_sre_erlsup) - [SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-id2731)
  - 术语，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-ml_term) - [机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2741)
- ML 良好产出，[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2764)
- ML 工作，优化，[针对特定作业的优化](20-how-sre-supports-ai.md#ref-id2818)
- ML 工作流程模型评价，[AI 工作流评估](20-how-sre-supports-ai.md#ref-id2801)
- ML 型号

  - 合格

    - 跨模型生命周期，[模型生命周期](20-how-sre-supports-ai.md#ref-id2798)
    - 评估完整的工作流程，[AI 工作流评估](20-how-sre-supports-ai.md#ref-id2800)
  - 合格候选人模式，[候选模型的验证](20-how-sre-supports-ai.md#ref-id2795)

    - 性能和质量测试，[性能与质量](20-how-sre-supports-ai.md#ref-id2796)
  - 有资格生产，[SRE 如何验证新架构和新模型](20-how-sre-supports-ai.md#ref-id2785)

    - 加速器硬件，[融入产品生命周期](20-how-sre-supports-ai.md#ref-id2787)
    - 连续硬件资格，[持续验证硬件](20-how-sre-supports-ai.md#ref-id2789)
    - SLO- 符合条件的加速器，[加速器满足 SLO 要求意味着什么](20-how-sre-supports-ai.md#ref-id2791)
  - 创建阶段，[模型创建](20-how-sre-supports-ai.md#ref-mlmod_stgcreat)-[模型创建](20-how-sre-supports-ai.md#ref-id2758)
- ML 系统架构，[交付 AI 与机器学习系统](20-how-sre-supports-ai.md#ref-mlsysarch) - [交付 AI 与机器学习系统](20-how-sre-supports-ai.md#ref-id2746)
- ML 工作量

  - 优化，[针对特定作业的优化](20-how-sre-supports-ai.md#ref-id2817)
  - 调度器，功能，[调度原语](20-how-sre-supports-ai.md#ref-mlwrkld_shdlr_ftrs) - [调度原语](20-how-sre-supports-ai.md#ref-id2814)
- 移动设备，监控，[设备方面的考虑](09-observability-and-monitoring.md#ref-id1708)
- SRE 的流动性，支持，[SRE 内部协作](06-organizational-structures-for-sre.md#ref-id1420)
- 模型检查验证器，[模型检查](14-testing.md#ref-id2211)

  - 与定理相比，证明，[两种方法的比较](14-testing.md#ref-id2217)
- 型号 部署，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1207)
- 模式服务堆栈，[模型服务](20-how-sre-supports-ai.md#ref-id2752)
- 服务工作量模式，SLO、[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-msw_slo)-[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2773)
- 模式培训，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1206)
- 模型测试 （MBT），[用于测试的形式化方法](14-testing.md#ref-id2220)
- 模型

  - 依赖模型，[表示方式与控制措施](17-designing-for-resilience.md#ref-mod_depmod) - [表示方式与控制措施](17-designing-for-resilience.md#ref-id2493)
  - 等级测试，[测试模型](14-testing.md#ref-mods_hiertsts) - [测试模型](14-testing.md#ref-id2104)
  - 表演，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2737)
  - 质量，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2736)
  - 创建阶段，[模型创建](20-how-sre-supports-ai.md#ref-mod_stgcreat)-[模型创建](20-how-sre-supports-ai.md#ref-id2757)
  - 培训，[模型创建](20-how-sre-supports-ai.md#ref-mod_trn) - [模型创建](20-how-sre-supports-ai.md#ref-id2759)
- 君主，[Google 的生产环境](03-trends-in-production.md#ref-id1186)
- 监控，[可观测性与监控](09-observability-and-monitoring.md#ref-id1634)

  - （另见可观测性）
  - AI 考虑，[可观测性与 AI](09-observability-and-monitoring.md#ref-mon_aicons) - [运用 AI 进行主动监控](09-observability-and-monitoring.md#ref-id1775)
  - 告警 系统，处理相对度量衡，[将置信区间扩展到相对指标：延迟告警](09-observability-and-monitoring.md#ref-id1770)
  - 告警，二元分布，[利用二项分布设置告警](09-observability-and-monitoring.md#ref-mon_alrt_bidist) - [组合 SLO](09-observability-and-monitoring.md#ref-id1764)
  - 分析系统

    - 设计方面的考虑，[分析型监控系统](09-observability-and-monitoring.md#ref-id1678)
    - 用户体验考虑，[流畅的用户体验](09-observability-and-monitoring.md#ref-id1683)
  - CUJ- 聚焦 SLO，[以关键用户路径为中心的 SLO](09-observability-and-monitoring.md#ref-mon_cujslo) - [以关键用户路径为中心的 SLO](09-observability-and-monitoring.md#ref-id1730)
  - 以客户为中心，[以客户为中心的监控](09-observability-and-monitoring.md#ref-id1717)

    - 可靠性测量，[衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-mon_custcen_rel) - [衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-id1723)
  - 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1009)
  - 四个金色信号，[可观测性与监控](09-observability-and-monitoring.md#ref-id1632)
  - 可用性 系统

    - 设计方面的考虑，[高可用性监控系统](09-observability-and-monitoring.md#ref-id1676)
    - 用户体验考虑，[流畅的用户体验](09-observability-and-monitoring.md#ref-id1681)
  - 不完整，[监控视角的局限](09-observability-and-monitoring.md#ref-id1761)
  - 限制，[理解基数与噪声带来的限制](09-observability-and-monitoring.md#ref-id1762)
  - 移动设备，[设备方面的考虑](09-observability-and-monitoring.md#ref-id1709)
  - 服务中断 预防和检测，[纵深防御](09-observability-and-monitoring.md#ref-id1725)

    - 自动 CUJ 更改监管，[自动监管关键用户路径的变化](09-observability-and-monitoring.md#ref-mon_opdet_autcuj) - [自动监管关键用户路径的变化](09-observability-and-monitoring.md#ref-id1727)
  - 支持基础设施，[配套基础设施](09-observability-and-monitoring.md#ref-mon_supinf) - [配套基础设施](09-observability-and-monitoring.md#ref-id1735)
  - 系统状态，[从状态机的视角看问题](18-platform-engineering-in-sre.md#ref-id2672)

    - 使风险可以辨认，[可理解性与自省能力](18-platform-engineering-in-sre.md#ref-id2675)
    - 补救风险，[补救措施](18-platform-engineering-in-sre.md#ref-id2681)
    - （a） 系统健康，[可理解性与自省能力](18-platform-engineering-in-sre.md#ref-id2679)
  - 琐务 减少，[用 AI 减少琐务](09-observability-and-monitoring.md#ref-id1778)
  - 传统，[可观测性与监控](09-observability-and-monitoring.md#ref-mon_trad) - [可观测性与监控](09-observability-and-monitoring.md#ref-id1633)
- 抵押贷款人，改造 SRE 做法案例研究，[案例研究：大型抵押贷款机构](22-sre-in-diverse-environments.md#ref-mortlndrs_retrofit) - [成果](22-sre-in-diverse-environments.md#ref-id2934)
- 多种假设方法，事件响应，[多种假设](10-incident-management-and-on-call.md#ref-id1821)

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
## N

- network hardware, automating fault mitigation, [Automated hardware fault mitigation](13-Automation-and-Tooling.md#ref-id2045)
- network segmentation, fault injection testing, [Testing Infrastructure](14-Testing.md#ref-id2189)
- new hire training ROI, [The case for investment in training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1339)
- nonfunctional requirements (NFRs), [Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-nfrs)-[Measuring Experienced Reliability](09-Observability-and-Monitoring.md#ref-id1722)

  - software development, [The SDLC and Non-Functional Requirements](19-SRE-at-the-Tipping-Point.md#ref-id2695)
-->

## N

- 网络硬件，自动减少故障，[自动缓解硬件故障](13-automation-and-tooling.md#ref-id2045)
- 网络分割、故障注入测试，[测试基础设施](14-testing.md#ref-id2189)
- 新聘培训 ROI，[为什么值得投资培训](05-sre-hiring-training-and-career-management.md#ref-id1339)
- （NFRs、[衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-nfrs) - [衡量用户实际体验到的可靠性](09-observability-and-monitoring.md#ref-id1722)

  - 软件开发，[软件开发生命周期与非功能性需求](19-sre-at-the-tipping-point.md#ref-id2695)

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## O

- observability, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1209), [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-observ)-[Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1655)

  - (see also monitoring)
  - AI dev issues, [Observability and Monitoring](19-SRE-at-the-Tipping-Point.md#ref-id2720)
  - AI systems, [The Observability of AI Systems](09-Observability-and-Monitoring.md#ref-id1701)

    - challenges, [Practical Observability and Capacity Challenges](20-How-SRE-Supports-AI.md#ref-id2777)
  - automation, [Observability](13-Automation-and-Tooling.md#ref-id2090)
  - configuration, [Configuration basics](14-Testing.md#ref-id2131)
  - data value versus storage cost, [Observability Data—Value Versus Cost](09-Observability-and-Monitoring.md#ref-id1741)

    - Horizontal Monitoring Data, [Horizontal Monitoring Data: A Centralized Approach](09-Observability-and-Monitoring.md#ref-obsrv_datvcst_hmd)-[Horizontal Monitoring Data: A Centralized Approach](09-Observability-and-Monitoring.md#ref-id1745)
    - resource constraints considerations, [Observability Data Retention](09-Observability-and-Monitoring.md#ref-id1742)
  - distributed request tracing, [Distributed Tracing as a Critical Primitive](03-Trends-in-Production.md#ref-id1145)
  - dynamic dashboard templates, [From Manual to Out-of-the-Box Dashboards](09-Observability-and-Monitoring.md#ref-obsrv_dyndshtemp)-[From Manual to Out-of-the-Box Dashboards](09-Observability-and-Monitoring.md#ref-id1658)
  - eBPF, [The Opportunity of eBPF with Observability](09-Observability-and-Monitoring.md#ref-id1700)
  - enhanced, AI system security, [Enhanced Observability for AI Security](20-How-SRE-Supports-AI.md#ref-id2837)
  - high-cardinality data, [Quality over Quantity](03-Trends-in-Production.md#ref-id1150)
  - importance to production health, [Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1038)
  - infrastructure improvements, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1056)
  - intelligent alerts, [From Static Thresholds to Intelligent Alerting](09-Observability-and-Monitoring.md#ref-obsrv_intalrt)-[From Static Thresholds to Intelligent Alerting](09-Observability-and-Monitoring.md#ref-id1661)
  - managing data

    - data categorization, [Data Categorization](09-Observability-and-Monitoring.md#ref-obs_mandat_cat)-[Data Categorization](09-Observability-and-Monitoring.md#ref-id1751)
    - regulatory compliance, [Observability Data: Privacy, Compliance and Security Concerns](09-Observability-and-Monitoring.md#ref-id1749), [Compliance by Design](09-Observability-and-Monitoring.md#ref-obs_mandat_regcomp)-[Encrypted data](09-Observability-and-Monitoring.md#ref-id1756)
  - modern approach, [From Monitoring to Observability: A Modern Approach](09-Observability-and-Monitoring.md#ref-id1656)
  - OpenTelemetry, [The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-id1687)

    - benefits, [The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-obsrv_otel_ben)-[The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-id1691)
    - components, [The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-obsrv_otel_comp)-[The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-id1689)
  - platform selection considerations, [Present Challenges and the Future](09-Observability-and-Monitoring.md#ref-id1697)
  - privacy and security considerations, E2E, [E2E Observability Privacy and Security Considerations](09-Observability-and-Monitoring.md#ref-observ_secpriv_ete)-[E2E Observability Privacy and Security Considerations](09-Observability-and-Monitoring.md#ref-id1758)
  - solutions case study, [Case Study: Waze Telemetry over Time](09-Observability-and-Monitoring.md#ref-id1694)
  - system health, [Quality over Quantity](03-Trends-in-Production.md#ref-id1146)
  - tooling standardization considerations, [To Standardize or Not to Standardize](09-Observability-and-Monitoring.md#ref-obsrv_tolstndcons)-[To Standardize or Not to Standardize](09-Observability-and-Monitoring.md#ref-id1685)
  - value of open approach to, [Democratization of Access](03-Trends-in-Production.md#ref-id1152)
- observability analytics, [High-Availability Telemetry Versus Analytics Telemetry](09-Observability-and-Monitoring.md#ref-id1668)
- on-call learning checklist, [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1359)
- on-call requirement, [On-Call Considerations](06-Organizational-Structures-for-SRE.md#ref-id1412), [Service Lifecycle Engagement](07-SRE-Engagement-Models.md#ref-id1540)

  - AI role, [On-call Handoff](10-Incident-Management-and-On-Call.md#ref-id1860)
  - career management considerations, [Attrition and Retention](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1382)
  - incident response

    - disengaging, [Collaboration and Communication](10-Incident-Management-and-On-Call.md#ref-id1827)
    - IRM platform, [Example: Incident Management](13-Automation-and-Tooling.md#ref-id2033)
  - responsibilities, [Foundations of On-Call](10-Incident-Management-and-On-Call.md#ref-id1783)
  - tiered engagement model, [A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-id1510)
- on-call rotation, [Traditional role of SRE on-call](22-SRE-in-Diverse-Environments.md#ref-id2938)

  - escalation rotations, [Escalation Rotations](10-Incident-Management-and-On-Call.md#ref-id1795)
  - implementation considerations

    - customer requirements, [Customer Requirements](10-Incident-Management-and-On-Call.md#ref-id1793)
    - managing variables, [Additional Implementation Considerations](10-Incident-Management-and-On-Call.md#ref-id1794)
  - paging load, [Optimal Paging Load](10-Incident-Management-and-On-Call.md#ref-id1786)
  - response time requirements, [Response Time to Notifications](10-Incident-Management-and-On-Call.md#ref-oncll_restmreq)-[Response Time to Notifications](10-Incident-Management-and-On-Call.md#ref-id1790)

    - effect of system properties, [System Properties](10-Incident-Management-and-On-Call.md#ref-id1792)
  - responsibilities, [Foundations of On-Call](10-Incident-Management-and-On-Call.md#ref-id1784)
  - schedules, [Hours of Availability](10-Incident-Management-and-On-Call.md#ref-id1788)
- onboarding (see hiring)
- online machine learning, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2738)

  - data-quality SLOs, [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-oml_dqslo)-[Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2768)
- OODA model, incident response, [OODA](10-Incident-Management-and-On-Call.md#ref-id1820)
- open data standards, [The Mythical Single Pane of Glass](03-Trends-in-Production.md#ref-id1142)
- open standards, [Managed Services and Open Standards](03-Trends-in-Production.md#ref-opstnds)-[Managed Services and Open Standards](03-Trends-in-Production.md#ref-id1115)

  - observability solutions, [The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-opstnd_obsrvsol)-[Case Study: Waze Telemetry over Time](09-Observability-and-Monitoring.md#ref-id1696)
- OpenTelemetry, [The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-id1688)

  - benefits, [The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-otel_ben)-[The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-id1692)
  - components, [The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-otel_comp)-[The Advent of OpenTelemetry](09-Observability-and-Monitoring.md#ref-id1690)
- operating expenditure (OpEx), [Capacity Management 2.0](03-Trends-in-Production.md#ref-id1108)
- operational boundaries, importance, [Organizational, Process, and Access Constraints](22-SRE-in-Diverse-Environments.md#ref-id2920)
- operational overload, [Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1041)
- operational readiness, establishing, [Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1297)
- operations

  - speed of, automation considerations, [Speed of Operations](13-Automation-and-Tooling.md#ref-id2091)
  - SRE approach, [A Software Engineering Approach to Operations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-ops_sreappch)-[A Software Engineering Approach to Operations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1006)
- OpEx (operating expenditure), [Capacity Management 2.0](03-Trends-in-Production.md#ref-id1109)
- opportunity costs, unreliable systems, [Opportunity Costs](02-The-Value-of-Reliability.md#ref-id1086)
- ops teams, compared to SRE, [The Value of SRE](02-The-Value-of-Reliability.md#ref-id1074)
- oracle problem in testing, [Formal methods for testing](14-Testing.md#ref-id2218)
- organic capacity demand, [Demand Forecasting](15-Capacity-Planning.md#ref-id2250)
- organizational culture, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1030), [Key Elements of a Reliability-Focused Culture](04-The-Cultural-Context-of-SRE.md#ref-id1217)

  - (see also culture)
  - benchmarking through confidence assessment, [Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-orgcltr_bnchmconf)-[Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-id1280)
  - benefits of healthy, [The Empirical Link: Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-orgcult)-[SRE Practices, Reliability, and Practitioner Well-Being](04-The-Cultural-Context-of-SRE.md#ref-id1259)
  - blamelessness, [Blamelessness and blame awareness](04-The-Cultural-Context-of-SRE.md#ref-id1235)
  - collaboration and shared responsibility, [Collaboration and shared responsibility](04-The-Cultural-Context-of-SRE.md#ref-orgcult-relfoc_colab)-[Outside SRE](04-The-Cultural-Context-of-SRE.md#ref-id1231)
  - data-driven mindset, [Data-driven mindset](04-The-Cultural-Context-of-SRE.md#ref-orgcult-relfoc_ddmndst)-[Data-driven mindset](04-The-Cultural-Context-of-SRE.md#ref-id1222)
  - DORA, [DORA’s Findings on Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-orgcltr_dora)-[DORA’s Findings on Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-id1249)

    - culture and performance, [The Empirical Link: Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-id1251)
  - effect of training, [Tailoring Training to Different Audiences](04-The-Cultural-Context-of-SRE.md#ref-orgclt_efttrn)-[Tailoring Training to Different Audiences](04-The-Cultural-Context-of-SRE.md#ref-id1283)
  - empowerment, [Empowerment](04-The-Cultural-Context-of-SRE.md#ref-orgclt_relfoc_empwr)-[Empowerment](04-The-Cultural-Context-of-SRE.md#ref-id1247)
  - fostering, [Fostering a Reliability-Focused Culture](04-The-Cultural-Context-of-SRE.md#ref-id1219)
  - generative, characteristics, [Characteristics of a Generative Culture](04-The-Cultural-Context-of-SRE.md#ref-orgcult_gen_chrst)-[Characteristics of a Generative Culture](04-The-Cultural-Context-of-SRE.md#ref-id1269)
  - key elements, [Key Elements of a Reliability-Focused Culture](04-The-Cultural-Context-of-SRE.md#ref-id1218)
  - malicious actions, [Blamelessness and blame awareness](04-The-Cultural-Context-of-SRE.md#ref-id1240)
  - postmortems, [Learning and continuous improvement](04-The-Cultural-Context-of-SRE.md#ref-id1233)
  - psychological safety, [Psychological safety](04-The-Cultural-Context-of-SRE.md#ref-id1241)
  - relationship to learning, [How Learning Drives Culture](04-The-Cultural-Context-of-SRE.md#ref-orgcltr_rellrn)-[How Learning Drives Culture](04-The-Cultural-Context-of-SRE.md#ref-id1273)
  - shifting focus and effort, [Shifting team focus and effort](04-The-Cultural-Context-of-SRE.md#ref-id1315)
  - SRE, [To Organizational Culture](02-The-Value-of-Reliability.md#ref-orgcultr_sre_valto)-[To Organizational Culture](02-The-Value-of-Reliability.md#ref-id1080)
  - trust, [Trust](04-The-Cultural-Context-of-SRE.md#ref-orgclt_relfoc_trst)-[Trust](04-The-Cultural-Context-of-SRE.md#ref-id1244)
  - types, [Westrum’s Typology of Organizational Culture](04-The-Cultural-Context-of-SRE.md#ref-id1264)
- organizational learning, layered postmortem reviews, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1884)
- organizational reliability, phases, [Maturity Matrices](06-Organizational-Structures-for-SRE.md#ref-orgrel_phss)-[Visionary](06-Organizational-Structures-for-SRE.md#ref-id1431)
- organizational structures, focus, [Scoping SRE Engagements](07-SRE-Engagement-Models.md#ref-id1467)
- organizations

  - centralized versus decentralized SRE implementation, [Centralization Versus Decentralization](06-Organizational-Structures-for-SRE.md#ref-orgs_cendecen)-[Centralization Versus Decentralization](06-Organizational-Structures-for-SRE.md#ref-id1388)

    - career path considerations, [Career path](06-Organizational-Structures-for-SRE.md#ref-id1393)
    - colocation with supported services, [Context and expertise](06-Organizational-Structures-for-SRE.md#ref-id1391)
    - cost-effectiveness, [Economies of scale](06-Organizational-Structures-for-SRE.md#ref-id1395)
    - hybrid approach, [Hybrid Approaches](06-Organizational-Structures-for-SRE.md#ref-orgs_cendecen_hybrid)-[Hybrid Approaches](06-Organizational-Structures-for-SRE.md#ref-id1399)
    - sense of ownership, [Ownership](06-Organizational-Structures-for-SRE.md#ref-orgs_cendecen_ownrshp)-[Ownership](06-Organizational-Structures-for-SRE.md#ref-id1392)
  - maturity level and SRE practices, [Early-Stage and Smaller Organizations](02-The-Value-of-Reliability.md#ref-orgs_matorg_sreprct)-[Centrally maintained tools](02-The-Value-of-Reliability.md#ref-id1101)
  - maturity matrices, [Maturity Matrices](06-Organizational-Structures-for-SRE.md#ref-org_matmat)-[Visionary](06-Organizational-Structures-for-SRE.md#ref-id1430)
- outages, [Incidents, Outages, and Bugs](10-Incident-Management-and-On-Call.md#ref-id1780)

  - AI role in incident response, [Outage Communication](10-Incident-Management-and-On-Call.md#ref-id1853)
  - Paris Data Center case study, [Case Study: Paris Data Center Outage](11-Learning-from-Incidents.md#ref-out_pdco)-[Outcome](11-Learning-from-Incidents.md#ref-id1938)
  - planning for, [Planning for Outages and Incidents](15-Capacity-Planning.md#ref-out_plnng)-[Planning for Outages and Incidents](15-Capacity-Planning.md#ref-id2284)
  - responsibilities of teams, [The Role of Teams](17-Designing-for-Resilience.md#ref-id2447)
  - triaging, [Triage](10-Incident-Management-and-On-Call.md#ref-id1814)
- outcome-focused SRE engagement model, [An Outcome-Focused Approach](07-SRE-Engagement-Models.md#ref-outfoc)-[An Outcome-Focused Approach](07-SRE-Engagement-Models.md#ref-id1517)

  - Microsoft Azure, [Case Study: The Microsoft Azure Model](07-SRE-Engagement-Models.md#ref-outfoc_msaz)-[Takeaways](07-SRE-Engagement-Models.md#ref-id1525)
  - Persistent Disk SRE team example, [Case Study: Outcomes-Focused Engagements in Persistent Disk](07-SRE-Engagement-Models.md#ref-outfoc_pdsreex)-[Results](07-SRE-Engagement-Models.md#ref-id1522)
  - Walt Disney Company, [Disney Global SRE: Embedding Reliability Across the Magic](07-SRE-Engagement-Models.md#ref-outfoc_wdc)-[The Results](07-SRE-Engagement-Models.md#ref-id1532)
- overload management, [Overload Management](17-Designing-for-Resilience.md#ref-ovrldman)-[Overload Management](17-Designing-for-Resilience.md#ref-id2524)

  - adaptive throttling, [Client-Side Controls](17-Designing-for-Resilience.md#ref-olod_adthr)-[Client-Side Controls](17-Designing-for-Resilience.md#ref-id2541)
  - cascading failures, [Avoiding Cascading Failures](17-Designing-for-Resilience.md#ref-id2528)
  - isolating failures, [Isolating Overload](17-Designing-for-Resilience.md#ref-olod_isoflrs)-[Isolating Overload](17-Designing-for-Resilience.md#ref-id2545)
  - load shedding and graceful degradation, [Server-Side Controls](17-Designing-for-Resilience.md#ref-id2532)
  - mitigations, [Actionable Mitigations](17-Designing-for-Resilience.md#ref-id2548)
  - request retry logic, [Client-Side Controls](17-Designing-for-Resilience.md#ref-id2537)
- overprovisioning, [Capacity Efficiency](15-Capacity-Planning.md#ref-id2289)
-->

## O

- 可观测性, [AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1209), [可观测性与监控](09-observability-and-monitoring.md#ref-observ)-[可观测性与监控](09-observability-and-monitoring.md#ref-id1655)

  - （另见监控）
  - AI dev issues，[可观测性与监控](19-sre-at-the-tipping-point.md#ref-id2720) （中文（简体） ）。
  - AI 系统，[AI 系统的可观测性](09-observability-and-monitoring.md#ref-id1701)

    - 挑战，[可观测性与容量方面的实际挑战](20-how-sre-supports-ai.md#ref-id2777)
  - 自动化，[可观测性](13-automation-and-tooling.md#ref-id2090)
  - 配置，[配置基础](14-testing.md#ref-id2131)
  - 数据值与存储成本，[可观测性数据的价值与成本](09-observability-and-monitoring.md#ref-id1741)

    - 水平监控数据，[横向监控数据的集中管理](09-observability-and-monitoring.md#ref-obsrv_datvcst_hmd) - [横向监控数据的集中管理](09-observability-and-monitoring.md#ref-id1745)
    - 资源限制因素，[可观测性数据的保留](09-observability-and-monitoring.md#ref-id1742)
  - 分布式请求追踪，[分布式追踪这一关键基础能力](03-trends-in-production.md#ref-id1145)
  - 动态仪表板模板，[从手工搭建到开箱即用的仪表盘](09-observability-and-monitoring.md#ref-obsrv_dyndshtemp) - [从手工搭建到开箱即用的仪表盘](09-observability-and-monitoring.md#ref-id1658)
  - eBPF，[eBPF 为可观测性带来的机会](09-observability-and-monitoring.md#ref-id1700)
  - 增强，AI 系统安全，[增强 AI 安全的可观测性](20-how-sre-supports-ai.md#ref-id2837)
  - 高基数数据，[重质不重量](03-trends-in-production.md#ref-id1150)
  - 与生产健康相关的重大事项，[态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-id1038)
  - 基础设施的改进，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1056)
  - 智能 告警，[从静态阈值到智能告警](09-observability-and-monitoring.md#ref-obsrv_intalrt) - [从静态阈值到智能告警](09-observability-and-monitoring.md#ref-id1661) （中文（简体） ）。
  - 管理数据

    - 数据分类，[数据分类](09-observability-and-monitoring.md#ref-obs_mandat_cat) - [数据分类](09-observability-and-monitoring.md#ref-id1751)
    - 遵守规章，[可观测性数据涉及的隐私、合规与安全问题](09-observability-and-monitoring.md#ref-id1749)，[在设计中落实合规要求](09-observability-and-monitoring.md#ref-obs_mandat_regcomp)-[加密数据](09-observability-and-monitoring.md#ref-id1756)
  - 现代方法，[从监控到可观测性：现代方法](09-observability-and-monitoring.md#ref-id1656)
  - OpenTelemeter ，[OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-id1687) （中文（简体） ）。

    - 福利，[OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-obsrv_otel_ben) - [OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-id1691)
    - 组件，[OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-obsrv_otel_comp) - [OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-id1689)
  - 平台选择考虑因素，[当前挑战与未来方向](09-observability-and-monitoring.md#ref-id1697)
  - 隐私和安全考虑，E2E，[端到端可观测性的隐私与安全考虑](09-observability-and-monitoring.md#ref-observ_secpriv_ete) - [端到端可观测性的隐私与安全考虑](09-observability-and-monitoring.md#ref-id1758)
  - 解决案例研究，[案例研究：Waze 遥测的演进](09-observability-and-monitoring.md#ref-id1694)
  - （a） 系统健康，[重质不重量](03-trends-in-production.md#ref-id1146)
  - 将标准化考虑纳入工具，[是否应该标准化](09-observability-and-monitoring.md#ref-obsrv_tolstndcons)-[是否应该标准化](09-observability-and-monitoring.md#ref-id1685)
  - 开放方法的值 [让更多人能够访问数据](03-trends-in-production.md#ref-id1152)
- 可观测性 分析，[高可用性遥测与分析型遥测](09-observability-and-monitoring.md#ref-id1668)
- 值班 学习核对表，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1359)
- 值班 要求，[值班注意事项](06-organizational-structures-for-sre.md#ref-id1412)，[贯穿服务生命周期的协作](07-sre-engagement-models.md#ref-id1540)

  - AI 角色，[值班交接](10-incident-management-and-on-call.md#ref-id1860)
  - 职业管理考虑，[人员流失与留任](05-sre-hiring-training-and-career-management.md#ref-id1382)
  - 事件响应

    - 脱除，[协作与沟通](10-incident-management-and-on-call.md#ref-id1827)
    - IRM 平台，[示例：事件管理](13-automation-and-tooling.md#ref-id2033)
  - 责任，[值班基础](10-incident-management-and-on-call.md#ref-id1783)
  - 分级接触模式，[分层协作模式](07-sre-engagement-models.md#ref-id1510)
- 轮值，[值班 SRE 的传统职责](22-sre-in-diverse-environments.md#ref-id2938)

  - 升级旋转，[升级响应轮值](10-incident-management-and-on-call.md#ref-id1795)
  - 执行方面的考虑

    - 客户要求，[客户要求](10-incident-management-and-on-call.md#ref-id1793)
    - 管理变量，[实施时的其他考虑](10-incident-management-and-on-call.md#ref-id1794)
  - 呼气负载，[合理的呼叫负荷](10-incident-management-and-on-call.md#ref-id1786)
  - 反应时间要求，[通知响应时间](10-incident-management-and-on-call.md#ref-oncll_restmreq) - [通知响应时间](10-incident-management-and-on-call.md#ref-id1790)

    - 系统属性的影响，[系统特性](10-incident-management-and-on-call.md#ref-id1792)
  - 责任，[值班基础](10-incident-management-and-on-call.md#ref-id1784)
  - 附表，[值班覆盖时段](10-incident-management-and-on-call.md#ref-id1788)
- 上岗（见聘用）
- 在线 机器学习，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2738)

  - 数据质量 SLO，[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-oml_dqslo) - [AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2768)
- OODA 型号，事件响应，[OODA 循环](10-incident-management-and-on-call.md#ref-id1820)
- 开放数据标准，[单一监控界面的迷思](03-trends-in-production.md#ref-id1142)
- 开放标准，[托管服务与开放标准](03-trends-in-production.md#ref-opstnds) - [托管服务与开放标准](03-trends-in-production.md#ref-id1115)

  - 可观测性 解决方案，[OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-opstnd_obsrvsol) - [案例研究：Waze 遥测的演进](09-observability-and-monitoring.md#ref-id1696)
- OpenTelemeter ，[OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-id1688) （中文（简体） ）。

  - 福利，[OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-otel_ben) - [OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-id1692)
  - 组件，[OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-otel_comp) - [OpenTelemetry 的出现](09-observability-and-monitoring.md#ref-id1690)
- 业务支出（OpEx），[容量管理 2.0](03-trends-in-production.md#ref-id1108)
- 业务边界，重要性，[组织、流程与访问权限限制](22-sre-in-diverse-environments.md#ref-id2920)
- 作业超载，[态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-id1041)
- （b） 行动准备状态，建立，[从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1297)
- 业务

  - [操作速度](13-automation-and-tooling.md#ref-id2091) 自动化考虑的速度
  - SRE 办法，[用软件工程方法解决运维问题](01-introduction-modeling-what-we-do-and-why.md#ref-ops_sreappch) - [用软件工程方法解决运维问题](01-introduction-modeling-what-we-do-and-why.md#ref-id1006)
- 业务支出（业务支出），[容量管理 2.0](03-trends-in-production.md#ref-id1109)
- （a） 机会成本，不可靠的系统，[机会成本](02-the-value-of-reliability.md#ref-id1086)
- 行动组，与 SRE，[SRE 的价值](02-the-value-of-reliability.md#ref-id1074)相对。
- 甲骨文测试中的问题，[用于测试的形式化方法](14-testing.md#ref-id2218)
- 有机能力需求，[需求预测](15-capacity-planning.md#ref-id2250)
- 组织文化，[社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1030)，[重视可靠性的文化有哪些关键要素](04-the-cultural-context-of-sre.md#ref-id1217)

  - （另见文化）
  - 通过信心评估制定基准，[通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-orgcltr_bnchmconf) - [通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-id1280)
  - [实证研究揭示文化与绩效的关系](04-the-cultural-context-of-sre.md#ref-orgcult) - [SRE 实践、可靠性与从业者福祉](04-the-cultural-context-of-sre.md#ref-id1259)
  - 责无旁贷，[不追责及对责备行为的认识](04-the-cultural-context-of-sre.md#ref-id1235)
  - [协作与共同责任](04-the-cultural-context-of-sre.md#ref-orgcult-relfoc_colab) - [SRE 组织以外](04-the-cultural-context-of-sre.md#ref-id1231)
  - 数据驱动的心态，[数据驱动的思维方式](04-the-cultural-context-of-sre.md#ref-orgcult-relfoc_ddmndst) - [数据驱动的思维方式](04-the-cultural-context-of-sre.md#ref-id1222)
  - DORA, [DORA 关于文化与绩效的研究成果](04-the-cultural-context-of-sre.md#ref-orgcltr_dora)-[DORA 关于文化与绩效的研究成果](04-the-cultural-context-of-sre.md#ref-id1249)

    - 文化和表演，[实证研究揭示文化与绩效的关系](04-the-cultural-context-of-sre.md#ref-id1251)
  - 培训的效果，[为不同受众定制培训](04-the-cultural-context-of-sre.md#ref-orgclt_efttrn)-[为不同受众定制培训](04-the-cultural-context-of-sre.md#ref-id1283)
  - 增强权能，[授权](04-the-cultural-context-of-sre.md#ref-orgclt_relfoc_empwr)-[授权](04-the-cultural-context-of-sre.md#ref-id1247)
  - 寄养，[培养重视可靠性的文化](04-the-cultural-context-of-sre.md#ref-id1219)
  - 基因，特性，[创生型文化的特点](04-the-cultural-context-of-sre.md#ref-orgcult_gen_chrst) - [创生型文化的特点](04-the-cultural-context-of-sre.md#ref-id1269)
  - 关键要素，[重视可靠性的文化有哪些关键要素](04-the-cultural-context-of-sre.md#ref-id1218)
  - 恶意行为，[不追责及对责备行为的认识](04-the-cultural-context-of-sre.md#ref-id1240)
  - 事后复盘, [学习与持续改进](04-the-cultural-context-of-sre.md#ref-id1233)
  - 心理安全感，[心理安全感](04-the-cultural-context-of-sre.md#ref-id1241)
  - 与学习的关系，[学习如何推动文化发展](04-the-cultural-context-of-sre.md#ref-orgcltr_rellrn) - [学习如何推动文化发展](04-the-cultural-context-of-sre.md#ref-id1273)
  - （a）转移重点和努力，[调整团队的关注重点和投入](04-the-cultural-context-of-sre.md#ref-id1315)
  - SRE, [对组织文化的价值](02-the-value-of-reliability.md#ref-orgcultr_sre_valto)-[对组织文化的价值](02-the-value-of-reliability.md#ref-id1080)
  - 信托，[信任](04-the-cultural-context-of-sre.md#ref-orgclt_relfoc_trst) - [信任](04-the-cultural-context-of-sre.md#ref-id1244)
  - 类型，[Westrum 的组织文化分类](04-the-cultural-context-of-sre.md#ref-id1264)
- 组织学习，分层事后复盘审查，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1884)
- 组织可靠性，阶段，[成熟度矩阵](06-organizational-structures-for-sre.md#ref-orgrel_phss) - [前瞻阶段](06-organizational-structures-for-sre.md#ref-id1431)
- 组织结构，重点，[界定 SRE 的协作范围](07-sre-engagement-models.md#ref-id1467)
- 组织

  - 集中化与分散化 SRE 执行，[集中式与分散式组织](06-organizational-structures-for-sre.md#ref-orgs_cendecen)-[集中式与分散式组织](06-organizational-structures-for-sre.md#ref-id1388)

    - 职业道路考虑，[职业发展路径](06-organizational-structures-for-sre.md#ref-id1393)
    - 与所支持的服务合用同一地点，[背景知识与专业能力](06-organizational-structures-for-sre.md#ref-id1391)
    - 成本效益，[规模经济](06-organizational-structures-for-sre.md#ref-id1395)
    - 混合方法，[混合模式](06-organizational-structures-for-sre.md#ref-orgs_cendecen_hybrid) - [混合模式](06-organizational-structures-for-sre.md#ref-id1399)
    - 所有权感，[责任归属](06-organizational-structures-for-sre.md#ref-orgs_cendecen_ownrshp) - [责任归属](06-organizational-structures-for-sre.md#ref-id1392)
  - 成熟水平和 SRE 做法，[初创组织与小型组织](02-the-value-of-reliability.md#ref-orgs_matorg_sreprct) - [集中维护的工具](02-the-value-of-reliability.md#ref-id1101)
  - 成熟矩阵，[成熟度矩阵](06-organizational-structures-for-sre.md#ref-org_matmat) - [前瞻阶段](06-organizational-structures-for-sre.md#ref-id1430)
- 服务中断, [事件、服务中断与软件缺陷](10-incident-management-and-on-call.md#ref-id1780)

  - AI 角色在 事件响应，[服务中断期间的沟通](10-incident-management-and-on-call.md#ref-id1853)
  - 巴黎数据中心案例研究，[案例研究：巴黎数据中心服务中断](11-learning-from-incidents.md#ref-out_pdco) - [结果](11-learning-from-incidents.md#ref-id1938)
  - 规划，[为服务中断和事件做好规划](15-capacity-planning.md#ref-out_plnng) - [为服务中断和事件做好规划](15-capacity-planning.md#ref-id2284)
  - 团队的责任，[团队的作用](17-designing-for-resilience.md#ref-id2447)
  - 分解，[初步分诊](10-incident-management-and-on-call.md#ref-id1814)
- 注重结果 SRE 协作模式，[以结果为导向的方法](07-sre-engagement-models.md#ref-outfoc) - [以结果为导向的方法](07-sre-engagement-models.md#ref-id1517)

  - 微软 Azure，[案例研究：Microsoft Azure 模式](07-sre-engagement-models.md#ref-outfoc_msaz) - [要点](07-sre-engagement-models.md#ref-id1525)
  - Persistent Disk SRE 团队实例，[案例研究：Persistent Disk 以结果为导向的协作](07-sre-engagement-models.md#ref-outfoc_pdsreex) - [成果](07-sre-engagement-models.md#ref-id1522)
  - 华特迪士尼公司，[迪士尼全球 SRE：让可靠性融入每一处体验](07-sre-engagement-models.md#ref-outfoc_wdc) - [取得的成果](07-sre-engagement-models.md#ref-id1532)
- 超载管理，[过载管理](17-designing-for-resilience.md#ref-ovrldman) - [过载管理](17-designing-for-resilience.md#ref-id2524)

  - 适应性节流，[客户端控制措施](17-designing-for-resilience.md#ref-olod_adthr) - [客户端控制措施](17-designing-for-resilience.md#ref-id2541)
  - 连锁失败，[避免级联故障](17-designing-for-resilience.md#ref-id2528)
  - 孤立失败，[隔离过载](17-designing-for-resilience.md#ref-olod_isoflrs) - [隔离过载](17-designing-for-resilience.md#ref-id2545)
  - 负荷搁浅和优雅降级，[服务端控制措施](17-designing-for-resilience.md#ref-id2532)
  - 缓解，[可执行的缓解措施](17-designing-for-resilience.md#ref-id2548)
  - 请求重试逻辑，[客户端控制措施](17-designing-for-resilience.md#ref-id2537)
- 过度供给，[容量效率](15-capacity-planning.md#ref-id2289)

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
## P

- P2020 Google platform program, [Platformization](03-Trends-in-Production.md#ref-id1192)
- P4-BAR (P4-Based Automated Reasoning), verifying network switches, [Verifying behavior of network switches using P4-BAR](14-Testing.md#ref-id2224)
- paging load, on-call rotation, [Optimal Paging Load](10-Incident-Management-and-On-Call.md#ref-id1787)
- Paris Data Center outage case study, [Case Study: Paris Data Center Outage](11-Learning-from-Incidents.md#ref-pdco)-[Outcome](11-Learning-from-Incidents.md#ref-id1937)
- partnerships, SRE engagement, [An Outcome-Focused Approach](07-SRE-Engagement-Models.md#ref-id1513)
- peak of sums (resource pooling), [The theory: Sum of peaks versus peak of sums](15-Capacity-Planning.md#ref-id2294)
- per-customer SLOs, [Per-Customer SLOs](08-Service-Level-Objectives.md#ref-percustslo)-[Per-Customer SLOs](08-Service-Level-Objectives.md#ref-id1578)

  - benefits, [The Motivation for Per-Customer Reliability](08-Service-Level-Objectives.md#ref-percustsloben)
  - implementing, [How to Implement Per-Customer SLOs](08-Service-Level-Objectives.md#ref-percustsloimp)-[SLO thresholds and burn rate](08-Service-Level-Objectives.md#ref-id1584)
  - operationalizing, [Operationalizing Per-Customer SLOs](08-Service-Level-Objectives.md#ref-id1586)
- performance tests, [Performance tests](14-Testing.md#ref-id2108)
- performance, link with culture, [The Empirical Link: Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-id1253)
- performance-oriented culture, [Westrum’s Typology of Organizational Culture](04-The-Cultural-Context-of-SRE.md#ref-id1267)
- Persistent Disk SRE team, outcome-focused engagement model example, [Case Study: Outcomes-Focused Engagements in Persistent Disk](07-SRE-Engagement-Models.md#ref-pdsre_outfocex)-[Results](07-SRE-Engagement-Models.md#ref-id1520)
- Piper, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1182)
- PITR (point-in-time-recovery), [Point-in-Time Recovery](16-Data-Management.md#ref-id2393)
- plan of record (PoR), formulating, [Supply Planning](15-Capacity-Planning.md#ref-plnrec_form)-[Supply Planning](15-Capacity-Planning.md#ref-id2260)
- planned inorganic capacity demand, [Demand Forecasting](15-Capacity-Planning.md#ref-id2252)
- platform automation, [Levels of Automation](13-Automation-and-Tooling.md#ref-id2021)
- platform engineering, [Platform Engineering](18-Platform-Engineering-in-SRE.md#ref-id2600)
- platformization, [Platformization](03-Trends-in-Production.md#ref-id1191)
- platforms, [The Evolution of Production Platforms](03-Trends-in-Production.md#ref-id1131), [What Is a Platform?](18-Platform-Engineering-in-SRE.md#ref-id2607)

  - (see also production platforms)
  - building tools, [Abstractions and Coupling](18-Platform-Engineering-in-SRE.md#ref-id2630)
  - policies, [Platform Policies](18-Platform-Engineering-in-SRE.md#ref-plat_pol)-[Platform Policies](18-Platform-Engineering-in-SRE.md#ref-id2613)
- playbooks, [Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1302), [Playbooks](22-SRE-in-Diverse-Environments.md#ref-plyboks)-[Playbooks](22-SRE-in-Diverse-Environments.md#ref-id2912)
- PoD (Production on Demand), [Automated regional rollout system](13-Automation-and-Tooling.md#ref-id2050)

  - Traffic Director, [Coevolution of Distributed Systems and Automation at Scale](13-Automation-and-Tooling.md#ref-pod_trafdir)-[Coevolution of Distributed Systems and Automation at Scale](13-Automation-and-Tooling.md#ref-id2064)
- point-in-time-recovery (PITR), [Point-in-Time Recovery](16-Data-Management.md#ref-id2394)
- PoLA (principle of least access), [Data access](16-Data-Management.md#ref-id2351)
- policies

  - compliance checkers, [Platform Policies](18-Platform-Engineering-in-SRE.md#ref-id2611)
  - platforms, [Platform Policies](18-Platform-Engineering-in-SRE.md#ref-pol_plat)-[Platform Policies](18-Platform-Engineering-in-SRE.md#ref-id2614)
  - production platforms, [Platform Engineering](18-Platform-Engineering-in-SRE.md#ref-id2605)
- PoR (plan of record), formulating, [Supply Planning](15-Capacity-Planning.md#ref-por_frmlt)-[Supply Planning](15-Capacity-Planning.md#ref-id2261)
- postmortems, [Learning and continuous improvement](04-The-Cultural-Context-of-SRE.md#ref-id1234), [CAST: A New Method for Postmortems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1982)

  - (see also CAST (Causal Analysis based on Systems Theory))
  - blameless, [Introduce blameless postmortems](04-The-Cultural-Context-of-SRE.md#ref-id1290)
  - Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1011)
  - importance, [Data-driven mindset](04-The-Cultural-Context-of-SRE.md#ref-id1220)
  - incidents

    - operationalizing the principles, [Operationalizing the Principles](11-Learning-from-Incidents.md#ref-id1874)
    - principles, [Foundations](11-Learning-from-Incidents.md#ref-id1871)
    - sociotechnical system applied to learning, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-pstmrt_inc_sts)-[Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1887)
  - remediation plans, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1882)
  - reviewing as training, [Informal learning methods](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1356)
  - shortcomings, [Safety Engineering for SRE with STPA and CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-pstmrt-shrtc)-[Safety Engineering for SRE with STPA and CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1939)
- power-oriented culture, [Westrum’s Typology of Organizational Culture](04-The-Cultural-Context-of-SRE.md#ref-id1265)
- principle of least access (PoLA), [Data access](16-Data-Management.md#ref-id2350)
- privacy

  - client telemetry, [Privacy and security in client telemetry collection](09-Observability-and-Monitoring.md#ref-id1713)
  - E2E observability, [E2E Observability Privacy and Security Considerations](09-Observability-and-Monitoring.md#ref-priv_obsrv_ete)-[E2E Observability Privacy and Security Considerations](09-Observability-and-Monitoring.md#ref-id1760)
- proactive monitoring, AI considerations, [Observability and AI](09-Observability-and-Monitoring.md#ref-promon_aicons)-[AI Approaches to Proactive Monitoring](09-Observability-and-Monitoring.md#ref-id1774)
- proactive phase, organizational reliability, [Proactive](06-Organizational-Structures-for-SRE.md#ref-id1427)
- probabilistic forecasting, [Quantify Uncertainty](15-Capacity-Planning.md#ref-id2257)
- ProdEx program, [Case Study: ProdEx—Google’s Production Excellence Program](06-Organizational-Structures-for-SRE.md#ref-id1439)
- product area (PA) response teams, [Large organizations: Federating incident response](10-Incident-Management-and-On-Call.md#ref-id1804)
- product development, collaboration, [Product Development](06-Organizational-Structures-for-SRE.md#ref-proddev_colab)-[Product Development](06-Organizational-Structures-for-SRE.md#ref-id1416)
- product features, role of SLOs, [Feature promises versus reliability guarantees](04-The-Cultural-Context-of-SRE.md#ref-id1314)
- product management, SRE engagement, [SRE and Product Management](07-SRE-Engagement-Models.md#ref-id1536)
- product SRE teams, engagement scope, [Product/Application](07-SRE-Engagement-Models.md#ref-id1472)
- production

  - cognitive load, reducing, [Choices and Cognitive Load](18-Platform-Engineering-in-SRE.md#ref-id2636)
  - future role of SRE, [Leadership and the Interpretation of Value](19-SRE-at-the-Tipping-Point.md#ref-id2722)
- production debugging, production scaling issues, [Production Debugging](19-SRE-at-the-Tipping-Point.md#ref-id2714)
- production health, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1027)

  - (see also hierarchy of production health)
  - AI considerations, [AI and SRE](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1066)
  - continuous preparedness, [Continuous Preparedness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-prodhlth_conprep)-[Continuous Preparedness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1047)
  - infrastructure design, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-prodhlth_infrdsgn)-[Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1060)
  - resilient products, [Resilient Products](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1062)
  - situational awareness, [Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-prodhlth_sitawr)-[Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1043)
  - sociotechnical foundations, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-prodhlth_soctecfnd)-[Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1036)
- production infrastructure

  - AI integration, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-prodinf_aiintgrt)-[The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1213)
  - emergent reliability, [Emergent Reliability](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1065)
- production meetings, [Within a team](04-The-Cultural-Context-of-SRE.md#ref-id1224), [Within the broader SRE organization](04-The-Cultural-Context-of-SRE.md#ref-id1228)

  - meeting minutes example, [Example Production Meeting Minutes](Appendix-D-Example-Production-Meeting-Minutes.md#ref-prodmtg_mins)-[Example Production Meeting Minutes](Appendix-D-Example-Production-Meeting-Minutes.md#ref-id2965)
- production pipeline, AI, [The AI Infrastructure Explosion](03-Trends-in-Production.md#ref-id1203)
- production platforms, [What Is a Platform?](18-Platform-Engineering-in-SRE.md#ref-id2608)

  - (see also platforms)
  - application frameworks, [Frameworks](18-Platform-Engineering-in-SRE.md#ref-prodplat_appfrmwrks)-[Frameworks](18-Platform-Engineering-in-SRE.md#ref-id2684)
  - applying best practices, differences between greenfield and brownfield systems, [Green Fields and Brown Fields](18-Platform-Engineering-in-SRE.md#ref-prodplat_appbstprct_grnbrn)-[Green Fields and Brown Fields](18-Platform-Engineering-in-SRE.md#ref-id2686)
  - characteristics, direct control compared to indirect control, [Control: Direct and Indirect](18-Platform-Engineering-in-SRE.md#ref-id2635)
  - evolution, [The Evolution of Production Platforms](03-Trends-in-Production.md#ref-id1130)

    - golden path, [The Rise of the Self-Service Ecosystem (2016–2026)](03-Trends-in-Production.md#ref-id1132)
    - intent-based coordination, [The Trend Toward Intent-Based Coordination Systems](03-Trends-in-Production.md#ref-prodplat_evolv_inbsd)-[The Trend Toward Intent-Based Coordination Systems](03-Trends-in-Production.md#ref-id1139)
  - importance, [Platform Engineering in SRE](18-Platform-Engineering-in-SRE.md#ref-prodplat_imp)-[Platform Engineering in SRE](18-Platform-Engineering-in-SRE.md#ref-id2599)
  - incentivizing good production practices, [Incentives Rule Everything Around Us](18-Platform-Engineering-in-SRE.md#ref-id2637)
  - managing exceptions, [Exceptions](18-Platform-Engineering-in-SRE.md#ref-prodplat_manexcpts)-[Exceptions](18-Platform-Engineering-in-SRE.md#ref-id2642)
  - monitoring system state, [Seeing Like a State Machine](18-Platform-Engineering-in-SRE.md#ref-id2671)

    - making risk legible, [Legibility and Introspection](18-Platform-Engineering-in-SRE.md#ref-id2674)
    - system health, [Legibility and Introspection](18-Platform-Engineering-in-SRE.md#ref-id2678)
  - policies, [Platform Engineering](18-Platform-Engineering-in-SRE.md#ref-id2604)
  - reducing complexity, [Complexity](18-Platform-Engineering-in-SRE.md#ref-id2616)
  - reliability considerations, [Effectiveness](18-Platform-Engineering-in-SRE.md#ref-prodplat_relcons)-[Effectiveness](18-Platform-Engineering-in-SRE.md#ref-id2665)
  - remediating risk, [Remediation](18-Platform-Engineering-in-SRE.md#ref-id2680)
  - user personas, managing feedback from, [Feedback](18-Platform-Engineering-in-SRE.md#ref-prodplat_usrpers_manfedbk)-[Feedback](18-Platform-Engineering-in-SRE.md#ref-id2645)
  - user satisfaction, value of measuring, [From Gardens to Ecosystems](18-Platform-Engineering-in-SRE.md#ref-id2649)
- production readiness reviews (PRRs), [The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-prodrevws)-[The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-id1506)

  - limitations and alternatives, [Beyond Production Readiness Reviews](07-SRE-Engagement-Models.md#ref-prodrevws_limalt)-[Beyond Production Readiness Reviews](07-SRE-Engagement-Models.md#ref-id1545)
- production reviews, incident response training, [Training and Development](10-Incident-Management-and-On-Call.md#ref-id1837)
- production testing, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1054)

  - canary tests, [Where canaries are particularly valuable](14-Testing.md#ref-prodtst_canrtst)-[Where canaries are particularly valuable](14-Testing.md#ref-id2146)
  - infrastructure improvements, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1053)
- production tests, [Production tests](14-Testing.md#ref-prodtst)-[Production tests](14-Testing.md#ref-id2113)
- products, Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1017)
- profiling, observability, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1641)
- project-based learning initiatives, [Project-based learning initiatives](05-SRE-Hiring-Training-and-Career-Management.md#ref-prjtbsd)-[Project-based learning initiatives](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1367)
- property testing, [Other kinds of tests](14-Testing.md#ref-id2115)
- Protocol Buffers, language-agnostic data exchange, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1178)
- PRRs (production readiness reviews), [The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-prrs)-[The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-id1505)

  - limitations and alternatives, [Beyond Production Readiness Reviews](07-SRE-Engagement-Models.md#ref-prrs_limalt)-[Beyond Production Readiness Reviews](07-SRE-Engagement-Models.md#ref-id1544)
- psychological safety, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1032), [Psychological safety](04-The-Cultural-Context-of-SRE.md#ref-id1242)

  - cultivating, [Sociotechnical Foundations](21-How-AI-Supports-SRE.md#ref-psysaf_cult)
-->

## P

- P2020 Google 平台程序，[平台化](03-trends-in-production.md#ref-id1192)
- P4-BAR （P4- 基于自动化理由），核查网络交换机，[使用 P4-BAR 验证网络交换机行为](14-testing.md#ref-id2224)
- 呼气负载，轮值，[合理的呼叫负荷](10-incident-management-and-on-call.md#ref-id1787)
- 巴黎数据中心 服务中断 案例研究，[案例研究：巴黎数据中心服务中断](11-learning-from-incidents.md#ref-pdco) - [结果](11-learning-from-incidents.md#ref-id1937)
- 伙伴关系，SRE 参与，[以结果为导向的方法](07-sre-engagement-models.md#ref-id1513)
- （资源集中），[理论：峰值之和与总和的峰值](15-capacity-planning.md#ref-id2294)
- 用户 SLO，[每个客户的 SLO](08-service-level-objectives.md#ref-percustslo) - [每个客户的 SLO](08-service-level-objectives.md#ref-id1578)

  - 福利，[为什么要衡量单个客户体验到的可靠性](08-service-level-objectives.md#ref-percustsloben)
  - 实施，[如何为单个客户实施 SLO](08-service-level-objectives.md#ref-percustsloimp) - [SLO 阈值与错误预算消耗速率](08-service-level-objectives.md#ref-id1584)
  - 运行，[将单个客户的 SLO 用于日常运维](08-service-level-objectives.md#ref-id1586)
- 性能测试，[性能测试](14-testing.md#ref-id2108)
- 表演，与文化的联系，[实证研究揭示文化与绩效的关系](04-the-cultural-context-of-sre.md#ref-id1253)
- 注重表演的文化，[Westrum 的组织文化分类](04-the-cultural-context-of-sre.md#ref-id1267)
- Persistent Disk SRE 团队，注重结果的接触模式实例，[案例研究：Persistent Disk 以结果为导向的协作](07-sre-engagement-models.md#ref-pdsre_outfocex) - [成果](07-sre-engagement-models.md#ref-id1520)
- 笛手，[Google 的生产环境](03-trends-in-production.md#ref-id1182)
- PITR （点-时-时回收），[按时间点恢复](16-data-management.md#ref-id2393)
- 记录计划（PR），拟订，[供给规划](15-capacity-planning.md#ref-plnrec_form) - [供给规划](15-capacity-planning.md#ref-id2260)
- 计划中的无机能力需求，[需求预测](15-capacity-planning.md#ref-id2252)
- 平台自动化，[自动化的层次](13-automation-and-tooling.md#ref-id2021)
- 平台工程, [平台工程](18-platform-engineering-in-sre.md#ref-id2600)
- 平台化，[平台化](03-trends-in-production.md#ref-id1191)
- 平台，[生产平台的演变](03-trends-in-production.md#ref-id1131)，[什么是平台？](18-platform-engineering-in-sre.md#ref-id2607)

  - （另见生产平台）
  - 建筑工具，[抽象与耦合](18-platform-engineering-in-sre.md#ref-id2630)
  - 政策，[平台策略](18-platform-engineering-in-sre.md#ref-plat_pol) - [平台策略](18-platform-engineering-in-sre.md#ref-id2613)
- 游戏本，[从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1302)，[操作手册](22-sre-in-diverse-environments.md#ref-plyboks) - [操作手册](22-sre-in-diverse-environments.md#ref-id2912)
- （按需求生产），[自动化区域发布系统](13-automation-and-tooling.md#ref-id2050)

  - 交通总监，[大规模分布式系统与自动化的协同演进](13-automation-and-tooling.md#ref-pod_trafdir) - [大规模分布式系统与自动化的协同演进](13-automation-and-tooling.md#ref-id2064)
- 点入时恢复 （PITR），[按时间点恢复](16-data-management.md#ref-id2394)
- PoLA（最少准入原则），[数据访问](16-data-management.md#ref-id2351)
- 政策

  - 合规检查器，[平台策略](18-platform-engineering-in-sre.md#ref-id2611)
  - 平台，[平台策略](18-platform-engineering-in-sre.md#ref-pol_plat) - [平台策略](18-platform-engineering-in-sre.md#ref-id2614)
  - 生产平台，[平台工程](18-platform-engineering-in-sre.md#ref-id2605)
- 记录计划（记录计划），拟订，[供给规划](15-capacity-planning.md#ref-por_frmlt) - [供给规划](15-capacity-planning.md#ref-id2261)
- 事后复盘, [学习与持续改进](04-the-cultural-context-of-sre.md#ref-id1234), [CAST：一种新的复盘方法](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1982)

  - （另见 CAST（基于系统理论的剖面分析））
  - 无可指责，[引入无责复盘](04-the-cultural-context-of-sre.md#ref-id1290)
  - 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1011)
  - 重要性，[数据驱动的思维方式](04-the-cultural-context-of-sre.md#ref-id1220)
  - 事件

    - 将原则付诸实施，[将原则付诸实践](11-learning-from-incidents.md#ref-id1874)
    - 原则，[基础原则](11-learning-from-incidents.md#ref-id1871)
    - 社会技术 适用于学习的系统，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-pstmrt_inc_sts) - [改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1887)
  - 补救计划，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1882)
  - （b） 将审查视为培训，[非正式学习方法](05-sre-hiring-training-and-career-management.md#ref-id1356)
  - 缺点，[运用 STPA 和 CAST 开展 SRE 安全工程](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-pstmrt-shrtc) - [运用 STPA 和 CAST 开展 SRE 安全工程](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1939)
- 以权力为导向的文化，[Westrum 的组织文化分类](04-the-cultural-context-of-sre.md#ref-id1265)
- 最少准入原则（《司法协助法》），[数据访问](16-data-management.md#ref-id2350)
- 隐私

  - 客户端遥测，[客户端遥测数据采集中的隐私与安全](09-observability-and-monitoring.md#ref-id1713)
  - E2E 可观测性, [端到端可观测性的隐私与安全考虑](09-observability-and-monitoring.md#ref-priv_obsrv_ete)-[端到端可观测性的隐私与安全考虑](09-observability-and-monitoring.md#ref-id1760)
- 主动监控，AI 考虑，[可观测性与 AI](09-observability-and-monitoring.md#ref-promon_aicons)-[运用 AI 进行主动监控](09-observability-and-monitoring.md#ref-id1774)
- 行动阶段、组织可靠性、[主动预防阶段](06-organizational-structures-for-sre.md#ref-id1427)
- 概率预测，[量化不确定性](15-capacity-planning.md#ref-id2257)
- ProdEx 程序，[案例研究：Google 卓越生产计划 ProdEx](06-organizational-structures-for-sre.md#ref-id1439)
- 产品区 （PA） 反应团队，[大型组织：联合开展事件响应](10-incident-management-and-on-call.md#ref-id1804)
- 产品开发、合作，[产品开发](06-organizational-structures-for-sre.md#ref-proddev_colab) - [产品开发](06-organizational-structures-for-sre.md#ref-id1416)
- 产品特性，角色 SLO，[功能承诺与可靠性保证](04-the-cultural-context-of-sre.md#ref-id1314)
- 产品管理，SRE 参与，[SRE 与产品管理](07-sre-engagement-models.md#ref-id1536)
- 产品 SRE 团队，业务范围，[产品或应用型](07-sre-engagement-models.md#ref-id1472)
- 生产

  - 认知负荷，减少，[选择与认知负荷](18-platform-engineering-in-sre.md#ref-id2636)
  - SRE，[领导力与价值解读](19-sre-at-the-tipping-point.md#ref-id2722)的未来角色。
- 生产调试，生产规模问题，[生产环境调试](19-sre-at-the-tipping-point.md#ref-id2714)
- [社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1027)

  - （另见生产卫生等级）
  - AI 考虑，[AI 与 SRE](01-introduction-modeling-what-we-do-and-why.md#ref-id1066)
  - 持续准备，[持续准备](01-introduction-modeling-what-we-do-and-why.md#ref-prodhlth_conprep) - [持续准备](01-introduction-modeling-what-we-do-and-why.md#ref-id1047)
  - 基础设施设计，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-prodhlth_infrdsgn) - [基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1060)
  - 具有弹性的产品，[有韧性的产品](01-introduction-modeling-what-we-do-and-why.md#ref-id1062)
  - 了解情况，[态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-prodhlth_sitawr) - [态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-id1043)
  - 社会技术 基金会，[社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-prodhlth_soctecfnd) - [社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1036)
- 生产基础设施

  - AI 整合，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-prodinf_aiintgrt) - [AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1213)
  - [涌现的可靠性](01-introduction-modeling-what-we-do-and-why.md#ref-id1065)
- 生产会议，[团队内部](04-the-cultural-context-of-sre.md#ref-id1224)，[整个 SRE 组织内部](04-the-cultural-context-of-sre.md#ref-id1228)

  - 会议分钟实例，[生产例会纪要示例](appendix-d-example-production-meeting-minutes.md#ref-prodmtg_mins) - [生产例会纪要示例](appendix-d-example-production-meeting-minutes.md#ref-id2965)
- 生产管道，AI，[AI 基础设施的爆发式增长](03-trends-in-production.md#ref-id1203)
- 生产平台，[什么是平台？](18-platform-engineering-in-sre.md#ref-id2608)

  - （另见平台）
  - 应用框架，[框架](18-platform-engineering-in-sre.md#ref-prodplat_appfrmwrks) - [框架](18-platform-engineering-in-sre.md#ref-id2684)
  - 应用最佳做法，绿地和棕地系统之间的差异，[新建项目与存量项目](18-platform-engineering-in-sre.md#ref-prodplat_appbstprct_grnbrn)-[新建项目与存量项目](18-platform-engineering-in-sre.md#ref-id2686)
  - 特性，直接控制与间接控制相比，[直接控制与间接控制](18-platform-engineering-in-sre.md#ref-id2635)
  - 进化，[生产平台的演变](03-trends-in-production.md#ref-id1130)

    - 黄金之路，[自助服务生态系统的兴起（2016—2026 年）](03-trends-in-production.md#ref-id1132)
    - 以意图为基础的协调，[向基于意图的协调系统演进](03-trends-in-production.md#ref-prodplat_evolv_inbsd) - [向基于意图的协调系统演进](03-trends-in-production.md#ref-id1139)
  - 重要性，[SRE 中的平台工程](18-platform-engineering-in-sre.md#ref-prodplat_imp) - [SRE 中的平台工程](18-platform-engineering-in-sre.md#ref-id2599)
  - 鼓励良好生产做法，[激励机制如何影响一切](18-platform-engineering-in-sre.md#ref-id2637)
  - 管理例外，[例外情况](18-platform-engineering-in-sre.md#ref-prodplat_manexcpts) - [例外情况](18-platform-engineering-in-sre.md#ref-id2642)
  - 监控系统状态，[从状态机的视角看问题](18-platform-engineering-in-sre.md#ref-id2671)

    - 使风险可以辨认，[可理解性与自省能力](18-platform-engineering-in-sre.md#ref-id2674)
    - （a） 系统健康，[可理解性与自省能力](18-platform-engineering-in-sre.md#ref-id2678)
  - [平台工程](18-platform-engineering-in-sre.md#ref-id2604) 政策
  - 减少复杂性，[复杂性](18-platform-engineering-in-sre.md#ref-id2616)
  - （b） 可靠性考虑，[有效性](18-platform-engineering-in-sre.md#ref-prodplat_relcons) - [有效性](18-platform-engineering-in-sre.md#ref-id2665)
  - 补救风险，[补救措施](18-platform-engineering-in-sre.md#ref-id2680)
  - 用户个人，管理来自，[反馈](18-platform-engineering-in-sre.md#ref-prodplat_usrpers_manfedbk) - [反馈](18-platform-engineering-in-sre.md#ref-id2645)
  - 用户满意度，计量值，[从花园到生态系统](18-platform-engineering-in-sre.md#ref-id2649)
- 生产就绪评审（PRRs），[早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-prodrevws) - [早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-id1506)

  - [超越生产就绪评审](07-sre-engagement-models.md#ref-prodrevws_limalt) - [超越生产就绪评审](07-sre-engagement-models.md#ref-id1545)
- 生产审查，事件响应培训，[培训与发展](10-incident-management-and-on-call.md#ref-id1837)
- 生产测试，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1054)

  - 金丝雀测试，[金丝雀测试尤其有价值的场景](14-testing.md#ref-prodtst_canrtst) - [金丝雀测试尤其有价值的场景](14-testing.md#ref-id2146)
  - 基础设施的改进，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1053)
- 生产试验，[生产环境测试](14-testing.md#ref-prodtst) - [生产环境测试](14-testing.md#ref-id2113)
- 产品，迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1017)
- 分析，可观测性，[可观测性与监控](09-observability-and-monitoring.md#ref-id1641)
- 基于项目的学习举措，[基于项目的学习计划](05-sre-hiring-training-and-career-management.md#ref-prjtbsd) - [基于项目的学习计划](05-sre-hiring-training-and-career-management.md#ref-id1367)
- 属性测试，[其他类型的测试](14-testing.md#ref-id2115)
- 协议缓冲，语言不可知数据交换，[Google 的生产环境](03-trends-in-production.md#ref-id1178)
- PRRs （生产就绪评审），[早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-prrs) - [早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-id1505)

  - [超越生产就绪评审](07-sre-engagement-models.md#ref-prrs_limalt) - [超越生产就绪评审](07-sre-engagement-models.md#ref-id1544)
- 心理安全感，[社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1032)，[心理安全感](04-the-cultural-context-of-sre.md#ref-id1242)

  - 种植，[社会技术基础](21-how-ai-supports-sre.md#ref-psysaf_cult)

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
## Q

- quality regression testing, qualifying candidate models for production, [Performance and quality](20-How-SRE-Supports-AI.md#ref-id2797)
-->

## Q

- 质量回归测试，生产合格候选型号，[性能与质量](20-how-sre-supports-ai.md#ref-id2797)

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
## R

- Rasmussen, Jens, [Risk Management in a Dynamic Society](11-Learning-from-Incidents.md#ref-id1904)
- RCA (root cause analysis), [Limits of Traditional Causality Models](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-rcanasis)-[Limits of Traditional Causality Models](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1945)

  - Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1012)
  - incident response, [Root cause analysis](10-Incident-Management-and-On-Call.md#ref-id1818), [Mitigation Versus Root Cause Analysis](21-How-AI-Supports-SRE.md#ref-id2866)
- reactive phase, organizational reliability, [Reactive](06-Organizational-Structures-for-SRE.md#ref-reactph_orgrel)-[Reactive](06-Organizational-Structures-for-SRE.md#ref-id1426)
- Reason, James T., [The Swiss Cheese Model](11-Learning-from-Incidents.md#ref-id1901)
- Recovery Point Objectives (RPOs), [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1158)

  - data management SLOs, [Recovery Point Objective](16-Data-Management.md#ref-id2372)
- Recovery Time Objectives (RTOs), [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1156)
- regional rollout system, automating, [Automated regional rollout system](13-Automation-and-Tooling.md#ref-id2049)
- regression tests, [Regression tests](14-Testing.md#ref-id2109)
- regulations

  - digital sovereignty, [Digital Sovereignty and Embedded Compliance](03-Trends-in-Production.md#ref-id1196)
  - embedded regulatory logic, [The Trend Toward Intent-Based Coordination Systems](03-Trends-in-Production.md#ref-id1136)
- release management, infrastructure improvements, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1048)
- release procedures, Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1014)
- remediation plans, postmortems, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1883)
- Remote Procedure Calls (see RPCs)
- resilience, [Designing for Resilience](17-Designing-for-Resilience.md#ref-resil)-[The Importance of Resilience](17-Designing-for-Resilience.md#ref-id2427)

  - AI role, [Failures Without People](17-Designing-for-Resilience.md#ref-id2595)
  - change management, [Change Management](17-Designing-for-Resilience.md#ref-res_chngman)-[Change Management](17-Designing-for-Resilience.md#ref-id2458)

    - defense in depth, [Defense in Depth](17-Designing-for-Resilience.md#ref-id2478)
    - multiple changes, [Change Concurrency](17-Designing-for-Resilience.md#ref-id2465)
    - progressive rollouts, [Progressive Rollout](17-Designing-for-Resilience.md#ref-res_chngman_progrol)-[Progressive Rollout](17-Designing-for-Resilience.md#ref-id2462)
    - reverting changes, [Safe Mitigations](17-Designing-for-Resilience.md#ref-res_chngman_rev)-[Safe Mitigations](17-Designing-for-Resilience.md#ref-id2471)
    - risk sensitivity, [Risk Tolerance](17-Designing-for-Resilience.md#ref-id2475)
    - supervision, [Change Supervision](17-Designing-for-Resilience.md#ref-res_chngman_supv)-[Change Supervision](17-Designing-for-Resilience.md#ref-id2468)
  - compared to reliability, [Emerging Reliability](17-Designing-for-Resilience.md#ref-resil_creliab)-[Emerging Reliability](17-Designing-for-Resilience.md#ref-id2428)
  - data loss, [Data Resilience](17-Designing-for-Resilience.md#ref-resil_datres)-[Data Resilience](17-Designing-for-Resilience.md#ref-id2556)

    - critical data fallbacks, [Independent Fallbacks for Critical Data](17-Designing-for-Resilience.md#ref-resil_datres_crtdatflbk)-[Independent Fallbacks for Critical Data](17-Designing-for-Resilience.md#ref-id2562)
    - deglobalization, [Deglobalize Data Loss](17-Designing-for-Resilience.md#ref-resil_datres_deglob)-[Deglobalize Data Loss](17-Designing-for-Resilience.md#ref-id2558)
    - deletion resilience, [Delete and Undelete Data Correctly](17-Designing-for-Resilience.md#ref-resil_datres_delres)-[Delete and Undelete Data Correctly](17-Designing-for-Resilience.md#ref-id2560)
    - recovery, [Recover Fast from Data Loss](17-Designing-for-Resilience.md#ref-resil_datres_recov)-[Recover Fast from Data Loss](17-Designing-for-Resilience.md#ref-id2564)
  - dependency management, [Dependency Management](17-Designing-for-Resilience.md#ref-id2482)

    - controls, [Representations and Controls](17-Designing-for-Resilience.md#ref-id2485)
    - dependency failures, [Resilience to Dependency Failures](17-Designing-for-Resilience.md#ref-id2495)
    - fallback availability, [Managing Fallbacks](17-Designing-for-Resilience.md#ref-id2501)
    - system representation, [Representations and Controls](17-Designing-for-Resilience.md#ref-rsil_depman_sysrep)-[Representations and Controls](17-Designing-for-Resilience.md#ref-id2490)
  - emergency response

    - incident responder considerations, [For Incident Responders](17-Designing-for-Resilience.md#ref-res_ememod_increspz)-[For Incident Responders](17-Designing-for-Resilience.md#ref-id2581)
    - leadership considerations, [For Leadership](17-Designing-for-Resilience.md#ref-id2583)
    - system developer considerations, [For System Developers](17-Designing-for-Resilience.md#ref-res_ememod_sysdev)-[For System Developers](17-Designing-for-Resilience.md#ref-id2579)
  - evaluating current state, [Taking a Snapshot](17-Designing-for-Resilience.md#ref-id2593)
  - failure domains, [Failure Domains](17-Designing-for-Resilience.md#ref-res_faildom)-[Failure Domains](17-Designing-for-Resilience.md#ref-id2505)

    - aligning deployments to, [Aligning Failure Domains](17-Designing-for-Resilience.md#ref-res_faildom_algndeps)-[Aligning Failure Domains](17-Designing-for-Resilience.md#ref-id2514)
    - global state loss prevention, [Preventing Loss](17-Designing-for-Resilience.md#ref-id2521)
    - recovering, [Recovering Failure Domains](17-Designing-for-Resilience.md#ref-res_faildom_recvr)-[Recovering Failure Domains](17-Designing-for-Resilience.md#ref-id2518)
    - types, [Type of Failures and Domains](17-Designing-for-Resilience.md#ref-res_faildom_tps)-[Type of Failures and Domains](17-Designing-for-Resilience.md#ref-id2509)
  - improvement types, [Higher and Lower Probability](17-Designing-for-Resilience.md#ref-id2429)
  - incident response

    - emergency mode, [Emergency Mode](17-Designing-for-Resilience.md#ref-id2573)
    - incident modes, [Incident Modes](17-Designing-for-Resilience.md#ref-res_incres_incmod)-[Incident Modes](17-Designing-for-Resilience.md#ref-id2576)
    - response CUJ training, [Training and Practicing](17-Designing-for-Resilience.md#ref-res_incrsp_rspcujtrn)-[Training and Practicing](17-Designing-for-Resilience.md#ref-id2588)
    - response CUJs, [Response CUJs](17-Designing-for-Resilience.md#ref-res_incrsp_rspcuj)-[Response CUJs](17-Designing-for-Resilience.md#ref-id2585)
  - input validation, [Input Validation](17-Designing-for-Resilience.md#ref-id2550)

    - bad input types, [Types of Bad Input](17-Designing-for-Resilience.md#ref-id2552)
    - system hardening, [Actionable Hardening](17-Designing-for-Resilience.md#ref-id2554)
  - investing in, [Higher and Lower Probability](17-Designing-for-Resilience.md#ref-resil_invst)-[Higher and Lower Probability](17-Designing-for-Resilience.md#ref-id2430), [Drivers and Costs](17-Designing-for-Resilience.md#ref-id2592)
  - overload management, [Overload Management](17-Designing-for-Resilience.md#ref-res_ovrldman)-[Overload Management](17-Designing-for-Resilience.md#ref-id2523)

    - adaptive throttling, [Client-Side Controls](17-Designing-for-Resilience.md#ref-tisl_olod_adthr)-[Client-Side Controls](17-Designing-for-Resilience.md#ref-id2540)
    - cascading failures, [Avoiding Cascading Failures](17-Designing-for-Resilience.md#ref-id2527)
    - isolating failures, [Isolating Overload](17-Designing-for-Resilience.md#ref-tisl_olod_isoflrs)-[Isolating Overload](17-Designing-for-Resilience.md#ref-id2544)
    - load shedding and graceful degradation, [Server-Side Controls](17-Designing-for-Resilience.md#ref-id2531)
    - mitigations, [Actionable Mitigations](17-Designing-for-Resilience.md#ref-id2547)
    - request retry logic, [Client-Side Controls](17-Designing-for-Resilience.md#ref-id2536)
  - principles, [Google’s Principles for Reliability and Resilience](17-Designing-for-Resilience.md#ref-resil_princ)-[Google’s Principles for Reliability and Resilience](17-Designing-for-Resilience.md#ref-id2434)

    - benefits, [Enforcement Through Technology](17-Designing-for-Resilience.md#ref-id2435)
    - ensuring conformity to, [Enforcement Through Technology](17-Designing-for-Resilience.md#ref-resil_princ_conf)-[Enforcement Through Technology](17-Designing-for-Resilience.md#ref-id2436)
  - protecting dependents, [Defense of Dependents](17-Designing-for-Resilience.md#ref-rsil_protdep)-[Defense of Dependents](17-Designing-for-Resilience.md#ref-id2498)
  - risk management, [Risk Management](17-Designing-for-Resilience.md#ref-resil_riskman)-[Risk Management](17-Designing-for-Resilience.md#ref-id2442)

    - failure probabilities, [Probabilities](17-Designing-for-Resilience.md#ref-res_rskman_failprob_rskman)-[Probabilities](17-Designing-for-Resilience.md#ref-id2455)
    - responsibilities of leadership, [The Role of Leadership](17-Designing-for-Resilience.md#ref-id2449)
    - responsibilities of teams, [The Role of Teams](17-Designing-for-Resilience.md#ref-id2444)
  - systematic approach to, [Making It Practical](17-Designing-for-Resilience.md#ref-id2594)
  - uniformity of tooling, standards, and policies, [The Role of Uniformity](17-Designing-for-Resilience.md#ref-id2437)
  - user expectations, [User Expectations](17-Designing-for-Resilience.md#ref-id2431)
  - validating resilience capability, [Qualification](17-Designing-for-Resilience.md#ref-resil_valres)-[Qualification](17-Designing-for-Resilience.md#ref-id2566)

    - test environment maintenance, [Environments and Shifting Left](17-Designing-for-Resilience.md#ref-resil_valres_tstenv)-[Environments and Shifting Left](17-Designing-for-Resilience.md#ref-id2568)
    - test environments, [Realistic Environments](17-Designing-for-Resilience.md#ref-id2570)
  - validation design considerations, [Practical Validation](17-Designing-for-Resilience.md#ref-resil_valdescons)-[Practical Validation](17-Designing-for-Resilience.md#ref-id2572)
  - verifying, [Verifying Resilience](21-How-AI-Supports-SRE.md#ref-resil_verf)-[Verifying Resilience](21-How-AI-Supports-SRE.md#ref-id2883)
- resilience testing, [Resilience tests](14-Testing.md#ref-id2112), [Introduction to DiRT](14-Testing.md#ref-id2154)
- resilient products, [Resilient Products](21-How-AI-Supports-SRE.md#ref-id2885)

  - design and launch reviews, [AI Design and Launch Reviews](21-How-AI-Supports-SRE.md#ref-id2889)
  - hierarchy of production health, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1022)
  - production health, [Resilient Products](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1061)
  - SRE automation considerations, [AI as an SRE Force Multiplier](21-How-AI-Supports-SRE.md#ref-id2887)
- resource constraints, platform evolution, [The Trend Toward Intent-Based Coordination Systems](03-Trends-in-Production.md#ref-id1137)
- resource exhaustion, fault injection testing, [Testing Infrastructure](14-Testing.md#ref-id2190)
- resource pooling

  - Flex, [Flex: Google’s resource pooling system](15-Capacity-Planning.md#ref-id2297)

    - scaling composite services, [Scaling composite services](15-Capacity-Planning.md#ref-resrcpl_flx_scl)-[The value of a unified abstraction](15-Capacity-Planning.md#ref-id2301)
  - peak of sums, [The theory: Sum of peaks versus peak of sums](15-Capacity-Planning.md#ref-id2293)
- response CUJs, [Response CUJs](17-Designing-for-Resilience.md#ref-respcujp)-[Training and Practicing](17-Designing-for-Resilience.md#ref-id2591)
- restore plans, creating, [Creating a Data Recovery Policy](16-Data-Management.md#ref-restpln_creat)-[Creating a Data Recovery Policy](16-Data-Management.md#ref-id2426)
- Restore Time Objectives (RTOs), data management SLOs, [Restore Time Objective](16-Data-Management.md#ref-rto_datmanslo)
- Restore Window Objectives (RWOs), data management SLOs, [Restore Window Objective (RWO)](16-Data-Management.md#ref-rwo_datmanslo)-[Restore Window Objective (RWO)](16-Data-Management.md#ref-id2377)
- restores, testing, [Restore Testing](16-Data-Management.md#ref-rest_tst)-[Decide How You Will Perform Restore Testing](16-Data-Management.md#ref-id2417)
- retention, managing, [Attrition and Retention](05-SRE-Hiring-Training-and-Career-Management.md#ref-retman)-[Attrition and Retention](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1385)
- retrofitting, [Retrofitting](02-The-Value-of-Reliability.md#ref-id1091)
- retry logic, overload management, [Client-Side Controls](17-Designing-for-Resilience.md#ref-id2538)
- reverse engineering, [Informal learning methods](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1355)
- risk management, [Continuous Preparedness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1045), [Risk Management](17-Designing-for-Resilience.md#ref-rskman)-[Risk Management](17-Designing-for-Resilience.md#ref-id2441)

  - change management, [Change Management](17-Designing-for-Resilience.md#ref-rskman_chngman)-[Change Management](17-Designing-for-Resilience.md#ref-id2457)

    - defense in depth, [Defense in Depth](17-Designing-for-Resilience.md#ref-id2477)
    - multiple changes, [Change Concurrency](17-Designing-for-Resilience.md#ref-id2464)
    - progressive rollouts, [Progressive Rollout](17-Designing-for-Resilience.md#ref-rskman_chngman_progrol)-[Progressive Rollout](17-Designing-for-Resilience.md#ref-id2461)
    - reverting changes, [Safe Mitigations](17-Designing-for-Resilience.md#ref-rskman_chngman_rev)-[Safe Mitigations](17-Designing-for-Resilience.md#ref-id2470)
    - risk sensitivity, [Risk Tolerance](17-Designing-for-Resilience.md#ref-id2474)
    - supervision, [Change Supervision](17-Designing-for-Resilience.md#ref-rskman_chngman_supv)-[Change Supervision](17-Designing-for-Resilience.md#ref-id2467)
  - data loss, [Data Resilience](17-Designing-for-Resilience.md#ref-rskman_datres)-[Data Resilience](17-Designing-for-Resilience.md#ref-id2555)

    - critical data fallbacks, [Independent Fallbacks for Critical Data](17-Designing-for-Resilience.md#ref-rskman_datres_crtdatflbk)-[Independent Fallbacks for Critical Data](17-Designing-for-Resilience.md#ref-id2561)
    - deglobalization, [Deglobalize Data Loss](17-Designing-for-Resilience.md#ref-rskman_datres_deglob)-[Deglobalize Data Loss](17-Designing-for-Resilience.md#ref-id2557)
    - deletion resilience, [Delete and Undelete Data Correctly](17-Designing-for-Resilience.md#ref-rskman_datres_delres)-[Delete and Undelete Data Correctly](17-Designing-for-Resilience.md#ref-id2559)
    - recovery, [Recover Fast from Data Loss](17-Designing-for-Resilience.md#ref-rskman_datres_recov)-[Recover Fast from Data Loss](17-Designing-for-Resilience.md#ref-id2563)
  - dependency management, [Dependency Management](17-Designing-for-Resilience.md#ref-id2481)

    - controls, [Representations and Controls](17-Designing-for-Resilience.md#ref-id2484)
    - dependency failures, [Resilience to Dependency Failures](17-Designing-for-Resilience.md#ref-id2494)
    - fallback availability, [Managing Fallbacks](17-Designing-for-Resilience.md#ref-id2500)
    - system representation, [Representations and Controls](17-Designing-for-Resilience.md#ref-rskman_depman_sysrep)-[Representations and Controls](17-Designing-for-Resilience.md#ref-id2489)
  - failure domains, [Failure Domains](17-Designing-for-Resilience.md#ref-rskman_fluredom)-[Failure Domains](17-Designing-for-Resilience.md#ref-id2503)

    - aligning deployments to, [Aligning Failure Domains](17-Designing-for-Resilience.md#ref-rskman_fluredom_algndep)-[Aligning Failure Domains](17-Designing-for-Resilience.md#ref-id2512)
    - global state loss prevention, [Preventing Loss](17-Designing-for-Resilience.md#ref-id2519)
    - recovering, [Recovering Failure Domains](17-Designing-for-Resilience.md#ref-rskman_fluredom_recvr)-[Recovering Failure Domains](17-Designing-for-Resilience.md#ref-id2516)
    - types, [Type of Failures and Domains](17-Designing-for-Resilience.md#ref-rskman_fluredom_tps)-[Type of Failures and Domains](17-Designing-for-Resilience.md#ref-id2507)
  - failure probabilities, [Probabilities](17-Designing-for-Resilience.md#ref-rskman_failprob)-[Probabilities](17-Designing-for-Resilience.md#ref-id2454)
  - identifying risks, [Risk as a Leading Indicator of Reliability](23-Future-of-SRE.md#ref-id2956)
  - input validation, [Input Validation](17-Designing-for-Resilience.md#ref-id2549)

    - bad input types, [Types of Bad Input](17-Designing-for-Resilience.md#ref-id2551)
    - system hardening, [Actionable Hardening](17-Designing-for-Resilience.md#ref-id2553)
  - overload management, [Overload Management](17-Designing-for-Resilience.md#ref-rskman_ovrldman)-[Overload Management](17-Designing-for-Resilience.md#ref-id2522)

    - adaptive throttling, [Client-Side Controls](17-Designing-for-Resilience.md#ref-rskman_olod_adthr)-[Client-Side Controls](17-Designing-for-Resilience.md#ref-id2539)
    - cascading failures, [Avoiding Cascading Failures](17-Designing-for-Resilience.md#ref-id2526)
    - isolating failures, [Isolating Overload](17-Designing-for-Resilience.md#ref-rskman_olod_isoflrs)-[Isolating Overload](17-Designing-for-Resilience.md#ref-id2543)
    - load shedding and graceful degradation, [Server-Side Controls](17-Designing-for-Resilience.md#ref-id2530)
    - mitigations, [Actionable Mitigations](17-Designing-for-Resilience.md#ref-id2546)
    - request retry logic, [Client-Side Controls](17-Designing-for-Resilience.md#ref-id2535)
  - protecting dependents, [Defense of Dependents](17-Designing-for-Resilience.md#ref-rskman_protdep)-[Defense of Dependents](17-Designing-for-Resilience.md#ref-id2497)
  - responsibilities of leadership, [The Role of Leadership](17-Designing-for-Resilience.md#ref-id2448)
  - responsibilities of teams, [The Role of Teams](17-Designing-for-Resilience.md#ref-id2443)
  - risk identification, [SRE for Security and Privacy](22-SRE-in-Diverse-Environments.md#ref-rskman_rskid)-[SRE for Security and Privacy](22-SRE-in-Diverse-Environments.md#ref-id2949)
  - validating resilience capability, [Qualification](17-Designing-for-Resilience.md#ref-rskman_valres)-[Qualification](17-Designing-for-Resilience.md#ref-id2565)

    - test environment maintenance, [Environments and Shifting Left](17-Designing-for-Resilience.md#ref-rskman_valres_tstenv)-[Environments and Shifting Left](17-Designing-for-Resilience.md#ref-id2567)
    - test environments, [Realistic Environments](17-Designing-for-Resilience.md#ref-id2569)
  - validation design considerations, [Practical Validation](17-Designing-for-Resilience.md#ref-rskman_valdescons)-[Practical Validation](17-Designing-for-Resilience.md#ref-id2571)
- risk tolerance, supply planning, [Supply Planning](15-Capacity-Planning.md#ref-id2262)
- Rivers, Leah, [Effectiveness](18-Platform-Engineering-in-SRE.md#ref-id2658)
- root cause analysis (see RCA)
- RPCs (Remote Procedure Calls)

  - exporting version metadata, [Implementation](14-Testing.md#ref-rpc_resp_expvrsmetdat)-[Attribution metrics](14-Testing.md#ref-id2170)
  - STPA analysis, [Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2001)
- RPOs (see Recovery Point Objectives)
- RTOs (Recovery Time Objectives), [Organizations Rethinking Reliability](03-Trends-in-Production.md#ref-id1157)
- rule-oriented culture, [Westrum’s Typology of Organizational Culture](04-The-Cultural-Context-of-SRE.md#ref-id1266)
- runbooks, [Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1301)
-->

## R

- Rasmussen，Jens，[动态社会中的风险管理](11-learning-from-incidents.md#ref-id1904)
- RCA （根因分析），[传统因果模型的局限](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-rcanasis) - [传统因果模型的局限](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1945)

  - 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1012)
  - 事件响应, [根因分析](10-incident-management-and-on-call.md#ref-id1818), [缓解影响与根因分析](21-how-ai-supports-sre.md#ref-id2866)
- 反应阶段，组织可靠性，[被动响应阶段](06-organizational-structures-for-sre.md#ref-reactph_orgrel) - [被动响应阶段](06-organizational-structures-for-sre.md#ref-id1426)
- Reason，James T.，[瑞士奶酪模型](11-learning-from-incidents.md#ref-id1901)
- 恢复点目标 （RPOs），[组织如何重新思考可靠性](03-trends-in-production.md#ref-id1158)

  - 数据管理 SLO，[恢复点目标](16-data-management.md#ref-id2372)
- 恢复时间目标（RTOs），[组织如何重新思考可靠性](03-trends-in-production.md#ref-id1156)
- 区域推出系统，自动化，[自动化区域发布系统](13-automation-and-tooling.md#ref-id2049)
- 回归测试，[回归测试](14-testing.md#ref-id2109)
- 条例

  - 数字主权，[数字主权与内嵌式合规](03-trends-in-production.md#ref-id1196)
  - 嵌入式监管逻辑，[向基于意图的协调系统演进](03-trends-in-production.md#ref-id1136)
- 发布管理，基础设施的改进，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1048)
- 释放程序，迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1014)
- 补救计划，事后复盘，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1883)
- 远程程序呼叫（参见 RPCs）
- 韧性, [面向韧性的设计](17-designing-for-resilience.md#ref-resil)-[韧性的重要性](17-designing-for-resilience.md#ref-id2427)

  - AI 角色，[无人参与的故障](17-designing-for-resilience.md#ref-id2595)
  - （e） 变革管理，[变更管理](17-designing-for-resilience.md#ref-res_chngman) - [变更管理](17-designing-for-resilience.md#ref-id2458)

    - 深度防御，[纵深防御](17-designing-for-resilience.md#ref-id2478)
    - 多个更改，[并发变更](17-designing-for-resilience.md#ref-id2465)
    - 渐进式发布，[渐进式发布](17-designing-for-resilience.md#ref-res_chngman_progrol) - [渐进式发布](17-designing-for-resilience.md#ref-id2462)
    - 恢复更改，[安全的缓解措施](17-designing-for-resilience.md#ref-res_chngman_rev) - [安全的缓解措施](17-designing-for-resilience.md#ref-id2471)
    - 风险敏感性，[风险承受能力](17-designing-for-resilience.md#ref-id2475)
    - 监督，[变更监管](17-designing-for-resilience.md#ref-res_chngman_supv) - [变更监管](17-designing-for-resilience.md#ref-id2468)
  - 比较可靠性，[可靠性如何涌现](17-designing-for-resilience.md#ref-resil_creliab) - [可靠性如何涌现](17-designing-for-resilience.md#ref-id2428)
  - 数据损失，[数据韧性](17-designing-for-resilience.md#ref-resil_datres) - [数据韧性](17-designing-for-resilience.md#ref-id2556)

    - 关键数据倒计时，[为关键数据提供独立的回退方案](17-designing-for-resilience.md#ref-resil_datres_crtdatflbk) - [为关键数据提供独立的回退方案](17-designing-for-resilience.md#ref-id2562)
    - 非全球化，[限制数据丢失的影响范围](17-designing-for-resilience.md#ref-resil_datres_deglob) - [限制数据丢失的影响范围](17-designing-for-resilience.md#ref-id2558)
    - 删除 韧性，[正确删除与恢复数据](17-designing-for-resilience.md#ref-resil_datres_delres) - [正确删除与恢复数据](17-designing-for-resilience.md#ref-id2560)
    - 恢复，[数据丢失后快速恢复](17-designing-for-resilience.md#ref-resil_datres_recov) - [数据丢失后快速恢复](17-designing-for-resilience.md#ref-id2564)
  - 扶养管理，[依赖管理](17-designing-for-resilience.md#ref-id2482)

    - 控制，[表示方式与控制措施](17-designing-for-resilience.md#ref-id2485)
    - 依赖失败，[应对依赖项故障的韧性](17-designing-for-resilience.md#ref-id2495)
    - 倒计时 可用性，[管理回退方案](17-designing-for-resilience.md#ref-id2501)
    - 系统代表，[表示方式与控制措施](17-designing-for-resilience.md#ref-rsil_depman_sysrep) - [表示方式与控制措施](17-designing-for-resilience.md#ref-id2490)
  - 应急反应

    - 事件应对因素，[面向事件响应人员](17-designing-for-resilience.md#ref-res_ememod_increspz) - [面向事件响应人员](17-designing-for-resilience.md#ref-id2581)
    - 领导才能考虑，[面向领导层](17-designing-for-resilience.md#ref-id2583)
    - 系统开发商的考虑，[面向系统开发人员](17-designing-for-resilience.md#ref-res_ememod_sysdev) - [面向系统开发人员](17-designing-for-resilience.md#ref-id2579)
  - 评估当前状态，[创建快照](17-designing-for-resilience.md#ref-id2593)
  - 故障域，[故障域](17-designing-for-resilience.md#ref-res_faildom) - [故障域](17-designing-for-resilience.md#ref-id2505)

    - 将部署对齐到，[对齐故障域](17-designing-for-resilience.md#ref-res_faildom_algndeps) - [对齐故障域](17-designing-for-resilience.md#ref-id2514)
    - （a）全球国家损失预防，[防止损失](17-designing-for-resilience.md#ref-id2521)
    - 恢复，[恢复故障域](17-designing-for-resilience.md#ref-res_faildom_recvr) - [恢复故障域](17-designing-for-resilience.md#ref-id2518)
    - 类型，[故障类型与故障域](17-designing-for-resilience.md#ref-res_faildom_tps) - [故障类型与故障域](17-designing-for-resilience.md#ref-id2509)
  - 改进类型，[概率的高低](17-designing-for-resilience.md#ref-id2429)
  - 事件响应

    - 紧急模式，[应急模式](17-designing-for-resilience.md#ref-id2573)
    - 事件模式，[事件模式](17-designing-for-resilience.md#ref-res_incres_incmod) - [事件模式](17-designing-for-resilience.md#ref-id2576)
    - 反应 CUJ 培训，[培训与演练](17-designing-for-resilience.md#ref-res_incrsp_rspcujtrn)-[培训与演练](17-designing-for-resilience.md#ref-id2588)
    - 反应 CUJs，[事件响应中的关键用户路径](17-designing-for-resilience.md#ref-res_incrsp_rspcuj) - [事件响应中的关键用户路径](17-designing-for-resilience.md#ref-id2585)
  - 输入验证，[输入校验](17-designing-for-resilience.md#ref-id2550)

    - 输入类型差，[错误输入的类型](17-designing-for-resilience.md#ref-id2552)
    - 系统加固，[可执行的加固措施](17-designing-for-resilience.md#ref-id2554)
  - 投资，[概率的高低](17-designing-for-resilience.md#ref-resil_invst) - [概率的高低](17-designing-for-resilience.md#ref-id2430)，[驱动因素与成本](17-designing-for-resilience.md#ref-id2592)
  - 超载管理，[过载管理](17-designing-for-resilience.md#ref-res_ovrldman) - [过载管理](17-designing-for-resilience.md#ref-id2523)

    - 适应性节流，[客户端控制措施](17-designing-for-resilience.md#ref-tisl_olod_adthr) - [客户端控制措施](17-designing-for-resilience.md#ref-id2540)
    - 连锁失败，[避免级联故障](17-designing-for-resilience.md#ref-id2527)
    - 孤立失败，[隔离过载](17-designing-for-resilience.md#ref-tisl_olod_isoflrs) - [隔离过载](17-designing-for-resilience.md#ref-id2544)
    - 负荷搁浅和优雅降级，[服务端控制措施](17-designing-for-resilience.md#ref-id2531)
    - 缓解，[可执行的缓解措施](17-designing-for-resilience.md#ref-id2547)
    - 请求重试逻辑，[客户端控制措施](17-designing-for-resilience.md#ref-id2536)
  - 原则，[Google 的可靠性与韧性原则](17-designing-for-resilience.md#ref-resil_princ) - [Google 的可靠性与韧性原则](17-designing-for-resilience.md#ref-id2434)

    - 福利，[通过技术手段强制执行](17-designing-for-resilience.md#ref-id2435)
    - 确保符合，[通过技术手段强制执行](17-designing-for-resilience.md#ref-resil_princ_conf) - [通过技术手段强制执行](17-designing-for-resilience.md#ref-id2436)
  - 保护受抚养人，[保护下游使用方](17-designing-for-resilience.md#ref-rsil_protdep) - [保护下游使用方](17-designing-for-resilience.md#ref-id2498)
  - 风险管理，[风险管理](17-designing-for-resilience.md#ref-resil_riskman) - [风险管理](17-designing-for-resilience.md#ref-id2442)

    - 故障概率，[概率](17-designing-for-resilience.md#ref-res_rskman_failprob_rskman) - [概率](17-designing-for-resilience.md#ref-id2455)
    - 领导责任，[领导层的作用](17-designing-for-resilience.md#ref-id2449)
    - 团队的责任，[团队的作用](17-designing-for-resilience.md#ref-id2444)
  - [付诸实践](17-designing-for-resilience.md#ref-id2594)
  - 工具、标准和政策的统一性，[统一性的作用](17-designing-for-resilience.md#ref-id2437)
  - 用户期望，[用户期望](17-designing-for-resilience.md#ref-id2431)
  - 验证 韧性 能力，[资格验证](17-designing-for-resilience.md#ref-resil_valres) - [资格验证](17-designing-for-resilience.md#ref-id2566)

    - 试验环境维护，[环境与左移](17-designing-for-resilience.md#ref-resil_valres_tstenv) - [环境与左移](17-designing-for-resilience.md#ref-id2568)
    - 测试环境，[贴近真实情况的环境](17-designing-for-resilience.md#ref-id2570)
  - 审定设计考虑，[切实可行的验证](17-designing-for-resilience.md#ref-resil_valdescons) - [切实可行的验证](17-designing-for-resilience.md#ref-id2572)
  - 核实，[验证韧性](21-how-ai-supports-sre.md#ref-resil_verf) - [验证韧性](21-how-ai-supports-sre.md#ref-id2883)
- 韧性 测试，[韧性测试](14-testing.md#ref-id2112)，[DiRT 简介](14-testing.md#ref-id2154)
- 具有弹性的产品，[有韧性的产品](21-how-ai-supports-sre.md#ref-id2885)

  - （a）设计和发布审查，[AI 设计与上线评审](21-how-ai-supports-sre.md#ref-id2889)
  - 生产卫生等级，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1022)
  - [有韧性的产品](01-introduction-modeling-what-we-do-and-why.md#ref-id1061)
  - SRE 自动化考虑，[用 AI 提高 SRE 工作效率](21-how-ai-supports-sre.md#ref-id2887)
- 资源限制，平台演变，[向基于意图的协调系统演进](03-trends-in-production.md#ref-id1137)
- 资源耗尽、故障注入测试，[测试基础设施](14-testing.md#ref-id2190)
- 资源集成

  - 飞力，[Flex：Google 的资源池化系统](15-capacity-planning.md#ref-id2297)

    - 缩放复合服务，[扩展复合服务](15-capacity-planning.md#ref-resrcpl_flx_scl) - [统一抽象的价值](15-capacity-planning.md#ref-id2301)
  - 最高金额，[理论：峰值之和与总和的峰值](15-capacity-planning.md#ref-id2293)
- 反应 CUJs，[事件响应中的关键用户路径](17-designing-for-resilience.md#ref-respcujp) - [培训与演练](17-designing-for-resilience.md#ref-id2591)
- 恢复计划，创建，[制定数据恢复策略](16-data-management.md#ref-restpln_creat) - [制定数据恢复策略](16-data-management.md#ref-id2426)
- 恢复时间目标（RTOs），数据管理 SLO，[恢复时间目标](16-data-management.md#ref-rto_datmanslo)
- 恢复窗口目标 （RWOs），数据管理 SLO，[恢复窗口目标（RWO）](16-data-management.md#ref-rwo_datmanslo) - [恢复窗口目标（RWO）](16-data-management.md#ref-id2377)
- 恢复、测试、[恢复测试](16-data-management.md#ref-rest_tst) - [确定恢复测试的执行方式](16-data-management.md#ref-id2417)
- 保留、管理、[人员流失与留任](05-sre-hiring-training-and-career-management.md#ref-retman) - [人员流失与留任](05-sre-hiring-training-and-career-management.md#ref-id1385)
- 改造，[事后改造](02-the-value-of-reliability.md#ref-id1091)
- 重试逻辑，超载管理，[客户端控制措施](17-designing-for-resilience.md#ref-id2538)
- 逆向工程，[非正式学习方法](05-sre-hiring-training-and-career-management.md#ref-id1355)
- 风险管理，[持续准备](01-introduction-modeling-what-we-do-and-why.md#ref-id1045)，[风险管理](17-designing-for-resilience.md#ref-rskman)-[风险管理](17-designing-for-resilience.md#ref-id2441)

  - （e） 变革管理，[变更管理](17-designing-for-resilience.md#ref-rskman_chngman) - [变更管理](17-designing-for-resilience.md#ref-id2457)

    - 深度防御，[纵深防御](17-designing-for-resilience.md#ref-id2477)
    - 多个更改，[并发变更](17-designing-for-resilience.md#ref-id2464)
    - 渐进式发布，[渐进式发布](17-designing-for-resilience.md#ref-rskman_chngman_progrol) - [渐进式发布](17-designing-for-resilience.md#ref-id2461)
    - 恢复更改，[安全的缓解措施](17-designing-for-resilience.md#ref-rskman_chngman_rev) - [安全的缓解措施](17-designing-for-resilience.md#ref-id2470)
    - 风险敏感性，[风险承受能力](17-designing-for-resilience.md#ref-id2474)
    - 监督，[变更监管](17-designing-for-resilience.md#ref-rskman_chngman_supv) - [变更监管](17-designing-for-resilience.md#ref-id2467)
  - 数据损失，[数据韧性](17-designing-for-resilience.md#ref-rskman_datres) - [数据韧性](17-designing-for-resilience.md#ref-id2555)

    - 关键数据倒计时，[为关键数据提供独立的回退方案](17-designing-for-resilience.md#ref-rskman_datres_crtdatflbk) - [为关键数据提供独立的回退方案](17-designing-for-resilience.md#ref-id2561)
    - 非全球化，[限制数据丢失的影响范围](17-designing-for-resilience.md#ref-rskman_datres_deglob) - [限制数据丢失的影响范围](17-designing-for-resilience.md#ref-id2557)
    - 删除 韧性，[正确删除与恢复数据](17-designing-for-resilience.md#ref-rskman_datres_delres) - [正确删除与恢复数据](17-designing-for-resilience.md#ref-id2559)
    - 恢复，[数据丢失后快速恢复](17-designing-for-resilience.md#ref-rskman_datres_recov) - [数据丢失后快速恢复](17-designing-for-resilience.md#ref-id2563)
  - 扶养管理，[依赖管理](17-designing-for-resilience.md#ref-id2481)

    - 控制，[表示方式与控制措施](17-designing-for-resilience.md#ref-id2484)
    - 依赖失败，[应对依赖项故障的韧性](17-designing-for-resilience.md#ref-id2494)
    - 倒计时 可用性，[管理回退方案](17-designing-for-resilience.md#ref-id2500)
    - 系统代表，[表示方式与控制措施](17-designing-for-resilience.md#ref-rskman_depman_sysrep) - [表示方式与控制措施](17-designing-for-resilience.md#ref-id2489)
  - 故障域，[故障域](17-designing-for-resilience.md#ref-rskman_fluredom) - [故障域](17-designing-for-resilience.md#ref-id2503)

    - 将部署对齐到，[对齐故障域](17-designing-for-resilience.md#ref-rskman_fluredom_algndep) - [对齐故障域](17-designing-for-resilience.md#ref-id2512)
    - （a）全球国家损失预防，[防止损失](17-designing-for-resilience.md#ref-id2519)
    - 恢复，[恢复故障域](17-designing-for-resilience.md#ref-rskman_fluredom_recvr) - [恢复故障域](17-designing-for-resilience.md#ref-id2516)
    - 类型，[故障类型与故障域](17-designing-for-resilience.md#ref-rskman_fluredom_tps) - [故障类型与故障域](17-designing-for-resilience.md#ref-id2507)
  - 故障概率，[概率](17-designing-for-resilience.md#ref-rskman_failprob) - [概率](17-designing-for-resilience.md#ref-id2454)
  - 识别风险，[将风险作为可靠性的先行指标](23-future-of-sre.md#ref-id2956)
  - 输入验证，[输入校验](17-designing-for-resilience.md#ref-id2549)

    - 输入类型差，[错误输入的类型](17-designing-for-resilience.md#ref-id2551)
    - 系统加固，[可执行的加固措施](17-designing-for-resilience.md#ref-id2553)
  - 超载管理，[过载管理](17-designing-for-resilience.md#ref-rskman_ovrldman) - [过载管理](17-designing-for-resilience.md#ref-id2522)

    - 适应性节流，[客户端控制措施](17-designing-for-resilience.md#ref-rskman_olod_adthr) - [客户端控制措施](17-designing-for-resilience.md#ref-id2539)
    - 连锁失败，[避免级联故障](17-designing-for-resilience.md#ref-id2526)
    - 孤立失败，[隔离过载](17-designing-for-resilience.md#ref-rskman_olod_isoflrs) - [隔离过载](17-designing-for-resilience.md#ref-id2543)
    - 负荷搁浅和优雅降级，[服务端控制措施](17-designing-for-resilience.md#ref-id2530)
    - 缓解，[可执行的缓解措施](17-designing-for-resilience.md#ref-id2546)
    - 请求重试逻辑，[客户端控制措施](17-designing-for-resilience.md#ref-id2535)
  - 保护受抚养人，[保护下游使用方](17-designing-for-resilience.md#ref-rskman_protdep) - [保护下游使用方](17-designing-for-resilience.md#ref-id2497)
  - 领导责任，[领导层的作用](17-designing-for-resilience.md#ref-id2448)
  - 团队的责任，[团队的作用](17-designing-for-resilience.md#ref-id2443)
  - 风险识别，[安全与隐私领域的 SRE](22-sre-in-diverse-environments.md#ref-rskman_rskid) - [安全与隐私领域的 SRE](22-sre-in-diverse-environments.md#ref-id2949)
  - 验证 韧性 能力，[资格验证](17-designing-for-resilience.md#ref-rskman_valres) - [资格验证](17-designing-for-resilience.md#ref-id2565)

    - 试验环境维护，[环境与左移](17-designing-for-resilience.md#ref-rskman_valres_tstenv) - [环境与左移](17-designing-for-resilience.md#ref-id2567)
    - 测试环境，[贴近真实情况的环境](17-designing-for-resilience.md#ref-id2569)
  - 审定设计考虑，[切实可行的验证](17-designing-for-resilience.md#ref-rskman_valdescons) - [切实可行的验证](17-designing-for-resilience.md#ref-id2571)
- 风险承受能力，供应规划，[供给规划](15-capacity-planning.md#ref-id2262)
- Rivers, Leah， [有效性](18-platform-engineering-in-sre.md#ref-id2658)
- 根因分析（见 RCA）。
- RPCs （远程程序电话）

  - 导出版本元数据，[实现方式](14-testing.md#ref-rpc_resp_expvrsmetdat) - [归因指标](14-testing.md#ref-id2170)
  - STPA 分析，[为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2001)
- RPOs （见回收点目标）
- RTOs （恢复时间目标），[组织如何重新思考可靠性](03-trends-in-production.md#ref-id1157)
- 面向规则的文化，[Westrum 的组织文化分类](04-the-cultural-context-of-sre.md#ref-id1266)
- 运行图，[从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1301)

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
## S

- safety engineering, [Why Systems Theory and Safety Engineering Matters for SRE](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1994)

  - compared to SRE methods, [Contrasting Traditional SRE Methods with STPA/CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2006)
- Safety I system, [A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-sfti)-[A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-id1913)
- Safety II system, [A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-safii)-[A Tale of Two Safeties](11-Learning-from-Incidents.md#ref-id1914)
- SAIF (Secure AI Framework), [Security and Compliance](20-How-SRE-Supports-AI.md#ref-id2830)
- scaling

  - automation, [Scaling Automation](13-Automation-and-Tooling.md#ref-id2024)

    - capacity provisioning example, [Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-scl_capproex)-[Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-id2031)
    - incident management example, [Example: Incident Management](13-Automation-and-Tooling.md#ref-scl_capincmanex)-[Example: Incident Management](13-Automation-and-Tooling.md#ref-id2037)
  - client telemetry, [Scaling](09-Observability-and-Monitoring.md#ref-scl_clntel)-[Scaling to the ecosystem](09-Observability-and-Monitoring.md#ref-id1716)
- schedulers, ML workloads, [Scheduling Primitives](20-How-SRE-Supports-AI.md#ref-schdlrs_mlwrklds)-[Scheduling Primitives](20-How-SRE-Supports-AI.md#ref-id2815)
- schedules, on-call rotation, [Hours of Availability](10-Incident-Management-and-On-Call.md#ref-id1789)
- scorecards

  - advantages and limitations, [Why Are Scorecards Hard to Get Rid Of?](06-Organizational-Structures-for-SRE.md#ref-id1437)
  - KPIs, [Scorecards](06-Organizational-Structures-for-SRE.md#ref-id1433)

    - risks of, [Why Do They Fall Short?](06-Organizational-Structures-for-SRE.md#ref-id1435)
  - ProdEx program, [Case Study: ProdEx—Google’s Production Excellence Program](06-Organizational-Structures-for-SRE.md#ref-id1440)
  - use, [Effective Scorecard Use](06-Organizational-Structures-for-SRE.md#ref-scrcrds_use)-[Case study: National retail chain](06-Organizational-Structures-for-SRE.md#ref-id1444)
- SDC (silent data corruption), [Checksums](16-Data-Management.md#ref-id2340)
- SDLC (software development lifecycle), [The Software Development Lifecycle](19-SRE-at-the-Tipping-Point.md#ref-sdlc)-[The Software Development Lifecycle](19-SRE-at-the-Tipping-Point.md#ref-id2693)

  - AI dev

    - effect on production work, [Production Work in the Era of AI Dev](19-SRE-at-the-Tipping-Point.md#ref-id2701)
    - effect on resolving production problems, [Rate of Change](19-SRE-at-the-Tipping-Point.md#ref-sdlc_ai_spdsd)-[Rate of Change](19-SRE-at-the-Tipping-Point.md#ref-id2704)
  - cost and speed improvements, implications, [The SDLC Under Tension and Transition](19-SRE-at-the-Tipping-Point.md#ref-id2697)
  - nonfunctional and functional requirements, [The SDLC and Non-Functional Requirements](19-SRE-at-the-Tipping-Point.md#ref-id2694)
  - social interaction during, [The Social SDLC](19-SRE-at-the-Tipping-Point.md#ref-id2698)
  - SRE engagement, [Service Lifecycle Engagement](07-SRE-Engagement-Models.md#ref-id1538)
- SDO performance, [The Empirical Link: Culture and Performance](04-The-Cultural-Context-of-SRE.md#ref-id1255)
- Secure AI Framework (SAIF), [Security and Compliance](20-How-SRE-Supports-AI.md#ref-id2829)
- security

  - AI system challenges, [Threats and Challenges](20-How-SRE-Supports-AI.md#ref-sec_aisyschal)-[Threats and Challenges](20-How-SRE-Supports-AI.md#ref-id2834)
  - client telemetry, [Privacy and security in client telemetry collection](09-Observability-and-Monitoring.md#ref-id1714)
  - E2E observability, [E2E Observability Privacy and Security Considerations](09-Observability-and-Monitoring.md#ref-sec_obsrv_ete)-[E2E Observability Privacy and Security Considerations](09-Observability-and-Monitoring.md#ref-id1759)
  - risk identification considerations, [SRE for Security and Privacy](22-SRE-in-Diverse-Environments.md#ref-sec_rskidcons)-[SRE for Security and Privacy](22-SRE-in-Diverse-Environments.md#ref-id2948)
- semantic testing, [Configuration tests](14-Testing.md#ref-id2137)
- service disruptions, addressing, [Undefined Denominators](08-Service-Level-Objectives.md#ref-id1602)
- service level agreements (SLAs), [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1552)
- service level indicators (see SLIs)
- service level objectives (see SLOs)
- service lifecycle, SRE engagement, [Service Lifecycle Engagement](07-SRE-Engagement-Models.md#ref-srvlfc_sre)-[Service Lifecycle Engagement](07-SRE-Engagement-Models.md#ref-id1541)
- service-level resistance testing, [Modeling service-level tests](14-Testing.md#ref-servlvltst)-[Modeling service-level tests](14-Testing.md#ref-id2158)
- service-oriented architecture, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1176)
- services

  - assessing with maturity matrix, [Assess maturity and discover baseline reliability](04-The-Cultural-Context-of-SRE.md#ref-id1287)
  - automation, [Levels of Automation](13-Automation-and-Tooling.md#ref-id2018)
  - failure domains, [Failure Domains](17-Designing-for-Resilience.md#ref-srvs_fluredoms)-[Failure Domains](17-Designing-for-Resilience.md#ref-id2506)

    - aligning deployments to, [Aligning Failure Domains](17-Designing-for-Resilience.md#ref-srvs_fluredoms_algndep)-[Aligning Failure Domains](17-Designing-for-Resilience.md#ref-id2515)
    - types, [Type of Failures and Domains](17-Designing-for-Resilience.md#ref-srvs_fluredoms_typs)-[Type of Failures and Domains](17-Designing-for-Resilience.md#ref-id2510)
  - growing complexity of, [Complexity, Scale, and Risk](21-How-AI-Supports-SRE.md#ref-serv_complex)-[Complexity, Scale, and Risk](21-How-AI-Supports-SRE.md#ref-id2840)

    - capabilities needed, [Structuring for Evolution](21-How-AI-Supports-SRE.md#ref-serv_complex_capab)-[Structuring for Evolution](21-How-AI-Supports-SRE.md#ref-id2841)
  - runbooks, [Establish operational readiness from the start](04-The-Cultural-Context-of-SRE.md#ref-id1300)
  - selecting for initial SRE implementation, [Select your starting point](04-The-Cultural-Context-of-SRE.md#ref-id1286)
  - shared state, [Shared State](03-Trends-in-Production.md#ref-id1119)
  - sizing services, automation tools, [Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-serv_autolsszserv)-[Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-id2029)
- shadowing, [Informal learning methods](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1352)
- shared state, [Shared State](03-Trends-in-Production.md#ref-id1117)
- shift down, [Shift Left Turns Into Shift Down](23-Future-of-SRE.md#ref-id2955)

  - embedding reliability in platforms, [Shifting Left and Shifting Down](18-Platform-Engineering-in-SRE.md#ref-id2655)
- shift left, [Platforms as Ecosystems](18-Platform-Engineering-in-SRE.md#ref-id2652), [Shift Left Turns Into Shift Down](23-Future-of-SRE.md#ref-id2954)
- Shook, John, [How Learning Drives Culture](04-The-Cultural-Context-of-SRE.md#ref-id1271)
- silent data corruption (SDC), [Checksums](16-Data-Management.md#ref-id2339)
- simple backups compared to smart, [Smart or Simple?](16-Data-Management.md#ref-simpbckvsmrt)-[Smart or Simple?](16-Data-Management.md#ref-id2403)
- simulations, [Informal learning methods](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1353)
- situational awareness

  - AI impact assessment, [AI Impact Assessment](21-How-AI-Supports-SRE.md#ref-id2860)
  - hierarchy of production health, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1019)
  - incident detection, [From Metrics to Meaning](21-How-AI-Supports-SRE.md#ref-sitawar_incdet)-[From Metrics to Meaning](21-How-AI-Supports-SRE.md#ref-id2856)

    - Detectr platform, [Case Study: Detectr](21-How-AI-Supports-SRE.md#ref-sitawar_incdet_dp)-[Case Study: Detectr](21-How-AI-Supports-SRE.md#ref-id2858)
  - production health, [Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-sitawr_prodhlth)-[Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1042)
- SLAs (service level agreements), [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1551)
- SLIs (service level indicators), [The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1549)

  - defining, [Trustworthy SLIs](08-Service-Level-Objectives.md#ref-id1605)
  - selecting, [Selecting SLIs and Thresholds](08-Service-Level-Objectives.md#ref-id1561)

    - recommendations, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-sli_sel_rec)-[Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1569)
  - types, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1567)
- SLO-eligible accelerators, [What It Means for Accelerators to be SLO-Eligible](20-How-SRE-Supports-AI.md#ref-id2794)
- SLO-gated deployments, compared to fixed-cadence deployments, [From cadenced deployments to SLO-gated deployments](04-The-Cultural-Context-of-SRE.md#ref-id1310)
- SLOs (service level objectives), [The Basics of SLOs](08-Service-Level-Objectives.md#ref-slos)-[The Basics of SLOs](08-Service-Level-Objectives.md#ref-id1627)

  - adoption challenges, [Pitfalls and Remedies in SLO Adoption](08-Service-Level-Objectives.md#ref-slo_adptchlng)-[Pitfalls and Remedies in SLO Adoption](08-Service-Level-Objectives.md#ref-id1572)

    - overcoming, [Pitfalls and Remedies in SLO Adoption](08-Service-Level-Objectives.md#ref-id1571)
  - AI optimizations, [Supporting infrastructure](09-Observability-and-Monitoring.md#ref-id1734)
  - AI systems, [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-slo_aisys)-[Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2772)
  - availability reporting, failure concentration, [Measuring SLO Failure Concentration](08-Service-Level-Objectives.md#ref-slo_avalrep_falcon)-[Measuring SLO Failure Concentration](08-Service-Level-Objectives.md#ref-id1621)
  - client-side, [Client-Side SLOs](08-Service-Level-Objectives.md#ref-id1594)

    - addressing undefined denominators, [Undefined Denominators](08-Service-Level-Objectives.md#ref-slo_clsd_undenom)-[Undefined Denominators](08-Service-Level-Objectives.md#ref-id1603)
    - high noise floor considerations, [High Noise Floor](08-Service-Level-Objectives.md#ref-slo_clsd_nfc)-[High Noise Floor](08-Service-Level-Objectives.md#ref-id1600)
    - instrumentation, [Complex Instrumentation](08-Service-Level-Objectives.md#ref-id1596)
  - composition strategies, [Composing SLOs](09-Observability-and-Monitoring.md#ref-slo_compstrat)-[The important caveat: Correlation](09-Observability-and-Monitoring.md#ref-id1768)

    - parallel dependencies, [Parallel Dependencies (with Hedging)](Appendix-E-The-Mathematics-of-Composing-SLOs.md#ref-id2967)
    - serial dependencies, [The Mathematics of Composing SLOs](Appendix-E-The-Mathematics-of-Composing-SLOs.md#ref-id2966)
  - critical user journey-focused, [Critical User Journeys](08-Service-Level-Objectives.md#ref-id1573)
  - data management, [SLOs](16-Data-Management.md#ref-slo_datman)-[SLOs](16-Data-Management.md#ref-id2370)

    - Recovery Point Objective (RPO), [Recovery Point Objective](16-Data-Management.md#ref-id2371)
    - Restore Time Objective (RTO), [Restore Time Objective](16-Data-Management.md#ref-id2373)
    - Restore Window Objective (RWO), [Restore Window Objective (RWO)](16-Data-Management.md#ref-slo_datman_rwo)-[Restore Window Objective (RWO)](16-Data-Management.md#ref-id2375)
  - defining for brownfield SRE implementations, [Define initial SLOs](04-The-Cultural-Context-of-SRE.md#ref-id1289)
  - defining for greenfield SRE implementations, [Use SLOs as a design input](04-The-Cultural-Context-of-SRE.md#ref-id1295)
  - error budgets, [Error Budgets: SLO-Driven Operations](04-The-Cultural-Context-of-SRE.md#ref-id1307)
  - external versus internal, [External Versus Internal](08-Service-Level-Objectives.md#ref-id1559)
  - implicit, [Implicit SLOs](08-Service-Level-Objectives.md#ref-slo_impimp)-[Implicit SLOs](08-Service-Level-Objectives.md#ref-id1592)
  - labels, [SLO Taxonomy](08-Service-Level-Objectives.md#ref-slo_lab)-[SLO Taxonomy](08-Service-Level-Objectives.md#ref-id1618)
  - meeting for greenfield SRE implementations, [Engineer the system to meet the SLOs](04-The-Cultural-Context-of-SRE.md#ref-id1296)
  - ML goodput, [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2765)
  - model-serving workloads, [Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-slos_modsrvwrklds)-[Service Level Objectives in AI Systems](20-How-SRE-Supports-AI.md#ref-id2774)
  - per-customer, [Per-Customer SLOs](08-Service-Level-Objectives.md#ref-slo_percust)-[Per-Customer SLOs](08-Service-Level-Objectives.md#ref-id1577)

    - benefits, [The Motivation for Per-Customer Reliability](08-Service-Level-Objectives.md#ref-slo_percustben)
    - implementing, [How to Implement Per-Customer SLOs](08-Service-Level-Objectives.md#ref-slo_percustimp)-[SLO thresholds and burn rate](08-Service-Level-Objectives.md#ref-id1583)
    - operationalizing, [Operationalizing Per-Customer SLOs](08-Service-Level-Objectives.md#ref-id1585)
  - production health, [Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1039)
  - as reliability guarantees, [Feature promises versus reliability guarantees](04-The-Cultural-Context-of-SRE.md#ref-id1312)
  - selecting target percentage, [Why Not 100%?](08-Service-Level-Objectives.md#ref-slo_trgtprcnt)-[Why Not 100%?](08-Service-Level-Objectives.md#ref-id1570)
  - SLI selection, [Selecting SLIs and Thresholds](08-Service-Level-Objectives.md#ref-id1560)

    - recommendations, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-slo_sli_recom)-[Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1568)
  - SRE engagement, [Service Lifecycle Engagement](07-SRE-Engagement-Models.md#ref-id1539)
  - SRE engagement considerations, [SLOs and error budgets](07-SRE-Engagement-Models.md#ref-slo_consengcons)-[SLOs and error budgets](07-SRE-Engagement-Models.md#ref-id1487)
  - system health, [Quality over Quantity](03-Trends-in-Production.md#ref-id1147)
  - tools and support, [SLO Tooling and Support Mechanisms](08-Service-Level-Objectives.md#ref-slo_tolsup)-[SLO Tooling and Support Mechanisms](08-Service-Level-Objectives.md#ref-id1606)

    - automatic alert configuration, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-slo_tolsup_aac)-[Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1613)
  - weaknesses, [Weaknesses of the SLO Model](08-Service-Level-Objectives.md#ref-slo_wknss)-[Weaknesses of the SLO Model](08-Service-Level-Objectives.md#ref-id1625)
- Sloss, Ben Treynor, [Step 1: Scope the Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1963)
- slow burn alerts, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-sba)-[Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1609)
- small organizations, SRE practices, [Early-Stage and Smaller Organizations](02-The-Value-of-Reliability.md#ref-smlorgs_sreprct)-[Design review](02-The-Value-of-Reliability.md#ref-id1097)
- small teams

  - AI tools, [Leveraging AI for help](22-SRE-in-Diverse-Environments.md#ref-id2906)
  - collaboration with coworkers, [Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-sre_smtm_cloab)-[Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-id2914)
  - playbooks, [Playbooks](22-SRE-in-Diverse-Environments.md#ref-sre_smtm_plybks)-[Playbooks](22-SRE-in-Diverse-Environments.md#ref-id2909)
  - prioritizing tasks, [Prioritization is key](22-SRE-in-Diverse-Environments.md#ref-sre_smtm_prtsk)-[Prioritization is key](22-SRE-in-Diverse-Environments.md#ref-id2900)
  - scaling challenges, [The Solo SRE: Surviving and Scaling SRE in a Startup or as Part of a New, Small Team](22-SRE-in-Diverse-Environments.md#ref-sre_smtm_chal)-[The Solo SRE: Surviving and Scaling SRE in a Startup or as Part of a New, Small Team](22-SRE-in-Diverse-Environments.md#ref-id2897)
- small teams, first steps, [The first 90 days](22-SRE-in-Diverse-Environments.md#ref-id2903)
- Smart Ad Selection System, [How SRE Supports AI](20-How-SRE-Supports-AI.md#ref-id2729)
- smart backups compared to simple, [Smart or Simple?](16-Data-Management.md#ref-smrtvsimp)-[Smart or Simple?](16-Data-Management.md#ref-id2402)
- smoke tests, [Smoke tests](14-Testing.md#ref-id2107)
- snapshots compared to backups, [Snapshots Versus Backups](16-Data-Management.md#ref-snpsts_vbckups)-[Snapshots Versus Backups](16-Data-Management.md#ref-id2390)
- sociotechnical foundations, production health, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-soctech_prodhlth)-[Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1035)
- sociotechnical systems, [Theoretical Research in the Field of Safety Science](11-Learning-from-Incidents.md#ref-id1895), [Complexity](18-Platform-Engineering-in-SRE.md#ref-id2624)

  - incidents, [Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-sts_inc)-[Evolving the Learning from Incident Practices](11-Learning-from-Incidents.md#ref-id1889)
- software development

  - infrastructure design, [Infrastructure Design](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1057)
  - SRE role, [Technical Constraints and Obstacles](22-SRE-in-Diverse-Environments.md#ref-id2925)

    - working with third-party software, [Closed systems](22-SRE-in-Diverse-Environments.md#ref-stwdevsre_trdprt)-[Closed systems](22-SRE-in-Diverse-Environments.md#ref-id2926)
- software development lifecycle (see SDLC)
- software engineering, approach to operations, [A Software Engineering Approach to Operations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-sftwreng_aprops)-[A Software Engineering Approach to Operations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1005)
- software-defined connectivity, [Infrastructure Trends](03-Trends-in-Production.md#ref-id1125)
- sovereign cloud requirements, [Digital Sovereignty and Embedded Compliance](03-Trends-in-Production.md#ref-id1199)
- Spanner (globally consistent database), [Google’s Production Environment](03-Trends-in-Production.md#ref-id1169)
- Spotify, distributed reliability engagement model, [Spotify’s Distributed Reliability Engagement Model](06-Organizational-Structures-for-SRE.md#ref-spot_drem)-[Trade-offs and Lessons](06-Organizational-Structures-for-SRE.md#ref-id1402)
- SRE EDU Orientation program, [Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-id1275)

  - components, [Formal training programs](05-SRE-Hiring-Training-and-Career-Management.md#ref-sreedu_csstd)-[On-call curriculum](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1370)
- SRE engagement models, [What Is an SRE Engagement Model?](07-SRE-Engagement-Models.md#ref-sregagmod)-[What Is an SRE Engagement Model?](07-SRE-Engagement-Models.md#ref-id1447)

  - collaboration, [How SRE Collaborates with Its Partners](07-SRE-Engagement-Models.md#ref-id1535)
  - communication and collaboration, [Effective Communication and Collaboration](07-SRE-Engagement-Models.md#ref-sregagmod_cac)-[Effective Communication and Collaboration](07-SRE-Engagement-Models.md#ref-id1454)
  - consumer versus enterprise, [SRE for Consumers Versus Enterprises](07-SRE-Engagement-Models.md#ref-id1482)

    - commonalities, [Engagement Commonalities](07-SRE-Engagement-Models.md#ref-id1486)
    - differences, [Engagement Differences](07-SRE-Engagement-Models.md#ref-sit_consvent_diffs)-[System design](07-SRE-Engagement-Models.md#ref-id1493)
  - history, [The Evolution of Google SRE’s Engagement Model](07-SRE-Engagement-Models.md#ref-id1499)
  - impact, [The “What”: Impact](07-SRE-Engagement-Models.md#ref-id1462)
  - mode, [The “How”: Intent](07-SRE-Engagement-Models.md#ref-sregagmod_mod)-[The “How”: Intent](07-SRE-Engagement-Models.md#ref-id1460)
  - outcome-focused, [An Outcome-Focused Approach](07-SRE-Engagement-Models.md#ref-sit_outfoc)-[An Outcome-Focused Approach](07-SRE-Engagement-Models.md#ref-id1516)

    - Microsoft Azure example, [Case Study: The Microsoft Azure Model](07-SRE-Engagement-Models.md#ref-sit_outfoc_msaz)-[Takeaways](07-SRE-Engagement-Models.md#ref-id1524)
    - Persistent Disk SRE team example, [Case Study: Outcomes-Focused Engagements in Persistent Disk](07-SRE-Engagement-Models.md#ref-sit_outfoc_pdsre)-[Results](07-SRE-Engagement-Models.md#ref-id1521)
  - production readiness reviews, [The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-sit_prr)-[The Early Engagement Model (PRRs)](07-SRE-Engagement-Models.md#ref-id1504)

    - limitations and alternatives, [Beyond Production Readiness Reviews](07-SRE-Engagement-Models.md#ref-sit_prr_limalt)-[Beyond Production Readiness Reviews](07-SRE-Engagement-Models.md#ref-id1543)
  - purpose, [An Outcome-Focused Approach](07-SRE-Engagement-Models.md#ref-id1515)
  - roles, [Improved Understanding of Roles](07-SRE-Engagement-Models.md#ref-id1457)
  - scope, [Scoping SRE Engagements](07-SRE-Engagement-Models.md#ref-sregagmod_scp)-[Blended](07-SRE-Engagement-Models.md#ref-id1477)

    - implementation considerations, [Scoping Considerations](07-SRE-Engagement-Models.md#ref-sregagmod_scp_impcons)-[Scoping Considerations](07-SRE-Engagement-Models.md#ref-id1480)
  - shared understanding of goals, [Shared Understanding of Objectives](07-SRE-Engagement-Models.md#ref-id1450)
  - team organization considerations, [Organizing Teams](07-SRE-Engagement-Models.md#ref-id1494)
  - tiered, [A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-sit_tred)-[A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-id1511)
  - value, [The “Why”: Value](07-SRE-Engagement-Models.md#ref-sregagmod_val)-[The “Why”: Value](07-SRE-Engagement-Models.md#ref-id1464)
- SRE Software Engineering (SRE-SWE) profile, [The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1324)

  - hiring process, [The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1328)
- SRE System Engineering (SRE-SE) profile, [The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1323)

  - hiring process, [The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1327)
- SRE teams, [Within the SRE Team](02-The-Value-of-Reliability.md#ref-id1083)

  - charter example, [Mission](Appendix-C-SRE-Team-Charter-Team-Example.md#ref-id2963)
  - charter template, [Mission](Appendix-B-SRE-Team-Charter-Template.md#ref-id2961)
  - engagement with development teams, [What Is an SRE Engagement Model?](07-SRE-Engagement-Models.md#ref-sitms_engwdevtms)-[What Is an SRE Engagement Model?](07-SRE-Engagement-Models.md#ref-id1449)

    - communication and collaboration, [Effective Communication and Collaboration](07-SRE-Engagement-Models.md#ref-sitms_engwdevtms_cac)-[Effective Communication and Collaboration](07-SRE-Engagement-Models.md#ref-id1456)
    - roles, [Improved Understanding of Roles](07-SRE-Engagement-Models.md#ref-id1459)
    - shared understanding of goals, [Shared Understanding of Objectives](07-SRE-Engagement-Models.md#ref-id1452)
  - organization considerations, [Organizing Teams](07-SRE-Engagement-Models.md#ref-id1496)
  - small

    - AI tools, [Leveraging AI for help](22-SRE-in-Diverse-Environments.md#ref-id2908)
    - collaboration with coworkers, [Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-sretms_sm_colab)-[Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-id2916)
    - first steps, [The first 90 days](22-SRE-in-Diverse-Environments.md#ref-id2905)
    - playbooks, [Playbooks](22-SRE-in-Diverse-Environments.md#ref-sretms_sm_plybks)-[Playbooks](22-SRE-in-Diverse-Environments.md#ref-id2911)
    - prioritizing tasks, [Prioritization is key](22-SRE-in-Diverse-Environments.md#ref-sretms_sm_prtsk)-[Prioritization is key](22-SRE-in-Diverse-Environments.md#ref-id2902)
    - scaling challenges, [The Solo SRE: Surviving and Scaling SRE in a Startup or as Part of a New, Small Team](22-SRE-in-Diverse-Environments.md#ref-sretms_sm_scalchlng)-[The Solo SRE: Surviving and Scaling SRE in a Startup or as Part of a New, Small Team](22-SRE-in-Diverse-Environments.md#ref-id2899)
- staging environments, production scaling issues, [Staging and Test Environments](19-SRE-at-the-Tipping-Point.md#ref-id2711)
- stakeholders

  - assessing reliability during adoption, [Have the crucial conversation](04-The-Cultural-Context-of-SRE.md#ref-id1288)
  - educating when implementing SRE, [Educate your stakeholders](04-The-Cultural-Context-of-SRE.md#ref-id1285)
  - executive support, [Getting Executive Support](04-The-Cultural-Context-of-SRE.md#ref-stkhld_sre_exsup)-[Getting Executive Support](04-The-Cultural-Context-of-SRE.md#ref-id1318)
- STAMP (Systems-Theoretic Accident Model and Processes) causality model, [Engineering a Safer World](11-Learning-from-Incidents.md#ref-id1928), [STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-stampcausmod)-[STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1952)
- standardization, effect on resilience, [The Role of Uniformity](17-Designing-for-Resilience.md#ref-id2438)
- starter projects, new team members, [Project-based learning initiatives](05-SRE-Hiring-Training-and-Career-Management.md#ref-strtrproj_nwtmmem)-[Project-based learning initiatives](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1366)
- storage costs, data, [Storage costs](16-Data-Management.md#ref-id2359)
- storage systems, [Google’s Production Environment](03-Trends-in-Production.md#ref-id1173)

  - data replication configurations, [Considerations When Deciding Whether to Use Replication](16-Data-Management.md#ref-id2379)
  - features, [Data Efficiency](16-Data-Management.md#ref-strgsys_ftrs)-[Striping data across regions](16-Data-Management.md#ref-id2362)
- storage-compute separation, [Infrastructure Trends](03-Trends-in-Production.md#ref-id1124)
- STPA (System-Theoretic Process Analysis), [STPA: Forward-Looking Hazard Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-stpahaz)-[CAST: Backward-Looking Accident Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1959)

  - advantages, [Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-stpa_advant)-[Why STPA?](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2003)
  - building causal scenarios, [Step 4: Build Causal Scenarios](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1970)
  - compared to SRE methods, [Contrasting Traditional SRE Methods with STPA/CAST](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2008)
  - functional behavior model, [Step 2: Model the System](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-stpafuncbehav)-[Step 2: Model the System](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1967)
  - introducing to an organization, [Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2009)

    - cost effectiveness, [Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-stpa_intorg_cst)-[Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2010)
    - countering misconceptions, [Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-stpa_intorg_misconcpt)-[Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2012)
    - individual contributors, [Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2011)
    - principle of fail fast, [Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2014)
    - selecting system to analyze, [Introducing STPA to Your Organization](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id2013)
  - Maps data updates approval, [Applying STPA to the Maps Data Updates Approval Process](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1972)

    - incident overview, [The Google Maps Incident in Japan](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1974)
    - return on investment, [Results and return on investment](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1979)
    - STPA process description, [Applying STPA](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-stpa_gmi_procdesc)-[Step 4](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1977)
  - scoping the analysis, [Step 1: Scope the Analysis](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1960)
  - unsafe control actions, [Step 3: Identify Unsafe Control Actions](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1968)
- strategic incoherence, [Strategic Incoherence and Technical Debt](19-SRE-at-the-Tipping-Point.md#ref-id2707)
- strategic phase, organizational reliability, [Strategic](06-Organizational-Structures-for-SRE.md#ref-id1428)
- striping data, data storage, [Striping data across regions](16-Data-Management.md#ref-id2360)
- sublinear scaling, [The Value of SRE](02-The-Value-of-Reliability.md#ref-id1073), [Levels of Automation](13-Automation-and-Tooling.md#ref-id2019)
- supply planning, implementation, [Supply Planning](15-Capacity-Planning.md#ref-supln_impl)-[Supply Planning](15-Capacity-Planning.md#ref-id2264)
- surveys, assessing confidence, [Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-surv_assconf)-[Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-id1279)
- sustainability constraints, [The Trend Toward Intent-Based Coordination Systems](03-Trends-in-Production.md#ref-id1138)
- syntax testing, [Configuration tests](14-Testing.md#ref-id2136)
- system atrophy, unreliable systems, [System Atrophy over Time](02-The-Value-of-Reliability.md#ref-id1094)
- system definitions, [Representations and Controls](17-Designing-for-Resilience.md#ref-id2487)
- system design

  - analytics monitoring, [Analytics monitoring systems](09-Observability-and-Monitoring.md#ref-id1679)
  - high-availability monitoring, [High-availability monitoring systems](09-Observability-and-Monitoring.md#ref-id1677)
  - SRE engagement considerations, [System design](07-SRE-Engagement-Models.md#ref-id1492)
- system health, [Quality over Quantity](03-Trends-in-Production.md#ref-id1148)
- system properties, on-call response time, [System Properties](10-Incident-Management-and-On-Call.md#ref-id1791)
- system state

  - monitoring, [Legibility and Introspection](18-Platform-Engineering-in-SRE.md#ref-id2676)
  - remediating risk, [Remediation](18-Platform-Engineering-in-SRE.md#ref-id2682)
- system tests, types, [System tests](14-Testing.md#ref-systst_typ)-[Regression tests](14-Testing.md#ref-id2110)
- System-Theoretic Process Analysis (see STPA)
- systems theory, [STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1949), [Why Systems Theory and Safety Engineering Matters for SRE](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1993)
- systems thinking, building sociotechnical systems, [Complexity](18-Platform-Engineering-in-SRE.md#ref-id2623)
- Systems-Theoretic Accident Model and Processes (STAMP) causality model, [Engineering a Safer World](11-Learning-from-Incidents.md#ref-id1927), [STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-scausmod)-[STAMP: A Modern Causality Model for Complex Systems](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1953)
-->

## S

- 安全工程，[系统理论和安全工程对 SRE 的重要性](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1994)

  - 与 SRE 方法相对应，[传统 SRE 方法与 STPA、CAST 的对比](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2006)
- 安全 I 系统，[两种安全观](11-learning-from-incidents.md#ref-sfti) - [两种安全观](11-learning-from-incidents.md#ref-id1913)
- 安全 II 系统，[两种安全观](11-learning-from-incidents.md#ref-safii) - [两种安全观](11-learning-from-incidents.md#ref-id1914)
- SAIF （保证 AI 框架），[安全与合规](20-how-sre-supports-ai.md#ref-id2830)
- 缩放

  - 自动化，[扩大自动化规模](13-automation-and-tooling.md#ref-id2024)

    - 提供能力的例子，[示例：容量配置](13-automation-and-tooling.md#ref-scl_capproex) - [示例：容量配置](13-automation-and-tooling.md#ref-id2031)
    - 事件管理 例，[示例：事件管理](13-automation-and-tooling.md#ref-scl_capincmanex) - [示例：事件管理](13-automation-and-tooling.md#ref-id2037)
  - 客户端遥测，[扩展规模](09-observability-and-monitoring.md#ref-scl_clntel) - [扩展到整个生态系统](09-observability-and-monitoring.md#ref-id1716)
- 排程器，ML 工作量，[调度原语](20-how-sre-supports-ai.md#ref-schdlrs_mlwrklds) - [调度原语](20-how-sre-supports-ai.md#ref-id2815)
- 附表，轮值，[值班覆盖时段](10-incident-management-and-on-call.md#ref-id1789)
- 记分卡

  - [为什么很难弃用记分卡？](06-organizational-structures-for-sre.md#ref-id1437)
  - KPIs, [记分卡](06-organizational-structures-for-sre.md#ref-id1433)

    - [记分卡为何达不到预期？](06-organizational-structures-for-sre.md#ref-id1435) 风险
  - ProdEx 程序，[案例研究：Google 卓越生产计划 ProdEx](06-organizational-structures-for-sre.md#ref-id1440)
  - 使用，[如何有效使用记分卡](06-organizational-structures-for-sre.md#ref-scrcrds_use) - [案例研究：全国性零售连锁企业](06-organizational-structures-for-sre.md#ref-id1444)
- SDC （沉默的数据腐败），[校验和](16-data-management.md#ref-id2340)
- SDLC （软件开发生命周期），[软件开发生命周期](19-sre-at-the-tipping-point.md#ref-sdlc) - [软件开发生命周期](19-sre-at-the-tipping-point.md#ref-id2693)

  - AI dev （中文（简体） ）。

    - [AI 辅助开发时代的生产运维工作](19-sre-at-the-tipping-point.md#ref-id2701)
    - [变更速率](19-sre-at-the-tipping-point.md#ref-sdlc_ai_spdsd) - [变更速率](19-sre-at-the-tipping-point.md#ref-id2704)
  - 成本和速度的改进、影响，[压力与转型下的软件开发生命周期](19-sre-at-the-tipping-point.md#ref-id2697)
  - （b） 功能性要求和功能性要求，[软件开发生命周期与非功能性需求](19-sre-at-the-tipping-point.md#ref-id2694)
  - 社会互动期间，[软件开发生命周期中的社会因素](19-sre-at-the-tipping-point.md#ref-id2698)
  - SRE 参与，[贯穿服务生命周期的协作](07-sre-engagement-models.md#ref-id1538)
- SDO 性能，[实证研究揭示文化与绩效的关系](04-the-cultural-context-of-sre.md#ref-id1255) （中文（简体） ）。
- 安全 AI 框架 （SAIF ），[安全与合规](20-how-sre-supports-ai.md#ref-id2829)
- 安保

  - AI 系统挑战，[威胁与挑战](20-how-sre-supports-ai.md#ref-sec_aisyschal) - [威胁与挑战](20-how-sre-supports-ai.md#ref-id2834)
  - 客户端遥测，[客户端遥测数据采集中的隐私与安全](09-observability-and-monitoring.md#ref-id1714)
  - E2E 可观测性, [端到端可观测性的隐私与安全考虑](09-observability-and-monitoring.md#ref-sec_obsrv_ete)-[端到端可观测性的隐私与安全考虑](09-observability-and-monitoring.md#ref-id1759)
  - 风险识别考虑，[安全与隐私领域的 SRE](22-sre-in-diverse-environments.md#ref-sec_rskidcons) - [安全与隐私领域的 SRE](22-sre-in-diverse-environments.md#ref-id2948)
- 语义测试，[配置测试](14-testing.md#ref-id2137)
- 服务中断，地址，[分母未定义](08-service-level-objectives.md#ref-id1602)
- 服务等级协议 (SLA), [SLO 基础](08-service-level-objectives.md#ref-id1552)
- 服务等级指标 （见 SLI）。
- 服务等级目标 （见 SLO）。
- 服务生命周期，SRE 参与，[贯穿服务生命周期的协作](07-sre-engagement-models.md#ref-srvlfc_sre) - [贯穿服务生命周期的协作](07-sre-engagement-models.md#ref-id1541)
- 服务级阻抗测试，[为服务级测试建模](14-testing.md#ref-servlvltst) - [为服务级测试建模](14-testing.md#ref-id2158)
- 面向服务的建筑，[Google 的生产环境](03-trends-in-production.md#ref-id1176)
- 服务

  - 与到期矩阵一起评估，[评估成熟度并确定可靠性基线](04-the-cultural-context-of-sre.md#ref-id1287)
  - 自动化，[自动化的层次](13-automation-and-tooling.md#ref-id2018)
  - 故障域，[故障域](17-designing-for-resilience.md#ref-srvs_fluredoms) - [故障域](17-designing-for-resilience.md#ref-id2506)

    - 将部署对齐到，[对齐故障域](17-designing-for-resilience.md#ref-srvs_fluredoms_algndep) - [对齐故障域](17-designing-for-resilience.md#ref-id2515)
    - 类型，[故障类型与故障域](17-designing-for-resilience.md#ref-srvs_fluredoms_typs) - [故障类型与故障域](17-designing-for-resilience.md#ref-id2510)
  - 日益复杂，[复杂性、规模与风险](21-how-ai-supports-sre.md#ref-serv_complex) - [复杂性、规模与风险](21-how-ai-supports-sre.md#ref-id2840)

    - 所需能力，[为演进设计组织结构](21-how-ai-supports-sre.md#ref-serv_complex_capab)-[为演进设计组织结构](21-how-ai-supports-sre.md#ref-id2841)
  - 运行图，[从一开始就做好运维准备](04-the-cultural-context-of-sre.md#ref-id1300)
  - 选择初始 SRE 执行，[选择起点](04-the-cultural-context-of-sre.md#ref-id1286)
  - 共享状态，[共享状态](03-trends-in-production.md#ref-id1119)
  - 缩放服务，自动化工具，[示例：容量配置](13-automation-and-tooling.md#ref-serv_autolsszserv) - [示例：容量配置](13-automation-and-tooling.md#ref-id2029)
- 影子，[非正式学习方法](05-sre-hiring-training-and-career-management.md#ref-id1352) （中文（简体） ）。
- 共享状态，[共享状态](03-trends-in-production.md#ref-id1117)
- 向下移动，[从左移到下移](23-future-of-sre.md#ref-id2955)

  - 将可靠性嵌入平台，[左移与下移](18-platform-engineering-in-sre.md#ref-id2655)
- 左转，[把平台看作生态系统](18-platform-engineering-in-sre.md#ref-id2652)，[从左移到下移](23-future-of-sre.md#ref-id2954)
- Shook，John，[学习如何推动文化发展](04-the-cultural-context-of-sre.md#ref-id1271)
- 沉默数据腐败 （SDC），[校验和](16-data-management.md#ref-id2339)
- 简单的备份比智能，[智能还是简单？](16-data-management.md#ref-simpbckvsmrt) - [智能还是简单？](16-data-management.md#ref-id2403)
- 模拟，[非正式学习方法](05-sre-hiring-training-and-career-management.md#ref-id1353)
- 情况意识

  - AI 影响评估，[评估 AI 的影响](21-how-ai-supports-sre.md#ref-id2860)
  - 生产卫生等级，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1019)
  - 事件探测，[从指标到实际含义](21-how-ai-supports-sre.md#ref-sitawar_incdet) - [从指标到实际含义](21-how-ai-supports-sre.md#ref-id2856)

    - 探测器平台，[案例研究：Detectr](21-how-ai-supports-sre.md#ref-sitawar_incdet_dp) - [案例研究：Detectr](21-how-ai-supports-sre.md#ref-id2858)
  - 生产健康，[态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-sitawr_prodhlth) - [态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-id1042)
- SLA (服务等级协议), [SLO 基础](08-service-level-objectives.md#ref-id1551)
- SLI (服务等级指标), [SLO 基础](08-service-level-objectives.md#ref-id1549)

  - 定义，[可信的 SLI](08-service-level-objectives.md#ref-id1605)
  - 选择，[选择 SLI 和阈值](08-service-level-objectives.md#ref-id1561)

    - [给初学者的建议](08-service-level-objectives.md#ref-sli_sel_rec) - [给初学者的建议](08-service-level-objectives.md#ref-id1569)
  - 类型，[给初学者的建议](08-service-level-objectives.md#ref-id1567)
- SLO- 符合条件的加速器，[加速器满足 SLO 要求意味着什么](20-how-sre-supports-ai.md#ref-id2794)
- SLO-门形 部署，与固定门形部署，[从定期部署转向由 SLO 把关的部署](04-the-cultural-context-of-sre.md#ref-id1310)相对。
- SLO (服务等级目标), [SLO 基础](08-service-level-objectives.md#ref-slos)-[SLO 基础](08-service-level-objectives.md#ref-id1627)

  - 收养方面的挑战，[采用 SLO 的常见误区及应对方法](08-service-level-objectives.md#ref-slo_adptchlng) - [采用 SLO 的常见误区及应对方法](08-service-level-objectives.md#ref-id1572)

    - 克服，[采用 SLO 的常见误区及应对方法](08-service-level-objectives.md#ref-id1571)
  - AI 优化，[配套基础设施](09-observability-and-monitoring.md#ref-id1734)
  - AI 系统，[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-slo_aisys) - [AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2772)
  - 可用性 报告，故障浓度，[衡量 SLO 未达标情况的集中程度](08-service-level-objectives.md#ref-slo_avalrep_falcon) - [衡量 SLO 未达标情况的集中程度](08-service-level-objectives.md#ref-id1621)
  - 客户端，[客户侧 SLO](08-service-level-objectives.md#ref-id1594)

    - 处理未定义分母，[分母未定义](08-service-level-objectives.md#ref-slo_clsd_undenom) - [分母未定义](08-service-level-objectives.md#ref-id1603)
    - 高噪音地板考虑，[背景噪声过高](08-service-level-objectives.md#ref-slo_clsd_nfc) - [背景噪声过高](08-service-level-objectives.md#ref-id1600)
    - 仪器，[复杂的监测埋点](08-service-level-objectives.md#ref-id1596)
  - 组成战略，[组合 SLO](09-observability-and-monitoring.md#ref-slo_compstrat) - [重要的注意事项：相关性](09-observability-and-monitoring.md#ref-id1768)

    - 平行依赖关系，[并行依赖（采用对冲请求）](appendix-e-the-mathematics-of-composing-slos.md#ref-id2967)
    - 序列依赖关系，[组合 SLO 的数学原理](appendix-e-the-mathematics-of-composing-slos.md#ref-id2966)
  - 关键用户路径重点，[关键用户路径](08-service-level-objectives.md#ref-id1573)
  - 数据管理，[服务等级目标](16-data-management.md#ref-slo_datman) - [服务等级目标](16-data-management.md#ref-id2370)

    - 恢复点目标 （RPO），[恢复点目标](16-data-management.md#ref-id2371)
    - 恢复时间目标 （RTO），[恢复时间目标](16-data-management.md#ref-id2373)
    - 恢复窗口目标 （RWO），[恢复窗口目标（RWO）](16-data-management.md#ref-slo_datman_rwo) - [恢复窗口目标（RWO）](16-data-management.md#ref-id2375)
  - 定义棕色场 SRE 执行，[制定初始 SLO](04-the-cultural-context-of-sre.md#ref-id1289)
  - 定义用于绿地 SRE，[将 SLO 作为设计依据](04-the-cultural-context-of-sre.md#ref-id1295)
  - 错误预算, [错误预算：以 SLO 驱动运维](04-the-cultural-context-of-sre.md#ref-id1307)
  - 外部对内，[对外目标与内部目标](08-service-level-objectives.md#ref-id1559)
  - 隐含，[隐式 SLO](08-service-level-objectives.md#ref-slo_impimp) - [隐式 SLO](08-service-level-objectives.md#ref-id1592)
  - 标签，[SLO 分类](08-service-level-objectives.md#ref-slo_lab) - [SLO 分类](08-service-level-objectives.md#ref-id1618)
  - SRE 执行，[设计满足 SLO 的系统](04-the-cultural-context-of-sre.md#ref-id1296)
  - ML 良好产出，[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2765)
  - 模式服务工作量，[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-slos_modsrvwrklds)-[AI 系统的服务等级目标](20-how-sre-supports-ai.md#ref-id2774)
  - 每名客户，[每个客户的 SLO](08-service-level-objectives.md#ref-slo_percust) - [每个客户的 SLO](08-service-level-objectives.md#ref-id1577)

    - 福利，[为什么要衡量单个客户体验到的可靠性](08-service-level-objectives.md#ref-slo_percustben)
    - 实施，[如何为单个客户实施 SLO](08-service-level-objectives.md#ref-slo_percustimp) - [SLO 阈值与错误预算消耗速率](08-service-level-objectives.md#ref-id1583)
    - 运行，[将单个客户的 SLO 用于日常运维](08-service-level-objectives.md#ref-id1585)
  - [态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-id1039)
  - [功能承诺与可靠性保证](04-the-cultural-context-of-sre.md#ref-id1312)
  - 选择目标百分比，[为什么不设为 100%？](08-service-level-objectives.md#ref-slo_trgtprcnt) - [为什么不设为 100%？](08-service-level-objectives.md#ref-id1570)
  - SLI 选择，[选择 SLI 和阈值](08-service-level-objectives.md#ref-id1560)

    - [给初学者的建议](08-service-level-objectives.md#ref-slo_sli_recom) - [给初学者的建议](08-service-level-objectives.md#ref-id1568)
  - SRE 参与，[贯穿服务生命周期的协作](07-sre-engagement-models.md#ref-id1539)
  - SRE 参与考虑，[SLO 与错误预算](07-sre-engagement-models.md#ref-slo_consengcons) - [SLO 与错误预算](07-sre-engagement-models.md#ref-id1487)
  - （a） 系统健康，[重质不重量](03-trends-in-production.md#ref-id1147)
  - 工具与支持，[SLO 工具与支持机制](08-service-level-objectives.md#ref-slo_tolsup) - [SLO 工具与支持机制](08-service-level-objectives.md#ref-id1606)

    - 自动 告警 配置，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-slo_tolsup_aac) - [基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1613)
  - 弱点，[SLO 模型的局限](08-service-level-objectives.md#ref-slo_wknss) - [SLO 模型的局限](08-service-level-objectives.md#ref-id1625)
- Sloss，Ben Treynor，[步骤 1：界定分析范围](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1963)
- 慢烧 告警，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-sba) - [基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1609)
- 小型组织，SRE 做法，[初创组织与小型组织](02-the-value-of-reliability.md#ref-smlorgs_sreprct)-[设计评审](02-the-value-of-reliability.md#ref-id1097)
- 小队

  - AI 工具，[借助 AI 获得帮助](22-sre-in-diverse-environments.md#ref-id2906)
  - 与同事的合作，[提高个人工作效率](22-sre-in-diverse-environments.md#ref-sre_smtm_cloab) - [提高个人工作效率](22-sre-in-diverse-environments.md#ref-id2914)
  - 游戏本，[操作手册](22-sre-in-diverse-environments.md#ref-sre_smtm_plybks) - [操作手册](22-sre-in-diverse-environments.md#ref-id2909)
  - 排列任务的优先次序，[关键在于确定优先级](22-sre-in-diverse-environments.md#ref-sre_smtm_prtsk) - [关键在于确定优先级](22-sre-in-diverse-environments.md#ref-id2900)
  - 缩放挑战，[独自承担 SRE 工作：在初创公司或新成立的小团队中立足并扩大规模](22-sre-in-diverse-environments.md#ref-sre_smtm_chal) - [独自承担 SRE 工作：在初创公司或新成立的小团队中立足并扩大规模](22-sre-in-diverse-environments.md#ref-id2897)
- 小队，第一步，[最初的 90 天](22-sre-in-diverse-environments.md#ref-id2903)
- 智能广告选择系统，[SRE 如何支持 AI](20-how-sre-supports-ai.md#ref-id2729)
- 智能备份比简单，[智能还是简单？](16-data-management.md#ref-smrtvsimp) - [智能还是简单？](16-data-management.md#ref-id2402)
- 烟雾测试，[冒烟测试](14-testing.md#ref-id2107)
- 与备份相比的快照，[快照与备份](16-data-management.md#ref-snpsts_vbckups) - [快照与备份](16-data-management.md#ref-id2390)
- 社会技术 基金会，生产健康，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-soctech_prodhlth) - [社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1035)
- 社会技术 系统，[安全科学领域的理论研究](11-learning-from-incidents.md#ref-id1895)，[复杂性](18-platform-engineering-in-sre.md#ref-id2624)

  - 事故，[改进从事件中学习的实践](11-learning-from-incidents.md#ref-sts_inc) - [改进从事件中学习的实践](11-learning-from-incidents.md#ref-id1889)
- 软件开发

  - 基础设施设计，[基础设施设计](01-introduction-modeling-what-we-do-and-why.md#ref-id1057)
  - SRE 角色，[技术限制与障碍](22-sre-in-diverse-environments.md#ref-id2925)

    - 与第三方软件合作，[封闭系统](22-sre-in-diverse-environments.md#ref-stwdevsre_trdprt) - [封闭系统](22-sre-in-diverse-environments.md#ref-id2926)
- 软件开发生命周期（见 SDLC）
- 软件工程，操作方法，[用软件工程方法解决运维问题](01-introduction-modeling-what-we-do-and-why.md#ref-sftwreng_aprops) - [用软件工程方法解决运维问题](01-introduction-modeling-what-we-do-and-why.md#ref-id1005)
- 软件定义的连接，[基础设施的发展趋势](03-trends-in-production.md#ref-id1125)
- 主权云要求，[数字主权与内嵌式合规](03-trends-in-production.md#ref-id1199)
- Spanner（全球一致的数据库），[Google 的生产环境](03-trends-in-production.md#ref-id1169)
- 分散、分布式可靠性接触模式，[Spotify 的分布式可靠性协作模式](06-organizational-structures-for-sre.md#ref-spot_drem) - [权衡与经验](06-organizational-structures-for-sre.md#ref-id1402)
- SRE EDU 定向程序，[通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-id1275)

  - 组件，[正式培训计划](05-sre-hiring-training-and-career-management.md#ref-sreedu_csstd) - [值班培训课程](05-sre-hiring-training-and-career-management.md#ref-id1370)
- SRE 交战模式，[什么是 SRE 协作模式？](07-sre-engagement-models.md#ref-sregagmod) - [什么是 SRE 协作模式？](07-sre-engagement-models.md#ref-id1447)

  - 协作，[SRE 如何与合作方协作](07-sre-engagement-models.md#ref-id1535)
  - 交流与合作，[有效沟通与协作](07-sre-engagement-models.md#ref-sregagmod_cac) - [有效沟通与协作](07-sre-engagement-models.md#ref-id1454)
  - 消费者对企业，[面向消费者和企业的 SRE 有何不同](07-sre-engagement-models.md#ref-id1482)

    - 共性，[协作的共同点](07-sre-engagement-models.md#ref-id1486)
    - 差异，[协作的差异](07-sre-engagement-models.md#ref-sit_consvent_diffs) - [系统设计](07-sre-engagement-models.md#ref-id1493)
  - 历史，[Google SRE 协作模式的演变](07-sre-engagement-models.md#ref-id1499)
  - 撞击，[做什么：影响](07-sre-engagement-models.md#ref-id1462)
  - 模式，[如何做：意图](07-sre-engagement-models.md#ref-sregagmod_mod) - [如何做：意图](07-sre-engagement-models.md#ref-id1460)
  - 注重结果，[以结果为导向的方法](07-sre-engagement-models.md#ref-sit_outfoc) - [以结果为导向的方法](07-sre-engagement-models.md#ref-id1516)

    - 微软 Azure 实例，[案例研究：Microsoft Azure 模式](07-sre-engagement-models.md#ref-sit_outfoc_msaz) - [要点](07-sre-engagement-models.md#ref-id1524)
    - Persistent Disk SRE 团队实例，[案例研究：Persistent Disk 以结果为导向的协作](07-sre-engagement-models.md#ref-sit_outfoc_pdsre) - [成果](07-sre-engagement-models.md#ref-id1521)
  - 生产就绪评审，[早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-sit_prr) - [早期协作模式（生产就绪评审）](07-sre-engagement-models.md#ref-id1504)

    - [超越生产就绪评审](07-sre-engagement-models.md#ref-sit_prr_limalt) - [超越生产就绪评审](07-sre-engagement-models.md#ref-id1543)
  - 目的，[以结果为导向的方法](07-sre-engagement-models.md#ref-id1515)
  - 角色，[加深对角色的理解](07-sre-engagement-models.md#ref-id1457)
  - 范围，[界定 SRE 的协作范围](07-sre-engagement-models.md#ref-sregagmod_scp) - [混合型](07-sre-engagement-models.md#ref-id1477)

    - 执行方面的考虑，[界定范围时的注意事项](07-sre-engagement-models.md#ref-sregagmod_scp_impcons)-[界定范围时的注意事项](07-sre-engagement-models.md#ref-id1480)
  - （b）对目标的共同理解，[对目标达成共识](07-sre-engagement-models.md#ref-id1450)
  - 团队组织考虑，[团队组织方式](07-sre-engagement-models.md#ref-id1494)
  - 分级，[分层协作模式](07-sre-engagement-models.md#ref-sit_tred) - [分层协作模式](07-sre-engagement-models.md#ref-id1511)
  - 值，[为何做：价值](07-sre-engagement-models.md#ref-sregagmod_val) - [为何做：价值](07-sre-engagement-models.md#ref-id1464)
- SRE 软件工程 （SRE-SWE） 剖面图，[招聘流程](05-sre-hiring-training-and-career-management.md#ref-id1324)

  - 聘用程序，[招聘流程](05-sre-hiring-training-and-career-management.md#ref-id1328)
- SRE 系统工程 （SRE-SE） 剖面，[招聘流程](05-sre-hiring-training-and-career-management.md#ref-id1323)

  - 聘用程序，[招聘流程](05-sre-hiring-training-and-career-management.md#ref-id1327)
- SRE 团队，[对 SRE 团队自身的价值](02-the-value-of-reliability.md#ref-id1083)

  - 章程实例，[使命](appendix-c-sre-team-charter-team-example.md#ref-id2963)
  - 包机模板，[使命](appendix-b-sre-team-charter-template.md#ref-id2961)
  - 与发展团队合作，[什么是 SRE 协作模式？](07-sre-engagement-models.md#ref-sitms_engwdevtms) - [什么是 SRE 协作模式？](07-sre-engagement-models.md#ref-id1449)

    - 交流与合作，[有效沟通与协作](07-sre-engagement-models.md#ref-sitms_engwdevtms_cac) - [有效沟通与协作](07-sre-engagement-models.md#ref-id1456)
    - 角色，[加深对角色的理解](07-sre-engagement-models.md#ref-id1459)
    - （b）对目标的共同理解，[对目标达成共识](07-sre-engagement-models.md#ref-id1452)
  - 组织考虑，[团队组织方式](07-sre-engagement-models.md#ref-id1496)
  - 小数

    - AI 工具，[借助 AI 获得帮助](22-sre-in-diverse-environments.md#ref-id2908)
    - 与同事的合作，[提高个人工作效率](22-sre-in-diverse-environments.md#ref-sretms_sm_colab) - [提高个人工作效率](22-sre-in-diverse-environments.md#ref-id2916)
    - 第一步，[最初的 90 天](22-sre-in-diverse-environments.md#ref-id2905)
    - 游戏本，[操作手册](22-sre-in-diverse-environments.md#ref-sretms_sm_plybks) - [操作手册](22-sre-in-diverse-environments.md#ref-id2911)
    - 排列任务的优先次序，[关键在于确定优先级](22-sre-in-diverse-environments.md#ref-sretms_sm_prtsk) - [关键在于确定优先级](22-sre-in-diverse-environments.md#ref-id2902)
    - 缩放挑战，[独自承担 SRE 工作：在初创公司或新成立的小团队中立足并扩大规模](22-sre-in-diverse-environments.md#ref-sretms_sm_scalchlng) - [独自承担 SRE 工作：在初创公司或新成立的小团队中立足并扩大规模](22-sre-in-diverse-environments.md#ref-id2899)
- 中转环境，生产规模问题，[预发布环境与测试环境](19-sre-at-the-tipping-point.md#ref-id2711)
- 利益相关方

  - [开展关键对话](04-the-cultural-context-of-sre.md#ref-id1288)
  - 实施时的教育 SRE，[向利益相关方普及相关知识](04-the-cultural-context-of-sre.md#ref-id1285)
  - 行政支助，[争取高管支持](04-the-cultural-context-of-sre.md#ref-stkhld_sre_exsup) - [争取高管支持](04-the-cultural-context-of-sre.md#ref-id1318)
- STAMP （系统-理论事故模型和过程）因果模型，[用工程方法构建更安全的世界](11-learning-from-incidents.md#ref-id1928)，[STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-stampcausmod) - [STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1952)
- 标准化，对韧性，[统一性的作用](17-designing-for-resilience.md#ref-id2438)的影响
- 启动项目，新的团队成员，[基于项目的学习计划](05-sre-hiring-training-and-career-management.md#ref-strtrproj_nwtmmem) - [基于项目的学习计划](05-sre-hiring-training-and-career-management.md#ref-id1366)
- 存储成本，数据，[存储成本](16-data-management.md#ref-id2359)
- 储存系统，[Google 的生产环境](03-trends-in-production.md#ref-id1173)

  - 数据复制配置，[决定是否使用复制时的考虑因素](16-data-management.md#ref-id2379)
  - 特性，[数据效率](16-data-management.md#ref-strgsys_ftrs) - [跨区域数据条带化](16-data-management.md#ref-id2362)
- 存储计算分离，[基础设施的发展趋势](03-trends-in-production.md#ref-id1124)
- STPA （系统-理论过程分析），[STPA：前瞻性危害分析](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-stpahaz) - [CAST：回顾性事故分析](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1959)

  - 优点，[为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-stpa_advant) - [为什么选择 STPA？](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2003)
  - 构建因果假设，[步骤 4：构建因果场景](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1970)
  - 与 SRE 方法相对应，[传统 SRE 方法与 STPA、CAST 的对比](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2008)
  - 功能行为模型，[步骤 2：建立系统模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-stpafuncbehav) - [步骤 2：建立系统模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1967)
  - （b） 介绍一个组织，[在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2009)

    - 成本效益，[在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-stpa_intorg_cst) - [在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2010)
    - 消除误解，[在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-stpa_intorg_misconcpt)-[在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2012)
    - 个人贡献者，[在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2011)
    - 失败迅速的原则，[在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2014)
    - 选择分析系统，[在组织中引入 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id2013)
  - 地图数据更新批准，[将 STPA 用于地图数据更新审批流程](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1972)

    - 事件综述，[Google 地图在日本发生的事件](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1974)
    - 投资回报，[成果与投资回报率](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1979)
    - STPA 工艺描述，[应用 STPA](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-stpa_gmi_procdesc) - [步骤 4](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1977)
  - 范围分析，[步骤 1：界定分析范围](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1960)
  - 不安全的控制动作，[步骤 3：识别不安全的控制行为](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1968)
- （b） 战略不连贯，[战略不一致与技术债务](19-sre-at-the-tipping-point.md#ref-id2707)
- 战略阶段、组织可靠性、[战略阶段](06-organizational-structures-for-sre.md#ref-id1428)
- 条纹数据，数据存储，[跨区域数据条带化](16-data-management.md#ref-id2360)
- 子线性缩放，[SRE 的价值](02-the-value-of-reliability.md#ref-id1073)，[自动化的层次](13-automation-and-tooling.md#ref-id2019)
- 供应规划、实施[供给规划](15-capacity-planning.md#ref-supln_impl) - [供给规划](15-capacity-planning.md#ref-id2264)
- 评估信心，[通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-surv_assconf) - [通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-id1279)
- 可持续性限制，[向基于意图的协调系统演进](03-trends-in-production.md#ref-id1138)
- 语法测试，[配置测试](14-testing.md#ref-id2136)
- 系统萎缩，不可靠的系统，[系统随时间退化](02-the-value-of-reliability.md#ref-id1094)
- 系统定义，[表示方式与控制措施](17-designing-for-resilience.md#ref-id2487)
- 系统设计

  - 分析监控，[分析型监控系统](09-observability-and-monitoring.md#ref-id1679)
  - 高可用性监控，[高可用性监控系统](09-observability-and-monitoring.md#ref-id1677)
  - SRE 参与方面的考虑，[系统设计](07-sre-engagement-models.md#ref-id1492)
- （a） 系统健康，[重质不重量](03-trends-in-production.md#ref-id1148)
- 系统属性，值班 响应时间，[系统特性](10-incident-management-and-on-call.md#ref-id1791)
- 系统状态

  - 监控，[可理解性与自省能力](18-platform-engineering-in-sre.md#ref-id2676)
  - 补救风险，[补救措施](18-platform-engineering-in-sre.md#ref-id2682)
- 系统测试，类型，[系统测试](14-testing.md#ref-systst_typ) - [回归测试](14-testing.md#ref-id2110)
- 系统理论过程分析（见 STPA）
- 系统理论，[STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1949)，[系统理论和安全工程对 SRE 的重要性](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1993)
- 系统思维，建筑 社会技术系统，[复杂性](18-platform-engineering-in-sre.md#ref-id2623)
- 系统-理论事故模型和过程（STAMP）因果模型，[用工程方法构建更安全的世界](11-learning-from-incidents.md#ref-id1927)，[STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-scausmod)-[STAMP：适用于复杂系统的现代因果模型](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1953)

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
## T

- taxonomy, SLOs, [SLO Taxonomy](08-Service-Level-Objectives.md#ref-tax_slo)-[SLO Taxonomy](08-Service-Level-Objectives.md#ref-id1619)
- teams

  - charter documents, [Team Design](06-Organizational-Structures-for-SRE.md#ref-id1403)
  - effects of automation on team composition, [Team Implications](13-Automation-and-Tooling.md#ref-id2092)
  - on-call duties, [On-Call Considerations](06-Organizational-Structures-for-SRE.md#ref-id1411)
  - organization considerations, [Organizing Teams](07-SRE-Engagement-Models.md#ref-id1495)
  - reorganization risks, [Making SRE Transformation Work](06-Organizational-Structures-for-SRE.md#ref-id1400)
  - responsibilities for resilience, [The Role of Teams](17-Designing-for-Resilience.md#ref-id2445)
  - roles, [Team Roles](06-Organizational-Structures-for-SRE.md#ref-id1406)
  - small

    - AI tools, [Leveraging AI for help](22-SRE-in-Diverse-Environments.md#ref-id2907)
    - collaboration with coworkers, [Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-tms_sml_cloab)-[Scaling yourself](22-SRE-in-Diverse-Environments.md#ref-id2915)
    - first steps, [The first 90 days](22-SRE-in-Diverse-Environments.md#ref-id2904)
    - playbooks, [Playbooks](22-SRE-in-Diverse-Environments.md#ref-tms_sml_plybks)-[Playbooks](22-SRE-in-Diverse-Environments.md#ref-id2910)
    - prioritizing tasks, [Prioritization is key](22-SRE-in-Diverse-Environments.md#ref-tms_sml_prtsk)-[Prioritization is key](22-SRE-in-Diverse-Environments.md#ref-id2901)
    - scaling challenges, [The Solo SRE: Surviving and Scaling SRE in a Startup or as Part of a New, Small Team](22-SRE-in-Diverse-Environments.md#ref-tms_sml_scclchlng)-[The Solo SRE: Surviving and Scaling SRE in a Startup or as Part of a New, Small Team](22-SRE-in-Diverse-Environments.md#ref-id2898)
  - specific training, [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-tms_spcftrn)-[Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1363)
  - SRE engagement models, [What Is an SRE Engagement Model?](07-SRE-Engagement-Models.md#ref-id1446)
  - SRE-internal collaboration, [SRE-Internal Collaboration](06-Organizational-Structures-for-SRE.md#ref-tms_sreintcolab)-[SRE-Internal Collaboration](06-Organizational-Structures-for-SRE.md#ref-id1422)
  - weekly meetings, [Product Development](06-Organizational-Structures-for-SRE.md#ref-tms_wkmtgs)-[Product Development](06-Organizational-Structures-for-SRE.md#ref-id1418)
- tech leads, [Team Roles](06-Organizational-Structures-for-SRE.md#ref-id1408)
- tech talks, [Within the broader SRE organization](04-The-Cultural-Context-of-SRE.md#ref-id1229)
- technical debt, [Preface](00-08-Preface.md#ref-id996)

  - cumulative effect of, [System Atrophy over Time](02-The-Value-of-Reliability.md#ref-id1096)
  - strategic incoherence, [Strategic Incoherence and Technical Debt](19-SRE-at-the-Tipping-Point.md#ref-id2708)
- technical program managers (TPMs), [Team Roles](06-Organizational-Structures-for-SRE.md#ref-id1409)
- telemetry-focused monitoring, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1630)
- Temporal Logic of Actions (TLA), [Using Formal Methods](14-Testing.md#ref-id2201)
- test data, data security considerations, [Test data](16-Data-Management.md#ref-id2354)
- test environments, production scaling issues, [Staging and Test Environments](19-SRE-at-the-Tipping-Point.md#ref-id2712)
- testing

  - agentic, [Agentic Testing](14-Testing.md#ref-tstg_agntc)

    - agentic tool use level, [Agentic tool use (level 3)](14-Testing.md#ref-tstg_agntc_agntol)-[Agentic tool use (level 3)](14-Testing.md#ref-id2243)
    - code generator level, [Agents generating code, data, content, etc. (level 2)](14-Testing.md#ref-tstg_agntc_cdgen)-[Agents generating code, data, content, etc. (level 2)](14-Testing.md#ref-id2239)
    - software authoring level, [“Classic” software authoring (level 1)](14-Testing.md#ref-tstg_agntc_sftath)-[“Classic” software authoring (level 1)](14-Testing.md#ref-id2237)
  - best practices, [Test infrastructure and best practices](14-Testing.md#ref-id2126)
  - canary tests, [Canaries](14-Testing.md#ref-tsts_canars)-[Canary analysis](14-Testing.md#ref-id2148)
  - client-focused change supervision, [Client-Focused Change Supervision](14-Testing.md#ref-id2161)

    - benefits, [Benefits Realized by Google](14-Testing.md#ref-id2177)
    - challenges, [Challenges with This Approach](14-Testing.md#ref-id2175)
    - implementation, [The simple approach](14-Testing.md#ref-id2166)
    - metrics discoverability, [Using This Data](14-Testing.md#ref-id2172)
    - rollout example, [An Example Rollout](14-Testing.md#ref-tst_cfcs_roex)-[An Example Rollout](14-Testing.md#ref-id2163)
    - tracking through multiple hops, [Handling multiple hops](14-Testing.md#ref-id2169)
  - configuration considerations, [Configuration basics](14-Testing.md#ref-tst_configcons)-[Configuration basics](14-Testing.md#ref-id2132)
  - configuration tests, [Configuration tests](14-Testing.md#ref-id2134)
  - Dickerson's hierarchy of service reliability, [What Do SREs Do?](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1013)
  - DiRT (Disaster Resilience Testing), [Introduction to DiRT](14-Testing.md#ref-tstng_dirt)-[Introduction to DiRT](14-Testing.md#ref-id2156)
  - environment for, [Testing Basics](14-Testing.md#ref-tstng_env)-[Testing Basics](14-Testing.md#ref-id2100)
  - fault injection, [Fault Injection Testing](14-Testing.md#ref-id2179)

    - infrastructure testing, [Testing Infrastructure](14-Testing.md#ref-id2188)
    - service dependencies, [Testing Dependencies](14-Testing.md#ref-id2192)
    - test design, [Getting Started with Fault Injection Testing](14-Testing.md#ref-tst_fltinj_desgn)-[Getting Started with Fault Injection Testing](14-Testing.md#ref-id2186)
    - usefulness, [Why Fault Injection?](14-Testing.md#ref-id2183)
  - formal methods, [Formal Methods](14-Testing.md#ref-id2198)

    - at Google, [Use of Formal Methods at Google](14-Testing.md#ref-tst_fmthd_google)-[Agentic tool use (level 3)](14-Testing.md#ref-id2241)
    - TLA+, [Using Formal Methods](14-Testing.md#ref-tst_frmthd)-[Using Formal Methods](14-Testing.md#ref-id2204)
  - infrastructure, [Test infrastructure and best practices](14-Testing.md#ref-id2124)
  - large-scale fault-tolerance scenarios, [Modeling Large-Scale Outages](14-Testing.md#ref-id2196)

    - formal testing methods, [Using Formal Methods](14-Testing.md#ref-tst_lsfts_frmthd)-[Using Formal Methods](14-Testing.md#ref-id2206)
  - models, hierarchy of tests, [Models of Testing](14-Testing.md#ref-tst_mod_hiertst)-[Models of Testing](14-Testing.md#ref-id2102)
  - oracle problem, [Formal methods for testing](14-Testing.md#ref-id2219)
  - overcoming resistance, [Testing for Emergency Rollouts](14-Testing.md#ref-tsts_ovrcmgrst)-[Testing for Emergency Rollouts](14-Testing.md#ref-id2151)
  - prioritization considerations, [What to prioritize](14-Testing.md#ref-tst_prior)-[What to prioritize](14-Testing.md#ref-id2140)
  - regression test suite, [Testing by exception](14-Testing.md#ref-id2141)
  - restores, [Restore Testing](16-Data-Management.md#ref-tst_rest)-[Restore Testing](16-Data-Management.md#ref-id2405), [Decide How You Will Perform Restore Testing](16-Data-Management.md#ref-id2418)
  - service-level resilience, [Modeling service-level tests](14-Testing.md#ref-tstng_servlvlresil)-[Modeling service-level tests](14-Testing.md#ref-id2159)
  - test types, [Testing Basics](14-Testing.md#ref-id2097)
  - traditional role, [Testing](14-Testing.md#ref-id2095)
  - traditional, limitations, [Limits of Traditional Testing](14-Testing.md#ref-id2181)
- testing in production (TiP), [Testing Basics](14-Testing.md#ref-id2098)
- tests

  - creating from monitoring alerts, [Monitoring pre-production](14-Testing.md#ref-id2143)
  - types, [Test Types Defined](14-Testing.md#ref-tsts_typs)-[Other kinds of tests](14-Testing.md#ref-id2117)
- theorem proving verifiers, [Theorem proving](14-Testing.md#ref-tpv)-[Theorem proving](14-Testing.md#ref-id2214)

  - compared to model checking, [Comparing the Two Approaches](14-Testing.md#ref-id2216)
- thresholds, SLIs, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1562)

  - latency, [Recommendations for Beginners](08-Service-Level-Objectives.md#ref-id1565)
- tiered SRE engagement model, [A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-tired)-[A Tiered Engagement Model](07-SRE-Engagement-Models.md#ref-id1512)
- time to detect (TTD), [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1650)
- time to mitigation (TTM), [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1648)
- time to resolve (TTR), [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1653)
- time-series data, observability, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1636)
- TiP (testing in production), [Testing Basics](14-Testing.md#ref-id2099)
- TLA (Temporal Logic of Actions), [Using Formal Methods](14-Testing.md#ref-id2202)
- TLA+, [Using Formal Methods](14-Testing.md#ref-tlapls)-[Using Formal Methods](14-Testing.md#ref-id2207)
- TLC model checker, [Using Formal Methods](14-Testing.md#ref-id2203)
- toil, [Situational Awareness](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1040), [Why SRE Is Right for Google](02-The-Value-of-Reliability.md#ref-id1071), [Toil](13-Automation-and-Tooling.md#ref-toiltwo)-[Toil](13-Automation-and-Tooling.md#ref-id2065)

  - AI considerations, [AI for Toil Reduction](09-Observability-and-Monitoring.md#ref-id1777)
  - applying human judgment, [Toiling to apply human judgment](13-Automation-and-Tooling.md#ref-id2085)
  - audits, [Autonomy and authority to prevent incidents](22-SRE-in-Diverse-Environments.md#ref-id2922)
  - closing product gaps, [Toiling to close product gaps](13-Automation-and-Tooling.md#ref-id2086)
  - cost, [Why Toil Is a Problem](13-Automation-and-Tooling.md#ref-id2066)
  - elimination of, [Eliminating Toil](21-How-AI-Supports-SRE.md#ref-toil_elim)-[Eliminating Toil](21-How-AI-Supports-SRE.md#ref-id2879)
  - identifying true toil, [When to Toil](13-Automation-and-Tooling.md#ref-id2079)
  - incident mitigation, [Toiling to mitigate](13-Automation-and-Tooling.md#ref-id2080)
  - increased in unreliable systems, [Increased Toil](02-The-Value-of-Reliability.md#ref-id1089)
  - as learning exercise, [Toiling to learn](13-Automation-and-Tooling.md#ref-id2083)
  - limiting production access, [Toiling to limit production access](13-Automation-and-Tooling.md#ref-id2088)
  - measuring, [Measuring Toil and Defining Success](13-Automation-and-Tooling.md#ref-id2067)

    - operational workload, [Measuring Operational Workload](13-Automation-and-Tooling.md#ref-id2069)
  - reduction strategies, [Effective Strategies for Addressing Toil](13-Automation-and-Tooling.md#ref-id2073)

    - identifying problems, [Recognize the real problem](13-Automation-and-Tooling.md#ref-id2076)
    - issue identification, [Identify issues early](13-Automation-and-Tooling.md#ref-id2074)
    - lessons learned, [What doesn’t work: Lessons and cautionary tales](13-Automation-and-Tooling.md#ref-toil_redstrat_leslrn)-[What doesn’t work: Lessons and cautionary tales](13-Automation-and-Tooling.md#ref-id2078)
    - long-term goals, [Set realistic long-term goals](13-Automation-and-Tooling.md#ref-id2077)
    - rewarding improvements, [Reward improvements](13-Automation-and-Tooling.md#ref-id2075)
  - scaling, [Toiling that scales with the system](13-Automation-and-Tooling.md#ref-id2087)
  - successful reduction, [What Success Looks Like](13-Automation-and-Tooling.md#ref-id2072)
- tokens, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2739)
- tool management, [Managing Tooling](04-The-Cultural-Context-of-SRE.md#ref-tolman)-[Managing Tooling](04-The-Cultural-Context-of-SRE.md#ref-id1319)
- tools

  - developing, curating the process, [Curating Solutions](18-Platform-Engineering-in-SRE.md#ref-tols_dev_cuat)-[Curating Solutions](18-Platform-Engineering-in-SRE.md#ref-id2609)
  - observability, standardization considerations, [To Standardize or Not to Standardize](09-Observability-and-Monitoring.md#ref-tol_obsrv_stndcons)-[To Standardize or Not to Standardize](09-Observability-and-Monitoring.md#ref-id1686)
  - sizing services, [Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-tols_szserv)-[Example: Capacity Provisioning](13-Automation-and-Tooling.md#ref-id2028)
  - SLOs, [SLO Tooling and Support Mechanisms](08-Service-Level-Objectives.md#ref-tol_slo)-[SLO Tooling and Support Mechanisms](08-Service-Level-Objectives.md#ref-id1607)

    - automatic alert configuration, [Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-tol_slo_aac)-[Automatic Alert Configurations on SLOs](08-Service-Level-Objectives.md#ref-id1614)
  - TLA+, [Using Formal Methods](14-Testing.md#ref-tol_tlaplus)-[Using Formal Methods](14-Testing.md#ref-id2208)
- tools-focused SRE team, engagement scope, [Tools](07-SRE-Engagement-Models.md#ref-id1474)
- TPMs (technical program managers), [Team Roles](06-Organizational-Structures-for-SRE.md#ref-id1410)
- traces, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1639)
- Traffic Director, automation, [Coevolution of Distributed Systems and Automation at Scale](13-Automation-and-Tooling.md#ref-trficdir_auto)-[Coevolution of Distributed Systems and Automation at Scale](13-Automation-and-Tooling.md#ref-id2062)
- traffic management, [Traffic Management and Tagging](15-Capacity-Planning.md#ref-trafman)-[Traffic Management and Tagging](15-Capacity-Planning.md#ref-id2269)

  - overload management, [Overload Management](17-Designing-for-Resilience.md#ref-trafman_ovrldman)-[Overload Management](17-Designing-for-Resilience.md#ref-id2525)
  - overload mitigation strategies, [Criticality and load shedding](15-Capacity-Planning.md#ref-trafman_ovrldmitstrat)-[Criticality and load shedding](15-Capacity-Planning.md#ref-id2280)

    - demand shaping, [Crumple zones](15-Capacity-Planning.md#ref-trafman_ovrldmitstrat_dmnd)-[Crumple zones](15-Capacity-Planning.md#ref-id2282)
  - reclaiming stranded capacity, [Reclaiming Stranded Capacity](15-Capacity-Planning.md#ref-trafman_reclmstrnd)-[Reclaiming Stranded Capacity](15-Capacity-Planning.md#ref-id2304)
- traffic tagging, [Traffic Management and Tagging](15-Capacity-Planning.md#ref-traftag)-[Traffic Management and Tagging](15-Capacity-Planning.md#ref-id2271)
- training, [How Learning Drives Culture](04-The-Cultural-Context-of-SRE.md#ref-id1272)

  - applying SRE principles, [Training Program Operations](05-SRE-Hiring-Training-and-Career-Management.md#ref-train_sreprinc)-[Training Program Operations](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1378)
  - continuous education, [Continuous education](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1371)
  - designing training content, [Designing Effective Training Content](05-SRE-Hiring-Training-and-Career-Management.md#ref-trn_cont)-[Designing Effective Training Content](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1377)
  - effect on organizational culture, [Tailoring Training to Different Audiences](04-The-Cultural-Context-of-SRE.md#ref-trn_eftorgclt)-[Tailoring Training to Different Audiences](04-The-Cultural-Context-of-SRE.md#ref-id1284)
  - impact on confidence, [Benchmarking Culture Through Confidence](04-The-Cultural-Context-of-SRE.md#ref-id1277)
  - incident management, [Training and Development](10-Incident-Management-and-On-Call.md#ref-id1834)
  - individual growth, [Learning as a Vehicle for Individual Growth](05-SRE-Hiring-Training-and-Career-Management.md#ref-trn_indgrwth)-[Managing your individual learning journey](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1379)
  - investment ROI calculation, [Calculating the ROI of Training Investment](Appendix-A-Calculating-the-ROI-of-Training-Investment.md#ref-id2960)
  - managers, [Manager training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1373)
  - methods, [Training options by org size](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1342)
  - model creation, [Core ML Concepts](20-How-SRE-Supports-AI.md#ref-id2733)
  - models, [Model Creation](20-How-SRE-Supports-AI.md#ref-trn_mod)-[Model Creation](20-How-SRE-Supports-AI.md#ref-id2760)
  - project-based initiatives, [Project-based learning initiatives](05-SRE-Hiring-Training-and-Career-Management.md#ref-trnng_projbsd)-[Project-based learning initiatives](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1368)
  - SREs, [Training SREs](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1338)

    - approaches, [Types of SRE training](05-SRE-Hiring-Training-and-Career-Management.md#ref-trn_sres_aprch)
    - importance of investing in training, [The case for investment in training](05-SRE-Hiring-Training-and-Career-Management.md#ref-trn_sres)-[The case for investment in training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1340)
    - organization size considerations, [Training options by org size](05-SRE-Hiring-Training-and-Career-Management.md#ref-trn_sres_orgszcons)-[Training options by org size](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1345)
    - target audience, [Identifying your target audiences and their training needs](05-SRE-Hiring-Training-and-Career-Management.md#ref-trn_sres_trgtaud)-[Identifying your target audiences and their training needs](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1348)
  - team-specific, [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-trnng_tmspc)-[Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1364)
- training sessions, [Within a team](04-The-Cultural-Context-of-SRE.md#ref-id1225)
- Treynor Curve, [The Hiring Process](05-SRE-Hiring-Training-and-Career-Management.md#ref-treycrv_skls)
- Tricorder, [Analysis of C++ code via Tricorder, Clang-Tidy, and Clang Static Analyzer](14-Testing.md#ref-id2230)
- troubleshooting

  - shared state, [Shared State](03-Trends-in-Production.md#ref-id1118)
  - traditional monitoring issues, [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-trbsht_tradmon)-[Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1629)
- trust, [Sociotechnical Foundations](01-Introduction-Modeling-What-We-Do-and-Why.md#ref-id1033), [Trust](04-The-Cultural-Context-of-SRE.md#ref-trst)-[Trust](04-The-Cultural-Context-of-SRE.md#ref-id1245)
- TTD (time to detect), [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1651)
- TTM (time to mitigation), [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1649)
- TTR (time to resolve), [Observability and Monitoring](09-Observability-and-Monitoring.md#ref-id1654)
-->

## T

- 分类学，SLO，[SLO 分类](08-service-level-objectives.md#ref-tax_slo) - [SLO 分类](08-service-level-objectives.md#ref-id1619)
- 团队

  - 包机文件，[团队设计](06-organizational-structures-for-sre.md#ref-id1403)
  - 自动化对团队组成的影响，[对团队的影响](13-automation-and-tooling.md#ref-id2092)
  - 值班 职责，[值班注意事项](06-organizational-structures-for-sre.md#ref-id1411)
  - 组织考虑，[团队组织方式](07-sre-engagement-models.md#ref-id1495)
  - 重组风险，[如何成功推进 SRE 转型](06-organizational-structures-for-sre.md#ref-id1400)
  - 韧性，[团队的作用](17-designing-for-resilience.md#ref-id2445)的责任
  - 角色，[团队角色](06-organizational-structures-for-sre.md#ref-id1406)
  - 小数

    - AI 工具，[借助 AI 获得帮助](22-sre-in-diverse-environments.md#ref-id2907)
    - 与同事的合作，[提高个人工作效率](22-sre-in-diverse-environments.md#ref-tms_sml_cloab) - [提高个人工作效率](22-sre-in-diverse-environments.md#ref-id2915)
    - 第一步，[最初的 90 天](22-sre-in-diverse-environments.md#ref-id2904)
    - 游戏本，[操作手册](22-sre-in-diverse-environments.md#ref-tms_sml_plybks) - [操作手册](22-sre-in-diverse-environments.md#ref-id2910)
    - 排列任务的优先次序，[关键在于确定优先级](22-sre-in-diverse-environments.md#ref-tms_sml_prtsk) - [关键在于确定优先级](22-sre-in-diverse-environments.md#ref-id2901)
    - 缩放挑战，[独自承担 SRE 工作：在初创公司或新成立的小团队中立足并扩大规模](22-sre-in-diverse-environments.md#ref-tms_sml_scclchlng) - [独自承担 SRE 工作：在初创公司或新成立的小团队中立足并扩大规模](22-sre-in-diverse-environments.md#ref-id2898)
  - 具体培训，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-tms_spcftrn)-[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1363)
  - SRE 交战模式，[什么是 SRE 协作模式？](07-sre-engagement-models.md#ref-id1446)
  - SRE- 内部协作，[SRE 内部协作](06-organizational-structures-for-sre.md#ref-tms_sreintcolab) - [SRE 内部协作](06-organizational-structures-for-sre.md#ref-id1422)
  - 每周会议，[产品开发](06-organizational-structures-for-sre.md#ref-tms_wkmtgs) - [产品开发](06-organizational-structures-for-sre.md#ref-id1418)
- 技术线索，[团队角色](06-organizational-structures-for-sre.md#ref-id1408)
- 技术会谈，[整个 SRE 组织内部](04-the-cultural-context-of-sre.md#ref-id1229)
- 技术债务, [前言](00-08-preface.md#ref-id996)

  - 累积效应，[系统随时间退化](02-the-value-of-reliability.md#ref-id1096)
  - （b） 战略不连贯，[战略不一致与技术债务](19-sre-at-the-tipping-point.md#ref-id2708)
- 技术程序管理员 （TPMs），[团队角色](06-organizational-structures-for-sre.md#ref-id1409)
- 以遥测为重点的监控，[可观测性与监控](09-observability-and-monitoring.md#ref-id1630)
- 行动时间逻辑（TLA），[使用形式化方法](14-testing.md#ref-id2201)
- 测试数据，数据安全考虑，[测试数据](16-data-management.md#ref-id2354)
- （a）试验环境，生产规模问题，[预发布环境与测试环境](19-sre-at-the-tipping-point.md#ref-id2712)
- 测试

  - 智能体，[智能体测试](14-testing.md#ref-tstg_agntc)

    - 智能体工具使用级别，[智能体使用工具（第 3 级）](14-testing.md#ref-tstg_agntc_agntol) - [智能体使用工具（第 3 级）](14-testing.md#ref-id2243)
    - 代码生成器级别，[智能体生成代码、数据和内容等（第 2 级）](14-testing.md#ref-tstg_agntc_cdgen) - [智能体生成代码、数据和内容等（第 2 级）](14-testing.md#ref-id2239)
    - 软件编写级别，[传统软件编写方式（第 1 级）](14-testing.md#ref-tstg_agntc_sftath) - [传统软件编写方式（第 1 级）](14-testing.md#ref-id2237)
  - 最佳做法，[测试基础设施与最佳实践](14-testing.md#ref-id2126)
  - 金丝雀测试，[金丝雀测试](14-testing.md#ref-tsts_canars) - [金丝雀分析](14-testing.md#ref-id2148)
  - 以客户为重点的变革监督，[以客户端为中心的变更监管](14-testing.md#ref-id2161)

    - 福利，[Google 获得的收益](14-testing.md#ref-id2177)
    - 挑战，[这种方法面临的挑战](14-testing.md#ref-id2175)
    - 执行，[简单方法](14-testing.md#ref-id2166)
    - 测量可发现性，[使用这些数据](14-testing.md#ref-id2172)
    - 推出实例，[发布示例](14-testing.md#ref-tst_cfcs_roex) - [发布示例](14-testing.md#ref-id2163)
    - 通过多跳跟踪，[处理多跳请求](14-testing.md#ref-id2169)
  - 配置考虑，[配置基础](14-testing.md#ref-tst_configcons) - [配置基础](14-testing.md#ref-id2132)
  - 配置测试，[配置测试](14-testing.md#ref-id2134)
  - 迪克森的等级服务可靠性，[SRE 的工作是什么？](01-introduction-modeling-what-we-do-and-why.md#ref-id1013)
  - DIRT （灾难 韧性 测试），[DiRT 简介](14-testing.md#ref-tstng_dirt) - [DiRT 简介](14-testing.md#ref-id2156)
  - 环境，[测试基础](14-testing.md#ref-tstng_env) - [测试基础](14-testing.md#ref-id2100)
  - 错注，[故障注入测试](14-testing.md#ref-id2179)

    - 基础设施测试，[测试基础设施](14-testing.md#ref-id2188)
    - 服务依赖，[测试依赖项](14-testing.md#ref-id2192)
    - 试验设计，[故障注入测试入门](14-testing.md#ref-tst_fltinj_desgn) - [故障注入测试入门](14-testing.md#ref-id2186)
    - 有用，[为什么要注入故障？](14-testing.md#ref-id2183)
  - 形式化方法，[形式化方法](14-testing.md#ref-id2198)

    - 载于 Google，[Google 对形式化方法的应用](14-testing.md#ref-tst_fmthd_google)-[智能体使用工具（第 3 级）](14-testing.md#ref-id2241)
    - TLA+, [使用形式化方法](14-testing.md#ref-tst_frmthd)-[使用形式化方法](14-testing.md#ref-id2204)
  - 基础设施，[测试基础设施与最佳实践](14-testing.md#ref-id2124)
  - （a）大规模过失容忍设想，[模拟大规模服务中断](14-testing.md#ref-id2196)

    - 正式测试方法，[使用形式化方法](14-testing.md#ref-tst_lsfts_frmthd) - [使用形式化方法](14-testing.md#ref-id2206)
  - 模型，测试的层次，[测试模型](14-testing.md#ref-tst_mod_hiertst) - [测试模型](14-testing.md#ref-id2102)
  - 甲骨文问题，[用于测试的形式化方法](14-testing.md#ref-id2219)
  - 克服阻力，[紧急发布测试](14-testing.md#ref-tsts_ovrcmgrst) - [紧急发布测试](14-testing.md#ref-id2151)
  - 优先顺序考虑，[优先考虑哪些事项](14-testing.md#ref-tst_prior) - [优先考虑哪些事项](14-testing.md#ref-id2140)
  - 回归测试套件，[按例外情况测试](14-testing.md#ref-id2141)
  - 恢复，[恢复测试](16-data-management.md#ref-tst_rest) - [恢复测试](16-data-management.md#ref-id2405)，[确定恢复测试的执行方式](16-data-management.md#ref-id2418)
  - 服务级别 韧性，[为服务级测试建模](14-testing.md#ref-tstng_servlvlresil) - [为服务级测试建模](14-testing.md#ref-id2159)
  - 测试类型，[测试基础](14-testing.md#ref-id2097)
  - 传统角色，[测试](14-testing.md#ref-id2095)
  - 传统、限制，[传统测试的局限](14-testing.md#ref-id2181)
- （iP）[测试基础](14-testing.md#ref-id2098)
- 测试

  - 从监视器创建 告警，[监控预生产环境](14-testing.md#ref-id2143)
  - 类型，[测试类型的定义](14-testing.md#ref-tsts_typs) - [其他类型的测试](14-testing.md#ref-id2117)
- 检验验证人证明定理，[定理证明](14-testing.md#ref-tpv) - [定理证明](14-testing.md#ref-id2214)

  - 与模型检查相比，[两种方法的比较](14-testing.md#ref-id2216)
- 阈值，SLI，[给初学者的建议](08-service-level-objectives.md#ref-id1562)

  - 延迟, [给初学者的建议](08-service-level-objectives.md#ref-id1565)
- 一级 SRE 协作模式，[分层协作模式](07-sre-engagement-models.md#ref-tired) - [分层协作模式](07-sre-engagement-models.md#ref-id1512)
- 探测时间（TTD），[可观测性与监控](09-observability-and-monitoring.md#ref-id1650)
- 缓解时间（TTM），[可观测性与监控](09-observability-and-monitoring.md#ref-id1648)
- 解决时间（TTR），[可观测性与监控](09-observability-and-monitoring.md#ref-id1653)
- 时间序列数据，可观测性，[可观测性与监控](09-observability-and-monitoring.md#ref-id1636)
- TiP（在生产中测试），[测试基础](14-testing.md#ref-id2099)
- TLA （行动时的逻辑），[使用形式化方法](14-testing.md#ref-id2202)
- TLA+, [使用形式化方法](14-testing.md#ref-tlapls)-[使用形式化方法](14-testing.md#ref-id2207)
- TLC 型号检查器，[使用形式化方法](14-testing.md#ref-id2203)
- 琐务, [态势感知](01-introduction-modeling-what-we-do-and-why.md#ref-id1040), [为什么 SRE 适合 Google](02-the-value-of-reliability.md#ref-id1071), [琐务](13-automation-and-tooling.md#ref-toiltwo)-[琐务](13-automation-and-tooling.md#ref-id2065)

  - AI 考虑，[用 AI 减少琐务](09-observability-and-monitoring.md#ref-id1777)
  - 应用人类判断，[需要人工判断的琐务](13-automation-and-tooling.md#ref-id2085)
  - 审计，[预防事件所需的自主权与权限](22-sre-in-diverse-environments.md#ref-id2922)
  - 缩小产品差距，[为了弥补产品缺陷而处理琐务](13-automation-and-tooling.md#ref-id2086)
  - 成本，[为什么琐务是个问题](13-automation-and-tooling.md#ref-id2066)
  - 消除，[消除琐务](21-how-ai-supports-sre.md#ref-toil_elim) - [消除琐务](21-how-ai-supports-sre.md#ref-id2879)
  - 识别真实 琐务，[何时值得处理琐务](13-automation-and-tooling.md#ref-id2079)
  - 事件缓解，[为了缓解影响而处理琐务](13-automation-and-tooling.md#ref-id2080)
  - 增加的不可靠的系统，[琐务增加](02-the-value-of-reliability.md#ref-id1089)
  - 作为学习练习，[为了学习而处理琐务](13-automation-and-tooling.md#ref-id2083)
  - 限制生产准入，[为了限制生产环境访问而产生的琐务](13-automation-and-tooling.md#ref-id2088)
  - 测量，[衡量琐务并定义成功标准](13-automation-and-tooling.md#ref-id2067)

    - 业务工作量，[衡量运维工作量](13-automation-and-tooling.md#ref-id2069)
  - 削减战略，[有效应对琐务的策略](13-automation-and-tooling.md#ref-id2073)

    - 查明问题，[认清真正的问题](13-automation-and-tooling.md#ref-id2076)
    - 问题识别，[尽早发现问题](13-automation-and-tooling.md#ref-id2074)
    - 经验教训，[哪些做法行不通：经验与警示](13-automation-and-tooling.md#ref-toil_redstrat_leslrn) - [哪些做法行不通：经验与警示](13-automation-and-tooling.md#ref-id2078)
    - 长期目标，[设定切实可行的长期目标](13-automation-and-tooling.md#ref-id2077)
    - 奖励改进，[奖励改进](13-automation-and-tooling.md#ref-id2075)
  - 缩放，[随系统规模增长的琐务](13-automation-and-tooling.md#ref-id2087)
  - 成功减少，[成功的标志](13-automation-and-tooling.md#ref-id2072)
- 符号，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2739)
- 工具管理，[管理工具](04-the-cultural-context-of-sre.md#ref-tolman) - [管理工具](04-the-cultural-context-of-sre.md#ref-id1319)
- 工具

  - 制定、管理进程，[筛选解决方案](18-platform-engineering-in-sre.md#ref-tols_dev_cuat) - [筛选解决方案](18-platform-engineering-in-sre.md#ref-id2609)
  - 可观测性，标准化考虑，[是否应该标准化](09-observability-and-monitoring.md#ref-tol_obsrv_stndcons) - [是否应该标准化](09-observability-and-monitoring.md#ref-id1686)
  - 规模化服务，[示例：容量配置](13-automation-and-tooling.md#ref-tols_szserv) - [示例：容量配置](13-automation-and-tooling.md#ref-id2028)
  - SLO, [SLO 工具与支持机制](08-service-level-objectives.md#ref-tol_slo)-[SLO 工具与支持机制](08-service-level-objectives.md#ref-id1607)

    - 自动 告警 配置，[基于 SLO 自动配置告警](08-service-level-objectives.md#ref-tol_slo_aac) - [基于 SLO 自动配置告警](08-service-level-objectives.md#ref-id1614)
  - TLA+, [使用形式化方法](14-testing.md#ref-tol_tlaplus)-[使用形式化方法](14-testing.md#ref-id2208)
- SRE 团队、参与范围，[工具型](07-sre-engagement-models.md#ref-id1474)
- TPMs （技术程序管理员），[团队角色](06-organizational-structures-for-sre.md#ref-id1410)
- 痕迹，[可观测性与监控](09-observability-and-monitoring.md#ref-id1639)
- 交通主任，自动化，[大规模分布式系统与自动化的协同演进](13-automation-and-tooling.md#ref-trficdir_auto) - [大规模分布式系统与自动化的协同演进](13-automation-and-tooling.md#ref-id2062)
- 交通管理，[流量管理与标记](15-capacity-planning.md#ref-trafman) - [流量管理与标记](15-capacity-planning.md#ref-id2269)

  - 超载管理，[过载管理](17-designing-for-resilience.md#ref-trafman_ovrldman) - [过载管理](17-designing-for-resilience.md#ref-id2525)
  - 超载缓解战略，[关键程度与负载卸载](15-capacity-planning.md#ref-trafman_ovrldmitstrat) - [关键程度与负载卸载](15-capacity-planning.md#ref-id2280)

    - 需求塑造，[缓冲区](15-capacity-planning.md#ref-trafman_ovrldmitstrat_dmnd) - [缓冲区](15-capacity-planning.md#ref-id2282)
  - 回收被困能力，[回收闲置容量](15-capacity-planning.md#ref-trafman_reclmstrnd) - [回收闲置容量](15-capacity-planning.md#ref-id2304)
- 交通标记，[流量管理与标记](15-capacity-planning.md#ref-traftag) - [流量管理与标记](15-capacity-planning.md#ref-id2271)
- 培训，[学习如何推动文化发展](04-the-cultural-context-of-sre.md#ref-id1272)

  - 适用 SRE 原则，[培训项目的运作](05-sre-hiring-training-and-career-management.md#ref-train_sreprinc)-[培训项目的运作](05-sre-hiring-training-and-career-management.md#ref-id1378)
  - 继续教育，[持续教育](05-sre-hiring-training-and-career-management.md#ref-id1371)
  - 设计培训内容，[设计有效的培训内容](05-sre-hiring-training-and-career-management.md#ref-trn_cont) - [设计有效的培训内容](05-sre-hiring-training-and-career-management.md#ref-id1377)
  - [为不同受众定制培训](04-the-cultural-context-of-sre.md#ref-trn_eftorgclt) - [为不同受众定制培训](04-the-cultural-context-of-sre.md#ref-id1284)
  - （b） 影响信心，[通过信心评估文化水平](04-the-cultural-context-of-sre.md#ref-id1277)
  - 事件管理, [培训与发展](10-incident-management-and-on-call.md#ref-id1834)
  - 个人成长，[通过学习促进个人成长](05-sre-hiring-training-and-career-management.md#ref-trn_indgrwth) - [管理自己的学习进程](05-sre-hiring-training-and-career-management.md#ref-id1379)
  - 投资 ROI 计算，[计算培训的投资回报率](appendix-a-calculating-the-roi-of-training-investment.md#ref-id2960)
  - 管理人员，[管理者培训](05-sre-hiring-training-and-career-management.md#ref-id1373)
  - [不同规模组织的培训选择](05-sre-hiring-training-and-career-management.md#ref-id1342) 方法
  - 模型创建，[机器学习的核心概念](20-how-sre-supports-ai.md#ref-id2733)
  - 型号，[模型创建](20-how-sre-supports-ai.md#ref-trn_mod) - [模型创建](20-how-sre-supports-ai.md#ref-id2760)
  - 以项目为基础的举措，[基于项目的学习计划](05-sre-hiring-training-and-career-management.md#ref-trnng_projbsd) - [基于项目的学习计划](05-sre-hiring-training-and-career-management.md#ref-id1368)
  - SRE, [培训 SRE](05-sre-hiring-training-and-career-management.md#ref-id1338)

    - 方法，[SRE 培训的类型](05-sre-hiring-training-and-career-management.md#ref-trn_sres_aprch)
    - 投资培训的重要性，[为什么值得投资培训](05-sre-hiring-training-and-career-management.md#ref-trn_sres)-[为什么值得投资培训](05-sre-hiring-training-and-career-management.md#ref-id1340)
    - （b） 组织规模方面的考虑，[不同规模组织的培训选择](05-sre-hiring-training-and-career-management.md#ref-trn_sres_orgszcons) - [不同规模组织的培训选择](05-sre-hiring-training-and-career-management.md#ref-id1345)
    - 目标受众，[明确培训对象及其需求](05-sre-hiring-training-and-career-management.md#ref-trn_sres_trgtaud) - [明确培训对象及其需求](05-sre-hiring-training-and-career-management.md#ref-id1348)
  - 团队特异性，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-trnng_tmspc) - [针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1364)
- 培训班，[团队内部](04-the-cultural-context-of-sre.md#ref-id1225)
- Treynor 曲线，[招聘流程](05-sre-hiring-training-and-career-management.md#ref-treycrv_skls)
- tricorder，[通过 Tricorder、Clang-Tidy 和 Clang 静态分析器分析 C++ 代码](14-testing.md#ref-id2230) （中文（简体） ）。
- 排除故障

  - 共享状态，[共享状态](03-trends-in-production.md#ref-id1118)
  - 传统监控问题，[可观测性与监控](09-observability-and-monitoring.md#ref-trbsht_tradmon) - [可观测性与监控](09-observability-and-monitoring.md#ref-id1629)
- 信托，[社会技术基础](01-introduction-modeling-what-we-do-and-why.md#ref-id1033)，[信任](04-the-cultural-context-of-sre.md#ref-trst) - [信任](04-the-cultural-context-of-sre.md#ref-id1245)
- TTD （检测时间），[可观测性与监控](09-observability-and-monitoring.md#ref-id1651)
- TTM （时间至缓解），[可观测性与监控](09-observability-and-monitoring.md#ref-id1649)
- TTR （解决时间），[可观测性与监控](09-observability-and-monitoring.md#ref-id1654)

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## U

- UCAs (unsafe control actions), hazard analysis, [Step 3: Identify Unsafe Control Actions](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md#ref-id1969)
- unactionable alerts, measuring, [Measuring Operational Workload](13-Automation-and-Tooling.md#ref-id2070)
- unit tests, [Unit tests](14-Testing.md#ref-id2105)
- unplanned inorganic capacity demand, [Demand Forecasting](15-Capacity-Planning.md#ref-id2253)
- user interface (UI), automated systems, [User Interface](13-Automation-and-Tooling.md#ref-id2089)
- user-focused culture, [Outside SRE](04-The-Cultural-Context-of-SRE.md#ref-id1230)
- utilization (efficiency metric), [Capacity Efficiency](15-Capacity-Planning.md#ref-id2286)
-->

## U

- UCAs （不安全控制行动），危害分析，[步骤 3：识别不安全的控制行为](12-safety-engineering-for-sre-with-stpa-and-cast.md#ref-id1969)
- 不可诉 告警，计量，[衡量运维工作量](13-automation-and-tooling.md#ref-id2070)
- 单位测试，[单元测试](14-testing.md#ref-id2105)
- （b） 计划外无机容量需求，[需求预测](15-capacity-planning.md#ref-id2253)
- 用户界面 （UI），自动化系统，[用户界面](13-automation-and-tooling.md#ref-id2089)
- 以用户为重点的文化，[SRE 组织以外](04-the-cultural-context-of-sre.md#ref-id1230)
- （效率衡量标准），[容量效率](15-capacity-planning.md#ref-id2286)

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
## V

- value of SRE, [The Value of SRE](02-The-Value-of-Reliability.md#ref-sre_val)-[Within the SRE Team](02-The-Value-of-Reliability.md#ref-id1082)
- verification

  - custom hardware design, [Formal verification in hardware design](14-Testing.md#ref-id2226)
  - data integrity, [Application-level verification](16-Data-Management.md#ref-verfi_datint)-[Application-level verification](16-Data-Management.md#ref-id2348)
- verifiers, [Model checking](14-Testing.md#ref-id2209)

  - (see also testing)
  - Clang Static Analyzer, [Analysis of C++ code via Tricorder, Clang-Tidy, and Clang Static Analyzer](14-Testing.md#ref-id2235)
  - Clang-Tidy, [Analysis of C++ code via Tricorder, Clang-Tidy, and Clang Static Analyzer](14-Testing.md#ref-id2233)
  - Fiat Cryptography, [Fiat Cryptography and BoringSSL](14-Testing.md#ref-id2227)
  - model checking, [Model checking](14-Testing.md#ref-id2210)
  - model checking compared to theorem proving, [Comparing the Two Approaches](14-Testing.md#ref-id2215)
  - theorem proving, [Theorem proving](14-Testing.md#ref-ver_tp)-[Theorem proving](14-Testing.md#ref-id2213)
  - Tricorder, [Analysis of C++ code via Tricorder, Clang-Tidy, and Clang Static Analyzer](14-Testing.md#ref-id2231)
  - verifying network switches, P4-Bar, [Verifying behavior of network switches using P4-BAR](14-Testing.md#ref-id2223)
- versioned configuration, [Configuration basics](14-Testing.md#ref-id2130)
- versioning, rapid code change issues, [Versioning](19-SRE-at-the-Tipping-Point.md#ref-id2710)
- vertical view of ecosystem risks, [The Role of Teams](17-Designing-for-Resilience.md#ref-id2446)
- virtual machines (VMs), [Infrastructure Trends](03-Trends-in-Production.md#ref-id1121)
- visionary phase, organizational reliability, [Visionary](06-Organizational-Structures-for-SRE.md#ref-visnph_orgrel)-[Visionary](06-Organizational-Structures-for-SRE.md#ref-id1432)
- VMs (virtual machines), [Infrastructure Trends](03-Trends-in-Production.md#ref-id1120)
- VOIS framework (configuration principles), [Configuration basics](14-Testing.md#ref-id2129)
-->

## V

- 值为 SRE，[SRE 的价值](02-the-value-of-reliability.md#ref-sre_val) - [对 SRE 团队自身的价值](02-the-value-of-reliability.md#ref-id1082)
- 核查

  - 定制硬件设计，[硬件设计中的形式化验证](14-testing.md#ref-id2226)
  - 数据完整性，[应用层验证](16-data-management.md#ref-verfi_datint) - [应用层验证](16-data-management.md#ref-id2348)
- 核查者，[模型检查](14-testing.md#ref-id2209)

  - （另见测试）
  - Clang 静态分析器，[通过 Tricorder、Clang-Tidy 和 Clang 静态分析器分析 C++ 代码](14-testing.md#ref-id2235)
  - 克朗蒂迪，[通过 Tricorder、Clang-Tidy 和 Clang 静态分析器分析 C++ 代码](14-testing.md#ref-id2233)
  - 菲亚特密码学，[Fiat Cryptography 与 BoringSSL](14-testing.md#ref-id2227)
  - 型号检查，[模型检查](14-testing.md#ref-id2210)
  - 模型检查与定理比较证明，[两种方法的比较](14-testing.md#ref-id2215)
  - 定理证明，[定理证明](14-testing.md#ref-ver_tp) - [定理证明](14-testing.md#ref-id2213)
  - tricorder，[通过 Tricorder、Clang-Tidy 和 Clang 静态分析器分析 C++ 代码](14-testing.md#ref-id2231) （中文（简体） ）。
  - 校验网络交换器，P4- 栏，[使用 P4-BAR 验证网络交换机行为](14-testing.md#ref-id2223)
- 版本配置，[配置基础](14-testing.md#ref-id2130)
- 版本，快速代码更改问题，[版本管理](19-sre-at-the-tipping-point.md#ref-id2710)
- 生态系统风险的纵向观点，[团队的作用](17-designing-for-resilience.md#ref-id2446)
- 虚拟机 （VMs），[基础设施的发展趋势](03-trends-in-production.md#ref-id1121)
- 远景阶段，组织可靠性，[前瞻阶段](06-organizational-structures-for-sre.md#ref-visnph_orgrel) - [前瞻阶段](06-organizational-structures-for-sre.md#ref-id1432)
- VMs （虚拟机），[基础设施的发展趋势](03-trends-in-production.md#ref-id1120)
- VOIS 框架（配置原则），[配置基础](14-testing.md#ref-id2129)

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
## W

- The Walt Disney Company, outcome-focused engagement model example, [Disney Global SRE: Embedding Reliability Across the Magic](07-SRE-Engagement-Models.md#ref-wdc_outfocex)-[The Results](07-SRE-Engagement-Models.md#ref-id1531)
- Waymo, [SRE Managing Real-World Safety: An Example with Waymo](22-SRE-in-Diverse-Environments.md#ref-id2936)
- Waze, telemetry solutions case study, [Case Study: Waze Telemetry over Time](09-Observability-and-Monitoring.md#ref-id1693)
- Westrum, Ron, [Westrum’s Typology of Organizational Culture](04-The-Cultural-Context-of-SRE.md#ref-id1262)
- Westrum’s typology of organizational culture, [Westrum’s Typology of Organizational Culture](04-The-Cultural-Context-of-SRE.md#ref-typorgcult)-[Westrum’s Typology of Organizational Culture](04-The-Cultural-Context-of-SRE.md#ref-id1268)
- Wheel of Misfortune, [Within a team](04-The-Cultural-Context-of-SRE.md#ref-id1226)

  - incident response training, [Training and Development](10-Incident-Management-and-On-Call.md#ref-id1836)
  - skill erosion mitigation, [Skill Erosion](19-SRE-at-the-Tipping-Point.md#ref-id2718)
- whiteboard talks, [Training options by org size](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1343), [Team and service-specific training](05-SRE-Hiring-Training-and-Career-Management.md#ref-id1361)
- Whittaker, James A., [Getting Started with Testing](14-Testing.md#ref-id2121)
- Wilson’s confidence interval, [A Statistical Approach for Error Rates](Appendix-G-Modern-Observability-Statistics-and-ML.md#ref-id2972)
- Winters, Titus, [Getting Started with Testing](14-Testing.md#ref-id2119)
- Wright, Hyrum, [Implicit SLOs](08-Service-Level-Objectives.md#ref-id1588), [Getting Started with Testing](14-Testing.md#ref-id2118)
-->

## W

- 华特迪士尼公司，注重成果的接触模式实例，[迪士尼全球 SRE：让可靠性融入每一处体验](07-sre-engagement-models.md#ref-wdc_outfocex) - [取得的成果](07-sre-engagement-models.md#ref-id1531)
- 韦莫，[利用 SRE 管理现实世界的安全问题：以 Waymo 为例](22-sre-in-diverse-environments.md#ref-id2936)
- Waze，遥测解决方案案例研究，[案例研究：Waze 遥测的演进](09-observability-and-monitoring.md#ref-id1693)
- Westrum，Ron，[Westrum 的组织文化分类](04-the-cultural-context-of-sre.md#ref-id1262)
- 韦斯特鲁姆的组织文化类型，[Westrum 的组织文化分类](04-the-cultural-context-of-sre.md#ref-typorgcult) - [Westrum 的组织文化分类](04-the-cultural-context-of-sre.md#ref-id1268)
- 灾难之轮 [团队内部](04-the-cultural-context-of-sre.md#ref-id1226)

  - 事件响应 培训，[培训与发展](10-incident-management-and-on-call.md#ref-id1836)
  - 技能侵蚀减缓，[技能退化](19-sre-at-the-tipping-point.md#ref-id2718)
- 白板谈，[不同规模组织的培训选择](05-sre-hiring-training-and-career-management.md#ref-id1343)，[针对团队和服务的培训](05-sre-hiring-training-and-career-management.md#ref-id1361)
- Whittaker，James A.，[测试入门](14-testing.md#ref-id2121)
- Wilson 的信心间隔，[用统计方法分析错误率](appendix-g-modern-observability-statistics-and-ml.md#ref-id2972)
- Winters，Titus，[测试入门](14-testing.md#ref-id2119)
- Wright，Hyrum，[隐式 SLO](08-service-level-objectives.md#ref-id1588)，[测试入门](14-testing.md#ref-id2118) （英语）。

<!-- English original
---

[← Previous](Appendix-G-Modern-Observability-Statistics-and-ML.md) · [Contents](00-00-Contents.md) · [Next →](Back-Matter-02-About-the-Editors.md)
-->
