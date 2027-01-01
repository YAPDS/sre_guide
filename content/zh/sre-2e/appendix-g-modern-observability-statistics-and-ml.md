{
  "title": "附录 G　现代可观测性中的统计学与机器学习",
  "heading": "附录 G　现代可观测性中的统计学与机器学习",
  "weight": 43,
  "translationKey": "sre-2e/appendix-g-modern-observability-statistics-and-ml",
  "original": false,
  "math": false,
  "previous": "appendix-f-the-mathematics-of-latency-alerting",
  "following": "back-matter-01-index"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/43)

<!-- English original
# Appendix G. Modern Observability: Statistics and ML
-->


<!-- English original
<a id="ref-appg"></a>
-->

<a id="ref-appg"></a>

<!-- English original
This appendix provides a deeper look into the statistical and machine learning models we use for the intelligent alerting systems described in [Chapter 9](09-Observability-and-Monitoring.md#ref-ch09). While the chapter focuses on the strategic shift away from static thresholds, here we explore the technical underpinnings of how we create alerts that are both precise and adaptive.
-->

本附录进一步介绍[第 9 章](09-observability-and-monitoring.md#ref-ch09)所述智能告警系统使用的统计模型和机器学习模型。第 9 章着重说明为何要摆脱静态阈值。本附录则介绍背后的技术，说明怎样让告警更准确，并随系统行为的变化而调整。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## A Statistical Approach for Error Rates
-->

## 用统计方法分析错误率

<!-- English original
To move away from <a id="ref-id2970"></a><a id="ref-id2971"></a><a id="ref-id2972"></a>static alerting thresholds, we see an opportunity to apply a more rigorous statistical approach. Consider one of the most common signals: error rates. For any given request, the outcome is binary—it either succeeds or fails. This scenario isn’t just a random stream of events; it is a classic statistical pattern that we can model with a *binomial distribution*.
-->

要摆脱<a id="ref-id2970"></a><a id="ref-id2971"></a><a id="ref-id2972"></a>静态告警阈值，可以采用更严谨的统计方法。以常见的错误率为例，每个请求只有两种结果，成功或失败。因此，可以用*二项分布*对一批请求中的失败次数建模。

<!-- English original
The first step is to teach our system what “normal” looks like for each individual service. Instead of a one-size-fits-all threshold, we establish a dynamic baseline error probability by analyzing the last two weeks of traffic. Without diving too much into mathematical formalisms, we use Wilson’s confidence interval to describe the expected distribution of errors, and if we go above the maximum expected error range, we alert (many statistical methods could be used here with similar results, but we have found this one to be robust and easy to implement).<sup><a id="ref-id2973-marker"></a>[1](#ref-id2973)</sup>
-->

第一步是为每项服务确定什么算正常。我们分析过去两周的流量，估算各项服务的基线错误概率，并让基线随流量数据动态更新。我们用 Wilson 置信区间为错误率划定预期范围。观测到的错误率一旦超过上限，系统就发出告警。其他统计方法也能得到类似结果。我们选择这种方法，因为它稳健且易于实现。<sup><a id="ref-id2973-marker"></a>[1](#ref-id2973)</sup>

<!-- English original
This approach is naturally volume-aware. For a low-traffic service, the acceptable range of errors is wider, preventing alerts from a few random failures. For a high-volume service, the range becomes proportionally much tighter, making it sensitive to even minor upticks in the error rate that could impact thousands of users. This automatically solves the problem our old static thresholds never could, freeing SREs from tuning alerts and letting them trust that when an alarm does sound, it signifies a real deviation from the norm.
-->

这种方法会随请求量调整告警范围。流量低时，正常波动的范围较宽，少量偶发失败不容易触发告警。流量高时，允许的波动范围相对更窄。即使错误率只上升一点，也可能影响数千名用户，系统仍能及时发现。这样就解决了静态阈值难以适应不同流量的问题。SRE 团队可以少花时间手动调整阈值，也更有把握相信告警反映了真实的异常。

<!-- English original
It is relatively easy to implement and can be done in multiple ways, from expressing the binomial test directly in a monitoring system query language to building a periodic job that computes the upper bounds of the confidence interval and publishes them as a baseline metric for comparison.
-->

实现起来相对容易，也有多种做法。可以直接用监控系统的查询语言表达二项检验，也可以定期运行作业，计算置信区间的上限，并将它发布为基线指标，供告警规则比对。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Handling Cyclical Metrics with Machine Learning
-->

## 用机器学习处理周期性指标

<!-- English original
In many services, error <a id="ref-id2974"></a><a id="ref-id2975"></a>rates are low and typically stable over the lifetime of the service. But other metrics, like resource usage (e.g., RAM, CPU), may not be. There may be daily or weekly patterns of peaks and troughs that correspond to how the service is used. How can we alert on unusual behavior for such services? Using simple statistical methods like the one described in the previous section won’t work.
-->

许多服务的错误率<a id="ref-id2974"></a><a id="ref-id2975"></a>较低，在整个服务生命周期内通常也比较稳定。内存、CPU 等资源使用指标可能有明显变化，会随使用模式出现日周期或周周期的高峰和低谷。怎样才能在这些正常波动中发现异常并发出告警？上一节的简单统计方法在这种情况下难以奏效。

<!-- English original
Instead, we can train a machine learning model that predicts what we should expect now based on what was observed in the past. If what we see does not match what the model expects, we alert. Models can learn periodic behavior and provide confidence bounds. They can be trained for specific types of underlying data or be general time-series models, such as [TimesFM](https://oreil.ly/QaS7X).
-->

我们可以训练机器学习模型，用历史观测数据预测当前的指标值。观测结果偏离模型预期时，系统就发出告警。模型能够学习周期规律，并给出预测值的置信上下界。可以针对特定类型的数据训练模型，也可以用 [TimesFM](https://oreil.ly/QaS7X) 这样的通用时间序列模型。

<!-- English original
ML is incredibly powerful but comes with two important considerations: explainability and cost. Not every anomaly is problematic (for example, a one-off event can cause a sudden traffic spike even when the system as a whole is operating as intended), but when it is, it can be difficult to explain why. In addition, ML models are significantly more expensive than statistical models. Therefore, we can’t simply deploy them everywhere and forget about other monitoring approaches.
-->

机器学习很有用，但也要考虑可解释性和成本。异常未必代表系统有问题。例如，一次临时活动可能让流量突然升高，而系统整体仍按预期运行。即使异常确实意味着有问题，也可能很难解释它为何发生。此外，机器学习模型的运行成本显著高于前面介绍的统计模型。因此，选择监控方案时，仍需根据场景搭配其他方法。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## A Cost-Effective Application: Post-Alert Analysis
-->

## 高性价比的应用：告警后分析

<!-- English original
One area where we<a id="ref-id2976"></a><a id="ref-id2977"></a> have found ML to be especially effective is post-alert analysis of anomalies. In [Chapter 10](10-Incident-Management-and-On-Call.md#ref-ch10), we talked about investigation dashboards that are constructed dynamically in response to an alert. At this point, we have a strong prior signal (the alert fired), so now every anomaly is a potential clue. The cost of using an ML model is justified, and also much smaller, as we evaluate only when things are broken instead of at regular intervals.
-->

我们发现，机器学习尤其适合做<a id="ref-id2976"></a><a id="ref-id2977"></a>告警后的异常分析。[第 10 章](10-incident-management-and-on-call.md#ref-ch10)介绍了告警触发时动态生成的排查仪表板。告警已经提供了一个强信号，此时每个异常都可能是排查线索。只有在系统出现问题时才运行模型，无需按固定间隔做评估，因此总体开销较低，分析结果也更值得这笔投入。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2973"></a>
<sup>[1](#ref-id2973-marker)</sup> The Wilson interval score is discussed in the sidebar [“Using Binomial Testing”](08-Service-Level-Objectives.md#ref-ch08_using_binomial_testing).
-->

<a id="ref-id2973"></a>
<sup>[1](#ref-id2973-marker)</sup> 关于 Wilson 得分置信区间，参见[二项检验](08-service-level-objectives.md#ref-ch08_using_binomial_testing)一节。

<!-- English original
---

[← Previous](Appendix-F-The-Mathematics-of-Latency-Alerting.md) · [Contents](00-00-Contents.md) · [Next →](Back-Matter-01-Index.md)
-->
