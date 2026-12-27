{
  "title": "附录 A　计算培训的投资回报率",
  "heading": "附录 A　计算培训的投资回报率",
  "weight": 37,
  "translationKey": "sre-2e/appendix-a-calculating-the-roi-of-training-investment",
  "original": false,
  "math": false,
  "previous": "23-future-of-sre",
  "following": "appendix-b-sre-team-charter-template"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/37)

<!-- English original
# Appendix A. Calculating the ROI of Training Investment
-->


<!-- English original
<a id="ref-appa"></a>
-->

<a id="ref-appa"></a>

<!-- English original
Let’s consider a<a id="ref-id2960"></a> hypothetical scenario of a company that is planning to hire 20 SREs in a calendar year and wants to assess the potential ROI of spinning up a training program. We need to estimate the cost to hire and onboard a new SRE for the “sink or swim” (no training) and “with training” scenarios ([Table A-1](#ref-appa_table_01)).
-->

我们来考虑一个<a id="ref-id2960"></a>假设场景。一家公司计划在一个自然年内招聘 20 名 SRE，希望评估启动培训项目可能获得的投资回报。我们需要分别估算让新人“自行摸索”（不提供培训）和“提供培训”两种情况下招聘一名 SRE 并帮助其上手的成本（见[表 A-1](#ref-appa_table_01)）。

<!-- English original
<a id="ref-appa_table_01"></a>
-->

<a id="ref-appa_table_01"></a>

<!-- English original
**Table A-1. Hypothetical ROI calculation for training investment**

| **Factor** | **“Sink or swim”** | **“With training”** |
| --- | --- | --- |
| Time to find and onboard a new hire | 12 weeks | Same |
| Effort to find and onboard a new hire | 1 week recruiter/interviewer time, $10,000 in advertising, travel, relocation, etc. | Same |
| Time from onboarding to fully actualized and productive SRE | 12 weeks | 8 weeks, 4 weeks = rate at which training accelerates ramp-up |
| Time to complete onboarding training | 0 | 1 week |
| Effort to train | 0 | 1 week mentor/instructor time per new hire |
| Rate of attrition within the first year | 10% | 5% |
-->

**表 A-1　培训投资回报率的假设性计算**

| **因素** | **自行摸索** | **提供培训** |
| --- | --- | --- |
| 寻找新人并完成入职所需的时间 | 12 周 | 相同 |
| 招聘和入职所需的投入 | 招聘人员和面试官投入 1 周时间，广告、差旅、搬迁等费用为 $10,000 | 相同 |
| 从入职到成为能独立高效工作的 SRE 所需的时间 | 12 周 | 8 周，培训使上手时间缩短了 4 周 |
| 完成入职培训所需的时间 | 0 | 1 周 |
| 培训所需的投入 | 0 | 导师或讲师为每名新人投入 1 周时间 |
| 第一年内的离职率 | 10% | 5% |

<!-- English original
The annual cost to hire and ramp-up the new SREs in this hypothetical scenario is:

- *“Sink or swim”: (12 + 1 + 12 weeks) × (20 + (10% × 20)) = 550 weeks + $220,000*

- *“With training”: (12 + 1 + 8 + 1 + 1 weeks) × (20 + (5% × 20)) = 483 weeks + $210,000*
-->

在这个假设场景中，招聘新 SRE 并使其胜任工作的年度成本如下：

- *自行摸索：（12 + 1 + 12 周）×（20 +（10% × 20））= 550 周 + $220,000*

- *提供培训：（12 + 1 + 8 + 1 + 1 周）×（20 +（5% × 20））= 483 周 + $210,000*

<!-- English original
The ROI of the training program is thus expected to be 67 weeks + $10,000.
-->

因此，培训项目的预期回报为节省 67 周的工作时间和 $10,000。

<!-- English original
You can start by estimating training program impact in this way, and then refine those estimates with program and organizational data once the onboarding program is spun up.

> **Tip**
>
> Set up a spreadsheet with the cost estimates that automatically calculates ROI for the training program. This allows you to quickly revise your assumptions based on stakeholder feedback or new information. State your assumptions clearly so stakeholders can see how you arrived at the calculated ROI and evaluate its credibility for themselves.
-->

可以先用这种方法估算培训项目的效果，等入职培训开始运作后，再根据项目和组织的实际数据修正估算结果。

> **提示**
>
> 用电子表格记录成本估算，并让它自动计算培训项目的投资回报率。这样，收到利益相关方的反馈或得到新信息后，就能迅速调整假设。请明确列出假设，让利益相关方了解投资回报率的计算过程，并自行判断结果是否可信。

<!-- English original
---

[← Previous](23-Future-of-SRE.md) · [Contents](00-00-Contents.md) · [Next →](Appendix-B-SRE-Team-Charter-Template.md)
-->
