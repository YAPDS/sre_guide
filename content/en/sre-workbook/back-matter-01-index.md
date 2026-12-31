{
  "title": "Index",
  "heading": "Index",
  "weight": 36,
  "translationKey": "sre-workbook/back-matter-01-index",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ix01.html",
  "previous": "appendix-c-results-of-postmortem-analysis",
  "following": "back-matter-02-about-the-editors"
}

<a id="ref-idm140087951355568"></a>

<a id="sec-1"></a>

## A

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

<a id="sec-2"></a>

## B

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

<a id="sec-3"></a>

## C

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

<a id="sec-4"></a>

## D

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

<a id="sec-5"></a>

## E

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

<a id="sec-6"></a>

## F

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

<a id="sec-7"></a>

## G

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

<a id="sec-8"></a>

## H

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

<a id="sec-9"></a>

## I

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

<a id="sec-10"></a>

## J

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

<a id="sec-11"></a>

## K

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

<a id="sec-12"></a>

## L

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

<a id="sec-13"></a>

## M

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

<a id="sec-14"></a>

## N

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

<a id="sec-15"></a>

## O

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

<a id="sec-16"></a>

## P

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

<a id="sec-17"></a>

## Q

- quality of service (QoS)

  - agreement on definition at Evernote, [Introduction of SLOs: A Journey in Progress](03-slo-engineering-case-studies.md#ref-idm140087958494752)
  - maintaining while increasing feature velocity, [Evernote’s SLO Story](03-slo-engineering-case-studies.md#ref-idm140087958551040)
- quality SLI, [A Worked Example](02-implementing-slos.md#ref-idm140087958956032)
- QueryMap (AdWords example), [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954834992)

  - scaling, calculations for

    - in multidatacenter design, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954726400)
- QueryStore (AdWords example), [LogJoiner](12-introducing-non-abstract-large-system-design.md#ref-idm140087954844976)

  - scaling, calculations for, [Calculations](12-introducing-non-abstract-large-system-design.md#ref-idm140087954816448)

<a id="sec-18"></a>

## R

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

<a id="sec-19"></a>

## S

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

<a id="sec-20"></a>

## T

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

<a id="sec-21"></a>

## U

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

<a id="sec-22"></a>

## V

- VALET (SLOs at Home Depot), [VALET](03-slo-engineering-case-studies.md#ref-idm140087958362000)
- versioning, using with configurations, [Ownership and Change Tracking](14-configuration-design-and-best-practices.md#ref-idm140087953796720), [Versioning](15-configuration-specifics.md#ref-idm140087953488704)
- virtual machines run by cloud provider, availability of, [Breaking Down the SLO Wall Between Customer and Cloud Provider](03-slo-engineering-case-studies.md#ref-idm140087958469952)
- visualizations, [Dashboards and Reports](02-implementing-slos.md#ref-idm140087958757440)

  - (see also dashboards)
  - for data processing pipeline, [Pipeline maturity matrix](13-data-processing-pipelines.md#ref-idm140087954263968)
- volume (traffic), [The SLO Culture Project](03-slo-engineering-case-studies.md#ref-idm140087958407904)

  - (see also traffic volume metrics)
  - in Home Depot VALET SLOs, [VALET](03-slo-engineering-case-studies.md#ref-idm140087958357136)

<a id="sec-23"></a>

## W

- Waze, scaling, change management case study, [Background](21-organizational-change-management-in-sre.md#ref-ix_Wazecs)-[Lessons Learned](21-organizational-change-management-in-sre.md#ref-idm140087951635808)
- wisdom of production, [Work to Minimize Toil](01-how-sre-relates-to-devops.md#ref-idm140087959267456)
- work overload, [Identifying and Recovering from Overload](17-identifying-and-recovering-from-overload.md#ref-idm140087953053824)

  - (see also overload, identifying and recovering from)
- workloads

  - distributing between geographically split SRE teams, [Parity: Distributing Work Between Offices and Avoiding a “Night Shift”](20-sre-team-lifecycles.md#ref-idm140087951923536)
  - SRE teams having complete self-determination of, [Performing](20-sre-team-lifecycles.md#ref-idm140087952034272)
  - SRE teams regulating, [Your First SRE Team](20-sre-team-lifecycles.md#ref-idm140087952182848)
  - workload coverage, [Be Thoughtful and Disciplined](19-sre-reaching-beyond-your-walls.md#ref-idm140087952293920)

<a id="sec-24"></a>

## X

- x20 filesystem, [What We Decided to Do](06-eliminating-toil.md#ref-idm140087957132272)

<a id="sec-25"></a>

## Y

- YAML, [Generating Config in Specific Formats](15-configuration-specifics.md#ref-idm140087953638240)

  - configs written in, JSON and, [Integrating the Configuration Language](15-configuration-specifics.md#ref-idm140087953577312)
  - JSON object encoded as YAML streams in Kubernetes, [What Kubernetes Provides](15-configuration-specifics.md#ref-idm140087953600160)
