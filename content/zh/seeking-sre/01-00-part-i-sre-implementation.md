{
  "title": "第 一 部分　SRE 的实施",
  "heading": "第 一 部分　SRE 的实施",
  "weight": 6,
  "translationKey": "seeking-sre/01-00-part-i-sre-implementation",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/part01.html",
  "previous": "00-06-introduction",
  "following": "01-context-versus-control-in-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Part I. SRE Implementation
-->

<!-- English original
<a id="ref-sre_implementation"></a>
-->

<a id="ref-sre_implementation"></a>

<!-- English original
- Can you build an SRE practice by giving people the context they need?
- How do you find and hire good SREs?
- How do you build an SRE team?
- Is it possible to improve a team itself through metrics?
- How do you do SRE when you don’t own your systems?
- Is it possible to implement SRE principles at your organization without a dedicated SRE team?
- How does an SRE implementation unlike any other evolve over time?
- What does it take to grow SRE in a brownfield setting at a large enterprise?
- How do you transition from sysadmin to SRE?
- What do you need to eliminate in your organization to be able to do SRE?
- What does the DevOps world think about SRE?
- What is the relationship between DevOps and SRE?
- What is SRE like at other organizations that serve billions of people daily?
-->

- 您可以通过为人们提供他们需要的上下文来构建 SRE 实践吗？
- 您如何找到和租用良好的 SRE？
- 你如何建立一个 SRE 团队？
- 是否有可能通过指标改进团队本身？
- 当您不拥有您的系统时，您如何做 SRE？
- 如果没有专门的 SRE 团队，是否可以在您的组织中实施 SRE 原则？
- SRE 实现如何随着时间的推移而演变？
- 在一家大型企业的棕地环境中发展 SRE 需要什么？
- 您如何从 sysadmin 过渡到 SRE？
- 您需要在您的组织中消除什么才能完成 SRE？
- DevOps 世界对 SRE 有何看法？
- DevOps 和 SRE 之间有什么关系？
- 其他每天为数十亿人服务的组织的 SRE 是什么样的？

<!-- English original
<strong>Discuss.</strong>
-->

<strong>讨论。</strong>

<!-- English original
> <a id="ref-you_know_youapostrophere_an_sre_whenhelli"></a>
>
> **You Know You’re an SRE When…**
>
> …your children tell you to stop bugging them about doing their homework because, “I’m within SLO!”
>
> …you have to justify the difference between ops, SRE, DevOps, and so on, and you confuse even yourself sometimes.
>
> …your first question is “how are you measuring that?”
>
> …you erase the word “blame” from your vocabulary.
-->

> <a id="ref-you_know_youapostrophere_an_sre_whenhelli"></a>
>
> **你知道你是一个 SRE 什么时候…**
>
> …你的孩子告诉你不要再打扰他们做功课，因为“我在 SLO 之内！”
>
> …您必须证明 OPS、SRE、DevOps 等之间的区别是合理的，有时您甚至会混淆自己。
>
> …你的第一个问题是“你如何衡量它？”
>
> …你从你的词汇表中抹去“责备”这个词。
