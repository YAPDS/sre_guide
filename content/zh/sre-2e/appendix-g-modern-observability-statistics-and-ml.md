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

本附录更深入地考察了我们用于[第 9 章](09-observability-and-monitoring.md#ref-ch09)中所述智能告警系统的统计模型和机器学习模型。虽然本章侧重于从静态阈值中实现战略转变，但我们在此探讨了我们如何创造告警的技术基础，这些基础既精确又适应性强。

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

远离<a id="ref-id2970"></a><a id="ref-id2971"></a><a id="ref-id2972"></a>静态告警阈值，我们看到了采用更严格的统计方法的机会。考虑最常见的信号之一：错误率。对任何特定请求，结果为二进制，它要么成功要么失败。也是一种经典的统计模式，我们可以用一个*二元分布*来建模。

<!-- English original
The first step is to teach our system what “normal” looks like for each individual service. Instead of a one-size-fits-all threshold, we establish a dynamic baseline error probability by analyzing the last two weeks of traffic. Without diving too much into mathematical formalisms, we use Wilson’s confidence interval to describe the expected distribution of errors, and if we go above the maximum expected error range, we alert (many statistical methods could be used here with similar results, but we have found this one to be robust and easy to implement).<sup><a id="ref-id2973-marker"></a>[1](#ref-id2973)</sup>
-->

第一步是教导我们的系统，每个服务都“正常”是什么样子。而不是一刀切的门槛，我们通过分析最后两周的流量，确定动态基线误差概率。在不向数学形式主义跳槽过多的情况下，我们利用威尔逊的信心间隔来描述预期的错误分布，如果我们超越最大预期错误范围，我们告警（许多统计方法可以在这里使用，结果类似，但我们发现这个方法很强，易于执行）. <sup><a id="ref-id2973-marker"></a>[1](#ref-id2973)</sup>

<!-- English original
This approach is naturally volume-aware. For a low-traffic service, the acceptable range of errors is wider, preventing alerts from a few random failures. For a high-volume service, the range becomes proportionally much tighter, making it sensitive to even minor upticks in the error rate that could impact thousands of users. This automatically solves the problem our old static thresholds never could, freeing SREs from tuning alerts and letting them trust that when an alarm does sound, it signifies a real deviation from the norm.
-->

这种方法自然是体积意识的。对于低流量服务，可接受的错误范围更广，防止告警出现少数随机故障。对于一个量大的服务，范围会成比例地变得更紧，使其对可能影响到数千用户的误差率甚至微小的上升感敏感。这自动解决了我们旧的静态阈值永远无法解决的问题，使 SRE 摆脱调音告警，让他们相信当一个警报发出声音时，它就意味着一个真正偏离了规范。

<!-- English original
It is relatively easy to implement and can be done in multiple ways, from expressing the binomial test directly in a monitoring system query language to building a periodic job that computes the upper bounds of the confidence interval and publishes them as a baseline metric for comparison.
-->

相对来说，执行起来比较容易，并且可以多种方式完成，从直接用监控系统查询语言表达二元测试，到建立定期工作，计算信任间隔的上限，并将其作为比较的基准度量。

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

在许多服务中，错误<a id="ref-id2974"></a><a id="ref-id2975"></a>的费率很低，在服务期间一般稳定。但其他的度量衡，如资源使用（如 RAM，CPU），可能不是。可能存在与服务使用方式相对应的日或周峰和槽图案。如何能告警 对这种服务异常行为？使用上一节描述的简单统计方法不会奏效。

<!-- English original
Instead, we can train a machine learning model that predicts what we should expect now based on what was observed in the past. If what we see does not match what the model expects, we alert. Models can learn periodic behavior and provide confidence bounds. They can be trained for specific types of underlying data or be general time-series models, such as [TimesFM](https://oreil.ly/QaS7X).
-->

相反，我们可以训练一个机器学习模型，根据过去观察到的情况预测我们现在应该预期什么。如果我们看到的不匹配模型预期，我们告警。模型可以学习周期性的行为，并提供信心的界限。它们可以接受特定类型的基础数据培训，也可以是一般时间序列模型，如[时调 FM](https://oreil.ly/QaS7X)。

<!-- English original
ML is incredibly powerful but comes with two important considerations: explainability and cost. Not every anomaly is problematic (for example, a one-off event can cause a sudden traffic spike even when the system as a whole is operating as intended), but when it is, it can be difficult to explain why. In addition, ML models are significantly more expensive than statistical models. Therefore, we can’t simply deploy them everywhere and forget about other monitoring approaches.
-->

ML 实力惊人，但有两个重要因素：解释性和成本。并不是每个异常现象都有问题（例如，一次性事件即使整个系统按预期运行，也可能造成突然的交通高峰），但当是时，可能很难解释原因。此外，ML 模型比统计模型要昂贵得多。无法忘记其他监控方法。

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

<a id="ref-id2976"></a><a id="ref-id2977"></a>我们发现 ML 特别有效的一个领域是告警异常分析后。在[第 10 章](10-incident-management-and-on-call.md#ref-ch10)中，我们谈到调查仪表板，这些仪表板是针对告警动态建造的。此时，我们有一个强大的前兆（即告警发布），因此现在每个异常点都是潜在的线索。使用 ML 模型的成本是正当的，而且要小得多，因为我们只在断裂时而不是定期评估。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2973"></a>
<sup>[1](#ref-id2973-marker)</sup> The Wilson interval score is discussed in the sidebar [“Using Binomial Testing”](08-Service-Level-Objectives.md#ref-ch08_using_binomial_testing).
-->

<a id="ref-id2973"></a>
<sup>[1](#ref-id2973-marker)</sup> 威尔逊间隔分数在侧边栏中讨论[“使用二分位测试”](08-service-level-objectives.md#ref-ch08_using_binomial_testing)。

<!-- English original
---

[← Previous](Appendix-F-The-Mathematics-of-Latency-Alerting.md) · [Contents](00-00-Contents.md) · [Next →](Back-Matter-01-Index.md)
-->
