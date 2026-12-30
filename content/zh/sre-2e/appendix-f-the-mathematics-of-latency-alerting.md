{
  "title": "附录 F　延迟告警的数学原理",
  "heading": "附录 F　延迟告警的数学原理",
  "weight": 42,
  "translationKey": "sre-2e/appendix-f-the-mathematics-of-latency-alerting",
  "original": false,
  "math": true,
  "previous": "appendix-e-the-mathematics-of-composing-slos",
  "following": "appendix-g-modern-observability-statistics-and-ml"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/42)

<!-- English original
# Appendix F. The Mathematics of Latency Alerting
-->


<!-- English original
<a id="ref-appf"></a>
-->

<a id="ref-appf"></a>

<!-- English original
Formally, assume that there <a id="ref-lat-alrtstats"></a><a id="ref-alrtstats_lat"></a>is a set of user-generated workloads $w \in W$ that are independently run on a service. Additionally, there is some metric $m: W \to R$ that measures the performance of the workload on the service, such as latency.
-->

形式上，假设那里<a id="ref-lat-alrtstats"></a><a id="ref-alrtstats_lat"></a>是一套用户生成的工作量$w \in W$，在服务上独立运行。此外，还有一些衡量服务工作量的衡量标准$m: W \to R$，例如延迟。

<!-- English original
You partition the workloads $W$ into $N$ distinct and disjoint cohorts $C_i$, where $1 \le i \le N$, such that $\bigcup_{i \le N} C_i = W$.
-->

将工作量$W$分成$N$ 不同且不相连的组群$C_\mathit{i}$，其中$1 \le i \le N$，即$\bigcup_\mathit{i \le N} C_\mathit{i} = W$。

<!-- English original
Because each workload is (essentially) unique—they may write to different files, compute on different data, be executed on different clusters, etc.—you must cluster workloads in a fuzzy way that captures human expectations of equivalence. Cohorts need to be fine-grained enough to separate workloads with distinct behavior and coarse enough to maintain a reasonable signal-to-noise ratio. A cohort $C_i$ is considered “meaningful” if it meets a minimum cardinality threshold $B$ (e.g., $B \ge 10{,}000$), and its variance is small relative to its mean:
-->

由于每项工作量（基本上）都是独特的，它们可能写到不同的文件，根据不同的数据计算，在不同组别上执行，因此，必须模糊地将工作量分组，以体现人类对等的期望。科霍特需要精细的分泌，以区分具有不同行为和粗糙性的工作量，以保持合理的信号对噪比。一组$C_\mathit{i}$如果符合最低临界值，则被视为“有意义的”。$B$（例如，$B \ge 10{,}000$），其差异与其平均值相比很小：

<!-- English original
$$
\operatorname{CV}(C_i) = \frac{\sqrt{\operatorname{Var}(m(C_i))}}{\bar{m}(C_i)} \le K
$$
-->

$$
\operatorname{CV}(C_\mathit{i}) = \frac{\sqrt{\operatorname{Var}(m(C_\mathit{i}))}}{\bar{m}(C_\mathit{i})} \le K
$$

<!-- English original
where:
-->

地点：

<!-- English original
$$
K \le 0.5
$$
-->

$$
K \le 0.5
$$

<!-- English original
The goal is to maximize the number of workloads that fall into these meaningful cohorts; typically, we aim for the union of meaningful cohorts to cover at least 65% of the total workloads, $W$.
-->

目标是最大限度地增加这些有意义的群体的工作量；我们通常的目标是让有意义的群体联合起来，至少承担总工作量的 65%，$W$。

<!-- English original
Once cohorts have been defined, compute baseline performance expectations. For simplicity, you can assume that for a given cohort $C_i$, the performance of its workloads is independent and identically distributed, following an underlying normal distribution:
-->

一旦确定了组别，就计算基线业绩预期值。简而言之，你可以假设，对于某一组人$C_\mathit{i}$，其工作量的履行是独立和相同的分配，遵循一个基本的正常分配：

<!-- English original
$$
m(w) \sim N(\mu_i, \sigma_i^2) \quad \text{for } w \in C_i
$$
-->

$$
m(w) \sim N(\mu_\mathit{i}, \sigma_\mathit{i}^2) \quad \text{for } w \in C_\mathit{i}
$$

<!-- English original
In practice, we use a 30- to 60-day baseline dataset to estimate the mean $\mu_i$ and standard deviation $\sigma_i$ of the measure for each cohort.
-->

实际上，我们使用一个 30-60 天的基准数据集来估计每组的计量的平均值$\mu_\mathit{i}$和标准偏差$\sigma_\mathit{i}$。

<!-- English original
This statistical model enables you to compute the likelihood of any particular observation using the standard score, or *z*-score, which measures the number of standard deviations an observation is from the mean:
-->

这个统计模型可以使您使用标准分数计算任何特定观察的可能性，或者*编号* - 得分，该得分用来衡量一个观察从平均值中得出的标准偏差数：

<!-- English original
$$
z_w = \frac{m(w) - \mu_i}{\sigma_i}, \quad \text{for } w \in C_i
$$
-->

$$
z_\mathit{w} = \frac{m(w) - \mu_\mathit{i}}{\sigma_\mathit{i}}, \quad \text{for } w \in C_\mathit{i}
$$

<!-- English original
For stationary, well-behaved measures, *z*-scores will follow a standard normal ($N(0,1)$) distribution. For a given *z*-score threshold, $z_{\mathrm{thr}}$ (e.g., $z_{\mathrm{thr}} = 2$), we define our detection metric as the observed proportion of workloads in a test set, $W_{\mathrm{test}}$, with *z*-scores greater than $z_{\mathrm{thr}}$:
-->

对于固定的，行为良好的措施，*编号* - 得分会遵循标准的正常（$N(0,1)$）分布。对于一个给定*编号*-分数阈值，$z_\mathit{thr}$（例如$z_\mathit{thr} = 2$），我们定义了检测度量，即检测组中观察到的工作量比例，$W_\mathit{test}$，*编号*-分数大于$z_\mathit{thr}$：

<!-- English original
$$
D(W_{\mathrm{test}}, z_{\mathrm{thr}}) = \frac{\left\lvert \{w \in W_{\mathrm{test}} : z_w > z_{\mathrm{thr}}\} \right\rvert}{\left\lvert W_{\mathrm{test}} \right\rvert}
$$
-->

$$
D(W_\mathit{test}, z_\mathit{thr}) = \frac{\left\lvert \{w \in W_\mathit{test} : z_\mathit{w} > z_\mathit{thr}\} \right\rvert}{\left\lvert W_\mathit{test} \right\rvert}
$$

<!-- English original
For a perfect normal distribution, you would expect 2.28% of *z*-scores to exceed a value of 2. Empirically, we often find this baseline to be slightly higher, around 4%, due to imperfections in the model and natural evolution of the system. A significant increase in this proportion is a strong indicator of a service-wide regression.
-->

完美正常分布，你预计*编号* - 得分的 2.28%会超过 2 的值。经验中，我们经常发现由于模型的不完善和系统自然演变，这个基线略高，约为 4%。这一比例的大幅上升是整个服务倒退的有力指标。

<!-- English original
This basic statistical technique can be extended. For metrics that are not normally distributed (e.g., latencies are often log-normally distributed), an empirical distribution can be used instead of a parametric one. Furthermore, a hierarchical Bayesian approach can be used to aggregate workloads from smaller, “unmeaningful” cohorts, allowing them to be included in<a id="ref-id2968"></a><a id="ref-id2969"></a> the regression detection model.
-->

这种基本统计技术可以扩展。对于通常不分布的度量衡（如延迟常为对数正常分布），可以使用经验分布而不是参数分布。此外，可以采用分级的巴耶斯方法来汇总较小的“无意义”群体的工作量，从而能够将其纳入回归检测模型<a id="ref-id2968"></a><a id="ref-id2969"></a>。

<!-- English original
---

[← Previous](Appendix-E-The-Mathematics-of-Composing-SLOs.md) · [Contents](00-00-Contents.md) · [Next →](Appendix-G-Modern-Observability-Statistics-and-ML.md)
-->
