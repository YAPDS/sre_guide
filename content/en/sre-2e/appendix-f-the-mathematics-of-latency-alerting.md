{
  "title": "F. The Mathematics of Latency Alerting",
  "heading": "Appendix F. The Mathematics of Latency Alerting",
  "weight": 42,
  "translationKey": "sre-2e/appendix-f-the-mathematics-of-latency-alerting",
  "original": false,
  "math": true,
  "previous": "appendix-e-the-mathematics-of-composing-slos",
  "following": "appendix-g-modern-observability-statistics-and-ml"
}

<a id="ref-appf"></a>

Formally, assume that there <a id="ref-lat-alrtstats"></a><a id="ref-alrtstats_lat"></a>is a set of user-generated workloads $w \in W$ that are independently run on a service. Additionally, there is some metric $m: W \to R$ that measures the performance of the workload on the service, such as latency.

You partition the workloads $W$ into $N$ distinct and disjoint cohorts $C_\mathit{i}$, where $1 \le i \le N$, such that $\bigcup_\mathit{i \le N} C_\mathit{i} = W$.

Because each workload is (essentially) unique—they may write to different files, compute on different data, be executed on different clusters, etc.—you must cluster workloads in a fuzzy way that captures human expectations of equivalence. Cohorts need to be fine-grained enough to separate workloads with distinct behavior and coarse enough to maintain a reasonable signal-to-noise ratio. A cohort $C_\mathit{i}$ is considered “meaningful” if it meets a minimum cardinality threshold $B$ (e.g., $B \ge 10{,}000$), and its variance is small relative to its mean:

$$
\operatorname{CV}(C_\mathit{i}) = \frac{\sqrt{\operatorname{Var}(m(C_\mathit{i}))}}{\bar{m}(C_\mathit{i})} \le K
$$

where:

$$
K \le 0.5
$$

The goal is to maximize the number of workloads that fall into these meaningful cohorts; typically, we aim for the union of meaningful cohorts to cover at least 65% of the total workloads, $W$.

Once cohorts have been defined, compute baseline performance expectations. For simplicity, you can assume that for a given cohort $C_\mathit{i}$, the performance of its workloads is independent and identically distributed, following an underlying normal distribution:

$$
m(w) \sim N(\mu_\mathit{i}, \sigma_\mathit{i}^2) \quad \text{for } w \in C_\mathit{i}
$$

In practice, we use a 30- to 60-day baseline dataset to estimate the mean $\mu_\mathit{i}$ and standard deviation $\sigma_\mathit{i}$ of the measure for each cohort.

This statistical model enables you to compute the likelihood of any particular observation using the standard score, or *z*-score, which measures the number of standard deviations an observation is from the mean:

$$
z_\mathit{w} = \frac{m(w) - \mu_\mathit{i}}{\sigma_\mathit{i}}, \quad \text{for } w \in C_\mathit{i}
$$

For stationary, well-behaved measures, *z*-scores will follow a standard normal ($N(0,1)$) distribution. For a given *z*-score threshold, $z_\mathit{thr}$ (e.g., $z_\mathit{thr} = 2$), we define our detection metric as the observed proportion of workloads in a test set, $W_\mathit{test}$, with *z*-scores greater than $z_\mathit{thr}$:

$$
D(W_\mathit{test}, z_\mathit{thr}) = \frac{\left\lvert \{w \in W_\mathit{test} : z_\mathit{w} > z_\mathit{thr}\} \right\rvert}{\left\lvert W_\mathit{test} \right\rvert}
$$

For a perfect normal distribution, you would expect 2.28% of *z*-scores to exceed a value of 2. Empirically, we often find this baseline to be slightly higher, around 4%, due to imperfections in the model and natural evolution of the system. A significant increase in this proportion is a strong indicator of a service-wide regression.

This basic statistical technique can be extended. For metrics that are not normally distributed (e.g., latencies are often log-normally distributed), an empirical distribution can be used instead of a parametric one. Furthermore, a hierarchical Bayesian approach can be used to aggregate workloads from smaller, “unmeaningful” cohorts, allowing them to be included in<a id="ref-id2968"></a><a id="ref-id2969"></a> the regression detection model.
