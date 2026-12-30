{
  "title": "附录 E　组合 SLO 的数学原理",
  "heading": "附录 E　组合 SLO 的数学原理",
  "weight": 41,
  "translationKey": "sre-2e/appendix-e-the-mathematics-of-composing-slos",
  "original": false,
  "math": true,
  "previous": "appendix-d-example-production-meeting-minutes",
  "following": "appendix-f-the-mathematics-of-latency-alerting"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/41)

<!-- English original
# Appendix E. The Mathematics of Composing SLOs
-->


<!-- English original
<a id="ref-appe"></a>
-->

<a id="ref-appe"></a>

<!-- English original
When composing SLOs, you <a id="ref-id2966"></a>can use a statistical model to calculate the best possible availability of your service based on the availability of its dependencies. This model is determined by the architectural pattern used to call the dependencies.
-->

组合 SLO 时，你<a id="ref-id2966"></a>可以利用统计模型，根据各个依赖项的可用性计算服务能够达到的最高可用性。应采用哪种模型，取决于调用依赖项时使用的架构模式。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Serial Dependencies
-->

## 串行依赖

<!-- English original
In a serial dependency chain, a request succeeds only if *all* calls in the sequence succeed.
-->

在串行依赖链中，只有当序列中的调用*全部*成功时，请求才会成功。

<!-- English original
Assume you have a Service A that calls Service B and then Service C. Their availability SLOs can be stated as probabilities of failure:

- Service B has 80% availability, so its failure probability is:

  $$
  p_{\mathrm{fail}(B)} = 1 - 0.80 = 0.2
  $$
- Service C has 90% availability, so its failure probability is:

  $$
  p_{\mathrm{fail}(C)} = 1 - 0.90 = 0.1
  $$
-->

假设服务 A 先调用服务 B，再调用服务 C。我们可以把它们的可用性 SLO 换算为失败概率：

- 服务 B 的可用性为 80%，因此失败概率为：

  $$
  p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(B)} = 1 - 0.80 = 0.2
  $$
- 服务 C 的可用性为 90%，因此失败概率为：

  $$
  p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(C)} = 1 - 0.90 = 0.1
  $$

<!-- English original
Assuming their failures are statistically independent, the probability of a successful call to Service A is the product of the success probabilities of its dependencies:
-->

假设两者的故障在统计上相互独立，那么调用服务 A 成功的概率等于它所依赖的服务各自调用成功概率的乘积：

<!-- English original
$$
P(A_{\mathrm{success}}) = P(B_{\mathrm{success}}) \times P(C_{\mathrm{success}})
$$
-->

$$
P(A_\mathit{success}) = P(B_\mathit{success}) \times P(C_\mathit{success})
$$

<!-- English original
$$
P(A_{\mathrm{success}}) = (1 - p_{\mathrm{fail}(B)}) \times (1 - p_{\mathrm{fail}(C)})
$$
-->

$$
P(A_\mathit{success}) = (1 - p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(B)}) \times (1 - p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(C)})
$$

<!-- English original
Plugging in our numbers:
-->

代入上面的数值：

<!-- English original
$$
P(A_{\mathrm{success}}) = (1 - 0.2) \times (1 - 0.1) = 0.8 \times 0.9 = 0.72
$$
-->

$$
P(A_\mathit{success}) = (1 - 0.2) \times (1 - 0.1) = 0.8 \times 0.9 = 0.72
$$

<!-- English original
This means the highest possible availability for Service A is 72%.
-->

这意味着服务 A 的可用性最高可达 72%。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Parallel Dependencies (with Hedging)
-->

## 并行依赖（采用对冲请求）

<!-- English original
In a parallel hedging <a id="ref-id2967"></a>pattern, a request fails only if *all* parallel calls fail.
-->

在并行对冲<a id="ref-id2967"></a>模式下，只有当并行调用*全部*失败时，请求才会失败。

<!-- English original
Use the same Services B and C. The probability that Service A fails, $p_{\mathrm{fail}(A)}$, is the probability that both B and C fail. Assuming independent failures, you can calculate this by multiplying their individual failure probabilities:
-->

仍然使用上面的服务 B 和 C。服务 A 的失败概率 $p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)}$ 等于 B 和 C 同时失败的概率。假设故障相互独立，将两者各自的失败概率相乘即可：

<!-- English original
$$
p_{\mathrm{fail}(A)} = p_{\mathrm{fail}(B)} \times p_{\mathrm{fail}(C)}
$$
-->

$$
p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)} = p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(B)} \times p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(C)}
$$

<!-- English original
Plugging in our numbers:
-->

代入上面的数值：

<!-- English original
$$
p_{\mathrm{fail}(A)} = 0.2 \times 0.1 = 0.02
$$
-->

$$
p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)} = 0.2 \times 0.1 = 0.02
$$

<!-- English original
This gives Service A a failure probability of only 2%. The resulting availability for Service A is:
-->

由此可知，服务 A 的失败概率仅为 2%。因此，服务 A 的可用性为：

<!-- English original
$$
P(A_{\mathrm{success}}) = 1 - p_{\mathrm{fail}(A)} = 1 - 0.02 = 0.98
$$
-->

$$
P(A_\mathit{success}) = 1 - p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)} = 1 - 0.02 = 0.98
$$

<!-- English original
With this architecture, Service A can achieve 98% availability.
-->

采用这种架构，服务 A 的可用性可以达到 98%。

<!-- English original
---

[← Previous](Appendix-D-Example-Production-Meeting-Minutes.md) · [Contents](00-00-Contents.md) · [Next →](Appendix-F-The-Mathematics-of-Latency-Alerting.md)
-->
