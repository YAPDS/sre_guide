{
  "title": "第四部分　基础设施设计",
  "heading": "第四部分　基础设施设计",
  "weight": 23,
  "translationKey": "sre-2e/13-00-part-iv-infrastructure-design",
  "original": false,
  "math": false,
  "previous": "12-safety-engineering-for-sre-with-stpa-and-cast",
  "following": "13-automation-and-tooling"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/23)

<!-- English original
# Part IV. Infrastructure Design
-->


<!-- English original
<a id="ref-partiv"></a>
-->

<a id="ref-partiv"></a>

<!-- English original
This section explores how SREs build and maintain the foundational environments in which services operate. Rather than treating infrastructure as a static set of resources, SRE applies a software engineering mindset to design environments that are inherently robust, scalable, and efficient.
-->

本节探讨 SRE 如何建立和维护服务运作的基础环境。SRE 与其将基础设施视为一组静态资源，不如采用软件工程 思维来设计自然而然的坚固、可扩展和高效的环境。

<!-- English original
We begin with [Chapter 13, “Automation and Tooling”](13-Automation-and-Tooling.md#ref-ch13). A core tenet of SRE is that we should engineer our systems rather than just operate them, using automation to save time, ensure consistency, and achieve sublinear scaling. This chapter explores that idea, along with when *not* to automate. It discusses the ironies of automation, warning against the deskilling of operators and the creation of new, more complex maintenance work, and provides a framework for incremental automation and systematic toil reduction to keep engineering workloads sustainable.
-->

我们从[第 13 章《自动化与工具》](13-automation-and-tooling.md#ref-ch13)开始。SRE 的核心原则是，我们应该设计我们的系统，而不是仅仅操作它们，利用自动化来节省时间，确保一致性，并实现子线性缩放。本章探讨这个想法，同时探讨何时*不详*实现自动化。它讨论了自动化的讽刺，警告不要让操作员脱机，并创建新的，更复杂的维修工作，为渐进自动化和系统化的琐务减少工程工作量以保持可持续性提供了一个框架。

<!-- English original
Next, [Chapter 14, “Testing”](14-Testing.md#ref-ch14), examines how we build confidence in our systems. It goes beyond the traditional hierarchy of unit, integration, and system tests, exploring advanced techniques such as fault injection testing (chaos engineering) to proactively introduce failures and observe system resilience. The chapter also details using formal methods to mathematically verify system behaviors and catch complex design flaws before they reach production.
-->

接下来，[第 14 章《测试》](14-testing.md#ref-ch14)，审视我们如何建立对我们系统的信心。它超越了传统的单位等级，整合，和系统测试，探索故障注入测试（chaos 工程）等先进技术，主动引入故障和观察系统韧性。本章还详细使用形式化方法，在系统行为达到生产前进行数学验证，并抓住复杂的设计缺陷。

<!-- English original
In [Chapter 15, “Capacity Planning”](15-Capacity-Planning.md#ref-ch15), we examine the delicate balancing act between predicting user demand and managing resource supply. This chapter explores how to achieve capacity efficiency by provisioning for the peak of sums rather than the sum of peaks across diverse workloads. It also provides strategies for building crumple zones into your infrastructure through capacity isolation and traffic management techniques such as criticality-based load shedding, making sure that your most important traffic survives when demand outstrips supply.
-->

[第 15 章《容量规划》](15-capacity-planning.md#ref-ch15)，我们考察了预测用户需求与管理资源供给之间的微妙平衡行为。本章探讨如何通过为各种工作量的高峰提供经费而不是高峰之和来实现能力效率。也提供策略，通过能力隔离和交通管理技术，如临界值负载卸载，将碎屑区建设到您的基础设施中，确保您最重要的交通在需求超过供给时生存下来。

<!-- English original
Unlike other system failures, data loss is often permanent and carries immense reputational and legal risks. [Chapter 16, “Data Management”](16-Data-Management.md#ref-ch16), introduces the hierarchy of data needs, modeled on Maslow’s hierarchy of needs, which prioritizes data integrity, security, availability, and efficiency. It emphasizes that backup strategies must be driven strictly by business-defined SLOs and reminds us that taking backups is meaningless if you aren’t regularly and automatically testing your restores.
-->

与其他系统故障不同，数据丢失往往是永久性的，并具有巨大的声誉和法律风险。[第 16 章《数据管理》](16-data-management.md#ref-ch16)，引入了数据需求的层次，以 Maslow 的需求层次为模型，它优先考虑数据的完整性，安全性，可用性，以及效率。它强调，备份战略必须严格由业务界定驱动。SLO 并提醒我们，如果您不定期自动测试您的恢复，接受备份是毫无意义的。

<!-- English original
---

[← Previous](12-Safety-Engineering-for-SRE-with-STPA-and-CAST.md) · [Contents](00-00-Contents.md) · [Next →](13-Automation-and-Tooling.md)
-->
