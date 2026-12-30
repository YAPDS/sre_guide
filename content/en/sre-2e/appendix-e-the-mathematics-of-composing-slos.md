{
  "title": "E. The Mathematics of Composing SLOs",
  "heading": "Appendix E. The Mathematics of Composing SLOs",
  "weight": 41,
  "translationKey": "sre-2e/appendix-e-the-mathematics-of-composing-slos",
  "original": false,
  "math": true,
  "previous": "appendix-d-example-production-meeting-minutes",
  "following": "appendix-f-the-mathematics-of-latency-alerting"
}

<a id="ref-appe"></a>

When composing SLOs, you <a id="ref-id2966"></a>can use a statistical model to calculate the best possible availability of your service based on the availability of its dependencies. This model is determined by the architectural pattern used to call the dependencies.

<a id="sec-1"></a>

## Serial Dependencies

In a serial dependency chain, a request succeeds only if *all* calls in the sequence succeed.

Assume you have a Service A that calls Service B and then Service C. Their availability SLOs can be stated as probabilities of failure:

- Service B has 80% availability, so its failure probability is:

  $$
  p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(B)} = 1 - 0.80 = 0.2
  $$
- Service C has 90% availability, so its failure probability is:

  $$
  p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(C)} = 1 - 0.90 = 0.1
  $$

Assuming their failures are statistically independent, the probability of a successful call to Service A is the product of the success probabilities of its dependencies:

$$
P(A_\mathit{success}) = P(B_\mathit{success}) \times P(C_\mathit{success})
$$

$$
P(A_\mathit{success}) = (1 - p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(B)}) \times (1 - p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(C)})
$$

Plugging in our numbers:

$$
P(A_\mathit{success}) = (1 - 0.2) \times (1 - 0.1) = 0.8 \times 0.9 = 0.72
$$

This means the highest possible availability for Service A is 72%.

<a id="sec-2"></a>

## Parallel Dependencies (with Hedging)

In a parallel hedging <a id="ref-id2967"></a>pattern, a request fails only if *all* parallel calls fail.

Use the same Services B and C. The probability that Service A fails, $p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)}$, is the probability that both B and C fail. Assuming independent failures, you can calculate this by multiplying their individual failure probabilities:

$$
p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)} = p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(B)} \times p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(C)}
$$

Plugging in our numbers:

$$
p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)} = 0.2 \times 0.1 = 0.02
$$

This gives Service A a failure probability of only 2%. The resulting availability for Service A is:

$$
P(A_\mathit{success}) = 1 - p_{\small{\rule{0pt}{0.8em}}\mathit{fail}(A)} = 1 - 0.02 = 0.98
$$

With this architecture, Service A can achieve 98% availability.
