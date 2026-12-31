{
  "title": "第 15 章 配置实现详解",
  "heading": "第 15 章 配置实现详解",
  "weight": 24,
  "translationKey": "sre-workbook/15-configuration-specifics",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch15.html",
  "previous": "14-configuration-design-and-best-practices",
  "following": "16-canarying-releases"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 15. Configuration Specifics
-->

<!-- English original
<a id="ref-configuration_specifics"></a>
-->

<a id="ref-configuration_specifics"></a>

<!-- English original
<em>By Dave Cunningham and Misha Brukman<br> with Christophe Kalt and Betsy Beyer</em>
-->

<em>作者：Dave Cunningham and Misha Brukman<br> 协作：Christophe Kalt and Betsy Beyer</em>

<!-- English original
Managing production systems is one of the many ways SREs provide value to an organization. The task of configuring and running applications in production requires insight into how those systems are put together and how they work. When things go wrong, the on-call engineer needs to know exactly where the configurations are and how to change them. This responsibility can become a burden if a team or organization hasn’t invested in addressing configuration-related toil.
-->

管理生产系统是 SRE 工程师为组织创造价值的方式之一。要在生产环境中配置和运行应用程序，就得深入了解系统的构成和运行方式。出了问题，值班工程师必须清楚配置在哪里、该怎么改。如果团队或组织没有投入资源解决配置带来的琐碎事务，这项职责就可能成为负担。

<!-- English original
This book covers the subject of toil at length (see [Chapter 6](06-eliminating-toil.md#ref-eliminating_toil)). If your SRE team is burdened with a lot of configuration-related toil, we hope that implementing some of the ideas presented in this chapter will help you reclaim some of the time you spend making configuration changes.
-->

这本书详细介绍了琐碎事务的主题（参见 [第 6](06-eliminating-toil.md#ref-eliminating_toil) 章）。如果你的 SRE 团队背负着大量与配置相关的琐碎事务，我们希望实施本章中提出的一些想法将帮助你收回你花在进行配置更改方面的一些时间。

<!-- English original
<a id="ref-configuration_induced_toil"></a>
-->

<a id="ref-configuration_induced_toil"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Configuration-Induced Toil
-->

## 配置引发的琐碎事务

<!-- English original
At the start of a project’s lifecycle, configuration is usually relatively lightweight and straightforward. <a id="ref-idm140087953755360"></a>You might have a few files in a <em>data-only</em> format like [INI](http://bit.ly/2HbuBo2), [JSON](http://json.org), [YAML](http://yaml.org), or XML. <a id="ref-idm140087953766976"></a>Managing these files requires little toil. As the number of applications, servers, and variations increases over time, configuration can become very complex and verbose. For example, you might have originally “changed a setting” by editing one configuration file, but now you have to update configuration files in multiple locations. Reading such configuration is also hard, as important differences are hidden in a sea of irrelevant duplicated details. We can characterize<a id="ref-idm140087953744896"></a> this configuration-related toil as <em>replication toil</em>: the mundane task of managing configuration replicated across a system. This kind of toil isn’t limited to large organizations and huge systems—it’s especially common to microservice architectures with many independently configured components.
-->

在项目生命周期开始时，配置通常相对较轻且简单。<a id="ref-idm140087953755360"></a>你可能有一些 <em>仅数据</em> 格式的文件，如 [ini](http://bit.ly/2HbuBo2)、[JSON](http://json.org)、[YAML](http://yaml.org) 或 XML。<a id="ref-idm140087953766976"></a>管理这些文件几乎不需要琐碎事务。随着应用程序、服务器和变化的数量随着时间的推移而增加，配置会变得非常复杂和冗长。例如，你最初可能通过编辑一个配置文件“更改了一个设置”，但现在你必须在多个位置更新配置文件。阅读这种配置也很困难，因为重要的差异隐藏在无关重复细节的海洋中。我们可以将<a id="ref-idm140087953744896"></a>这个与配置相关的琐碎事务描述为<em>replication 琐碎事务</em>：管理在系统中复制的配置的普通任务。这种琐碎事务不仅限于大型组织和大型系统，它对于具有许多独立配置的组件的微服务架构尤其常见。

<!-- English original
Engineers often respond to replication toil by building automation or a configuration framework. They aim to remove duplication in the config system, and to make configuration easier to understand and maintain. Reusing techniques from software engineering, this approach often makes use of a “configuration language.” Google SRE has created a number of configuration languages with the aim of reducing toil for our largest and most complex production systems.
-->

工程师经常通过建筑自动化或配置框架来响应复制琐碎事务。它们旨在消除配置系统中的重复，并使配置更易于理解和维护。重用软件工程技术，这种方法经常使用“配置语言”。Google SRE 创建了多种配置语言，旨在为我们最大和最复杂的生产系统减少琐碎事务。

<!-- English original
Unfortunately, this tactic doesn’t necessarily eliminate configuration toil. Freed from an overwhelming number of individual configs, the project (and its config corpus) grows with renewed energy.<a id="ref-idm140087953752208"></a> Inevitably, you run up against <em>complexity toil</em>: the challenging and frustrating task of dealing with the emergent and sometimes undesirable behaviors of complex automation. This kind of toil typically materializes in larger organizations (10+ engineers) and compounds with growth. The earlier you can tackle complexity toil, the better; the size and complexity of configuration will only grow over time.
-->

不幸的是，这种策略并不一定会消除配置琐碎事务。该项目（及其配置语料库）摆脱了大量的个人配置，随着能量的更新而增长。<a id="ref-idm140087953752208"></a> 不可避免地，你遇到了 <em>复杂性琐碎事务</em>：处理复杂自动化中出现的、有时是不希望的行为的具有挑战性和令人沮丧的任务。这种琐碎事务通常在较大的组织（10 多名工程师）和具有增长的化合物中实现。越早解决复杂性问题越好；配置的大小和复杂性只会随着时间的推移而增长。

<!-- English original
<a id="ref-reducing_configuration_induced_toil"></a>
-->

<a id="ref-reducing_configuration_induced_toil"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Reducing Configuration-Induced Toil
-->

## 减少配置引发的琐碎事务

<!-- English original
If your project is riddled with configuration-related toil, you have a few basic strategies for <a id="ref-idm140087953750032"></a>improving <a id="ref-idm140087953750400"></a>the situation.
-->

如果你的项目充满了与配置相关的琐碎事务，你有一些基本策略来改善 <a id="ref-idm140087953750032"></a> 改善 <a id="ref-idm140087953750400"></a> 的情况。

<!-- English original
In rare cases, and if your application is custom-built, you might opt to remove the configuration altogether. The application may be naturally better than a configuration language at handling certain aspects of configuration: it might make sense for the application to assign defaults because it has access to information about the machine, or to vary some values dynamically because it can scale according to load.
-->

在极少数情况下，如果你的应用程序是定制的，你可能会选择完全删除配置。在处理配置的某些方面，应用程序自然可能比配置语言更好：应用程序分配默认值可能是有意义的，因为它可以访问机器的信息，或者动态地改变一些值，因为它可以根据负载进行扩展。

<!-- English original
If removing configuration is not an option, and <em>replication toil</em> is becoming a problem, consider automation to reduce the duplication in your configuration corpus. <a id="ref-idm140087953737376"></a>You might integrate a new configuration language, or you might need to improve or replace your existing configuration setup.<sup><a id="ref-ch15fn1-marker"></a>[1](#ref-ch15fn1)</sup> The next section, [“Critical Properties and Pitfalls of Configuration Systems”](#ref-critical_properties_and_pitfalls_of_confi), provides some guidance on choosing or designing that system.
-->

如果删除配置不是一个选项，并且 <em>Replication 琐碎事务</em> 正在成为一个问题，请考虑自动化以减少配置语料库中的重复。<a id="ref-idm140087953737376"></a>你可能会集成新的配置语言，或者你可能需要改进或替换现有的配置设置。<sup><a id="ref-ch15fn1-marker"></a>[1](#ref-ch15fn1)</sup> 下一节，[“配置系统的关键属性和陷阱”](#ref-critical_properties_and_pitfalls_of_confi)，提供了一些关于选择或设计该系统的指导。

<!-- English original
If you go the route of setting up a new configuration framework, you’ll need to integrate the configuration language with the application that needs to be configured. [“Integrating an Existing Application: Kubernetes”](#ref-integrating_an_existing_application_kuber) uses Kubernetes as an example of an existing application to be integrated, and [“Integrating Custom Applications (In-House Software)”](#ref-integrating_custom_applications_left_pare) gives some more general advice. These sections walk through some examples using Jsonnet (which we chose as a representative configuration language for illustration purposes).
-->

如果你要设置新的配置框架，则需要将配置语言与需要配置的应用程序集成。[“集成现有应用程序：Kubernetes”](#ref-integrating_an_existing_application_kuber) 以 Kubernetes 作为现有应用程序的集成示例，[“集成自定义应用程序（内部软件）”](#ref-integrating_custom_applications_left_pare) 提供了一些更一般的建议。这些部分使用 Jsonnet （我们将其作为具有代表性的配置语言进行说明）介绍了一些示例。

<!-- English original
Once you have a configuration system in place to help with replication toil—whether you’re already committed to your existing solution, or you choose to implement a new configuration language—the best practices in [“Effectively Operating a Configuration System”](#ref-effectively_operating_a_configuration_sys), [“When to Evaluate Configuration”](#ref-when_to_evaluate_configuration), and [“Guarding Against Abusive Configuration”](#ref-guarding_against_abusive_configuration) should be helpful in optimizing your setup, no matter which language you’re using. Adopting those processes and tools can help minimize complexity toil.
-->

一旦你有一个配置系统来帮助复制琐碎事务（无论你已经致力于现有解决方案，还是选择实施新的配置语言），[“有效操作配置系统”中的最佳实践](#ref-effectively_operating_a_configuration_sys)，[“何时评估配置”](#ref-when_to_evaluate_configuration) 和 [“防范滥用配置”](#ref-guarding_against_abusive_configuration) 应该有助于优化你的设置，无论你使用哪种语言。采用这些流程和工具可以帮助最大限度地减少复杂性。

<!-- English original
<a id="ref-critical_properties_and_pitfalls_of_confi"></a>
-->

<a id="ref-critical_properties_and_pitfalls_of_confi"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## Critical Properties and Pitfalls of Configuration Systems
-->

## 配置系统的关键特性与常见陷阱

<!-- English original
[Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) outlined some critical properties of any configuration system.<a id="ref-ix_cfgcrit"></a> In addition to generic ideal requirements like lightweightness, ease of learning, simplicity, and expressive power, an efficient configuration system must:
-->

[第 14 章](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) 概述了任何配置系统的一些关键特性。<a id="ref-ix_cfgcrit"></a> 除了轻量级、易于学习、简单性和表达能力等通用理想要求外，高效的配置系统还必须：

<!-- English original
- Support configuration health, engineer confidence, and productivity via <em>tooling</em> for managing the config files (linters, debuggers, formatters, IDE integration, etc.).
- Provide <em>hermetic</em> evaluation of configuration for rollbacks and general replayability.
- <em>Separate config and data</em> to allow for easy analysis of the config and a range of configuration interfaces.
-->

- 通过 <em>Tooling</em> 支持配置健康、工程师信心和生产力，用于管理配置文件（linter、调试器、格式化程序、IDE 集成等）。
- 提供 <em>Hermetic</em> 回滚和一般可重玩性的配置求值。
- <em>单独的 config 和 data</em> 以方便分析配置和一系列配置接口。

<!-- English original
It is not widely understood that these properties are critical, and arriving at our current understanding was indeed a journey. During this journey, Google invented several configuration systems that lacked these critical properties. We were not alone, either. Despite the great variety of popular configuration systems, it is difficult to find one that does not fall foul of at least one of the following pitfalls.
-->

人们并不普遍认为这些属性是关键的，而得出我们目前的理解确实是一段旅程。在这个过程中，Google 发明了几个缺少这些关键属性的配置系统。我们也不是一个人。尽管流行的配置系统种类繁多，但很难找到至少一种不会与以下陷阱之一发生冲突的问题。

<!-- English original
<a id="ref-pitfall_1_failing_to_recognize_configurat"></a>
-->

<a id="ref-pitfall_1_failing_to_recognize_configurat"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem
-->

### 陷阱一：忽视配置本质上是编程语言问题

<!-- English original
If you’re not intentionally designing a language, then it’s highly unlikely the “language” you’ll end up with is a <a id="ref-idm140087953712576"></a>good one.<a id="ref-idm140087953713520"></a><a id="ref-idm140087953710304"></a>
-->

如果你不是故意设计一种语言，那么你最终会得到的“语言”不太可能是 <a id="ref-idm140087953712576"></a> 好的语言。<a id="ref-idm140087953713520"></a><a id="ref-idm140087953710304"></a>

<!-- English original
While configuration languages describe data rather than behavior, they still have the other characteristics of programming languages. If our configuration strategy starts with the objective of using a data-only format, programming language features tend to creep through the back door.<a id="ref-idm140087953707856"></a> Rather than remaining a <em>data-only</em> language, the format becomes an esoteric and complex <em>programming</em> language.
-->

虽然配置语言描述的是数据而不是行为，但它们仍然具有编程语言的其他特征。如果我们的配置策略以使用仅数据格式的目标开始，那么编程语言功能往往会从后门蔓延开来。<a id="ref-idm140087953707856"></a> 格式不是保留<em>数据的</em>语言，而是一种深奥而复杂的<em>编程</em>语言。

<!-- English original
For example, some systems add a `count` attribute to the schema of a virtual machine (VM) being provisioned. This attribute is not a property of the VM itself, but instead indicates that you want more than one of them. While useful, this is a feature of a programming language, not a data format, because it requires an external evaluator or interpreter. A classical programming language approach would use logic outside the artifact, such as a `for` loop or list comprehension, to generate more VMs as required.
-->

例如，某些系统将 `count` 属性添加到正在配置的虚拟机（VM） 的架构中。此属性不是 VM 本身的属性，而是表示你想要的不止一个。虽然有用，但这是一种编程语言的功能，而不是数据格式，因为它需要外部评估器或解释器。经典的编程语言方法将使用伪影之外的逻辑，例如 `for` 循环或列表理解，根据需要生成更多的 VM。

<!-- English original
Another example is a configuration language that accrues [string interpolation rules](http://bit.ly/2LQyXnZ) instead of supporting general expressions. <a id="ref-idm140087953701504"></a>The strings appear to be “just data,” although they can actually contain complex code, including data structure operations, checksums, base64 encoding, and so on.
-->

另一个例子是一种配置语言，它产生[字符串插值规则](http://bit.ly/2LQyXnZ)，而不是支持一般表达式。<a id="ref-idm140087953701504"></a>这些字符串看起来是“只是数据”，尽管它们实际上可以包含复杂的代码，包括数据结构操作、校验和、base64 编码等。

<!-- English original
The popular YAML + Jinja solution also has drawbacks. Simple pure-data formats such as XML, JSON, YAML, and text-formatted protocol buffers are excellent choices for pure-data use cases. <a id="ref-idm140087953700496"></a><a id="ref-idm140087953704704"></a>Likewise, textual templating engines such as Jinja2 or Go templates are excellent for HTML templating. But when combined in a configuration language, they become difficult for both humans and tools to maintain and analyze. In all of these cases, this pitfall leaves us with a complex esoteric “language” that isn’t suited to tooling.
-->

流行的 YAML + Jinja 解决方案也有缺点。简单的纯数据格式，如 XML、JSON、YAML 和文本格式的协议缓冲区是纯数据用例的绝佳选择。<a id="ref-idm140087953700496"></a><a id="ref-idm140087953704704"></a>同样，Jinja2 或 Go 模板等文本模板引擎非常适合 HTML 模板。但是，当在配置语言中结合起来时，人类和工具都难以维护和分析。在所有这些情况下，这个陷阱给我们留下了一个复杂的深奥“语言”，不适合工具。

<!-- English original
<a id="ref-pitfall_2_designing_accidental_or_ad_hoc"></a>
-->

<a id="ref-pitfall_2_designing_accidental_or_ad_hoc"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Pitfall 2: Designing Accidental or Ad Hoc Language Features
-->

### 陷阱二：无意中引入语言特性或临时拼凑特性

<!-- English original
SREs typically feel configuration usability problems when operating systems at scale.<a id="ref-idm140087953693968"></a> A new language won’t have good tooling support (IDE support, good linters), and developing custom tooling is painful if the language has undocumented or esoteric semantics.<a id="ref-idm140087953695328"></a>
-->

SRE 通常在大规模操作系统时会遇到配置可用性问题。<a id="ref-idm140087953693968"></a> 一种新的语言将没有良好的工具支持（IDE 支持、良好的 linters），如果该语言具有未记录或深奥的语义，开发自定义工具会很痛苦。<a id="ref-idm140087953695328"></a>

<!-- English original
Adding ad hoc programming language features to a simple config format over time might create a feature-complete solution, but ad hoc languages are more complex and usually have less expressive power than their formally designed equivalents. They also risk developing gotchas and idiosyncrasies because their authors couldn’t consider the interaction between features ahead of time.
-->

随着时间的推移，将 Ad Hoc 编程语言功能添加到简单的配置格式可能会创建一个功能完整的解决方案，但 Ad Hoc 语言更复杂，并且通常比正式设计的等效语言具有更少的表达能力。他们还冒着发展陷阱和特质的风险，因为他们的作者无法提前考虑功能之间的交互。

<!-- English original
Instead of hoping your configuration system won’t grow complex enough to need simple programming constructs, it’s better to consider these requirements at the initial design phase.
-->

与其希望你的配置系统不会变得足够复杂而需要简单的编程结构，不如在初始设计阶段考虑这些要求。

<!-- English original
<a id="ref-pitfall_3_building_too_much_domain_specif"></a>
-->

<a id="ref-pitfall_3_building_too_much_domain_specif"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Pitfall 3: Building Too Much Domain-Specific Optimization
-->

### 陷阱三：过度针对特定领域优化

<!-- English original
The smaller the user base is for a new domain-specific solution, the longer you have to wait to accumulate enough users to justify building tooling.<a id="ref-idm140087953689200"></a><a id="ref-idm140087953689984"></a> Engineers are unwilling to spend time understanding the language properly because it has little applicability outside this domain. Learning resources like [Stack Overflow](https://stackoverflow.com/) are less likely to be available.
-->

用户群越小，针对新的特定领域解决方案，你需要等待的时间就越长，以证明构建工具的合理性。<a id="ref-idm140087953689200"></a><a id="ref-idm140087953689984"></a> 工程师不愿意花时间正确理解语言，因为它在这个领域之外几乎没有适用性。像 [Stack Overflow](https://stackoverflow.com/) 这样的学习资源不太可能可用。

<!-- English original
<a id="ref-pitfall_4_interleaving_quotation_markconf"></a>
-->

<a id="ref-pitfall_4_interleaving_quotation_markconf"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Pitfall 4: Interleaving “Configuration Evaluation” with “Side Effects”
-->

### 陷阱四：把配置求值与副作用混在一起

<!-- English original
Side effects include either making changes to external systems, or consulting out-of-band data sources (DNS, VM IDs, latest build versions) during configuration runs.<a id="ref-idm140087953681472"></a><a id="ref-idm140087953680800"></a>
-->

副作用包括对外部系统进行更改，或在配置运行期间咨询带外数据源（DNS、VM ID、最新版本）。<a id="ref-idm140087953681472"></a><a id="ref-idm140087953680800"></a>

<!-- English original
Systems that allow these side effects <em>violate hermeticity,</em> and also prevent the <em>separation of config from data.</em> In an extreme case, it is impossible to debug your config without spending money by reserving cloud resources. In order to allow separation of config and data, first evaluate the config, then make the resulting data available to the user to analyze, and only then allow for side effects.
-->

允许这些副作用 <em>的系统违反了封闭性，</em> 并防止 <em>配置与数据的分离。</em> 在极端情况下，如果不花钱通过保留云资源，就不可能调试你的配置。为了允许配置和数据分离，首先评估配置，然后将生成的数据提供给用户进行分析，然后才允许副作用。

<!-- English original
<a id="ref-pitfall_5_using_an_existing_general_purpo"></a>
-->

<a id="ref-pitfall_5_using_an_existing_general_purpo"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### Pitfall 5: Using an Existing General-Purpose Scripting Language Like Python, Ruby, or Lua
-->

### 陷阱五：直接使用 Python、Ruby、Lua 等通用脚本语言

<!-- English original
This seems like a trivial way to avoid the first four pitfalls, but implementations that use a general-purpose scripting language are heavyweight and/or need intrusive sandboxing to ensure hermeticity. <a id="ref-idm140087953672480"></a><a id="ref-idm140087953673424"></a><a id="ref-idm140087953675184"></a><a id="ref-idm140087953670656"></a>Since general-purpose languages can access the local system, security considerations may also call for sandboxing.
-->

这似乎是避免前四个陷阱的简单方法，但使用通用脚本语言的实现是重量级的和/或需要侵入式沙箱来确保密封性。<a id="ref-idm140087953672480"></a><a id="ref-idm140087953673424"></a><a id="ref-idm140087953675184"></a><a id="ref-idm140087953670656"></a>由于通用语言可以访问本地系统，安全考虑也可能需要沙盒。

<!-- English original
Additionally, we can’t assume that the people maintaining configuration will be familiar with all of these languages.
-->

此外，我们不能假设维护配置的人会熟悉所有这些语言。

<!-- English original
The desire to avoid these pitfalls led to the development of reusable domain-specific languages (DSLs) for<a id="ref-idm140087953668688"></a> configuration, such as [HOCON](http://bit.ly/2xyUPRT), [Flabbergast](http://bit.ly/2kIuDec), [Dhall](http://bit.ly/2J9Bx6E), and [Jsonnet](http://jsonnet.org). We recommend using an existing DSL for configuration. Even if a DSL seems too powerful for your needs, you may need the additional functionality at some point, and you can always restrict the functionality of the language using an in-house style guide.
-->

避免这些陷阱的愿望导致了<a id="ref-idm140087953668688"></a>配置的可重复使用的领域特定语言（DSL）的开发，例如[HOCON](http://bit.ly/2xyUPRT)、[FLABBERGAST](http://bit.ly/2kIuDec)，[dhall](http://bit.ly/2J9Bx6E) 和 [Jsonnet](http://jsonnet.org)。我们建议使用现有的 DSL 进行配置。即使 DSL 似乎对你的需求来说太强大了，你也可能在某个时候需要额外的功能，并且你可以始终使用内部样式指南来限制语言的功能。

<!-- English original
> <a id="ref-a_very_quick_introduction_to_jsonnet"></a>
>
> **A Very Quick Introduction to Jsonnet**
>
> Jsonnet is a hermetic open source DSL that can be used as a library or command-line tool to provide configuration for any application. <a id="ref-idm140087953658800"></a>It is used widely both inside and outside Google.<sup><a id="ref-ch15fn2-marker"></a>[2](#ref-ch15fn2)</sup>
>
> The language is designed to be familiar to programmers: it uses Python-like syntax, object orientation, and functional constructs. It is an extension of JSON, meaning that a JSON file is simply a Jsonnet program that outputs itself. Jsonnet is more permissive with quotes and commas than JSON, and supports comments. More importantly, it adds computational constructs.
>
> While you don’t need to be particularly familiar with Jsonnet syntax to follow the rest of this chapter, spending just a few moments reading the [online tutorial](http://bit.ly/2xIUZWX) can help orient you.
-->

> <a id="ref-a_very_quick_introduction_to_jsonnet"></a>
>
> **对 Jsonnet 的快速介绍**
>
> Jsonnet 是一个封闭的开源 DSL，可用作库或命令行工具，为任何应用程序提供配置。<a id="ref-idm140087953658800"></a>它在 Google 内部和外部广泛使用。<sup><a id="ref-ch15fn2-marker"></a>[2](#ref-ch15fn2)</sup>
>
> 该语言旨在为程序员熟悉：它使用类似于 Python 的语法、面向对象和功能结构。它是 JSON 的扩展名，这意味着 JSON 文件只是一个输出自身的 Jsonnet 程序。Jsonnet 比 JSON 更宽容引号和逗号，并支持注释。更重要的是，它添加了计算结构。
>
> 虽然你不需要特别熟悉 Jsonnet 语法来遵循本章的其余部分，但只需花一些时间阅读 [在线教程](http://bit.ly/2xIUZWX) 就可以帮助你定位。

<!-- English original
> **Note**
>
> There is no dominant configuration language at Google or among our reader base, but we needed to choose <em>some</em> language that allows us to provide examples.<a id="ref-idm140087953656352"></a> This chapter uses Jsonnet to show practical examples of the recommendations we provide in [Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices).
>
> If you aren’t already committed to a particular configuration language and want to use Jsonnet, you can directly apply the examples in this chapter. In all cases, we’ve done our best to make it as easy as possible for you to abstract the underlying lesson from the code examples.
>
> Additionally, some of the examples explore concepts (like Turing completeness) that you might expect to find in a programming book. We have taken great care to dive only as deep as required to explain a subtlety that has actually bitten us in production. In most complex systems—and certainly with respect to configurations—the failures are at the edges.<a id="ref-idm140087953654416"></a>
-->

> **注意**
>
> 在 Google 或我们的读者群中没有主要的配置语言，但我们需要选择 <em>some</em> 的语言，以允许我们提供示例。<a id="ref-idm140087953656352"></a> 本章使用 Jsonnet 来展示我们在 [第 14 章](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) 中提供的建议的实际示例。
>
> 如果你还没有致力于特定的配置语言并想要使用 Jsonnet，你可以直接应用本章中的示例。在所有情况下，我们都已尽最大努力让你尽可能轻松地从代码示例中抽象出基础课程。
>
> 此外，一些示例探索了你可能希望在编程书中找到的概念（如图灵完整性）。我们非常小心地潜水，以解释在生产中实际咬住我们的微妙之处。在大多数复杂的系统中——当然是在配置方面——故障处于边缘。<a id="ref-idm140087953654416"></a>

<!-- English original
<a id="ref-integrating_a_configuration_language"></a>
-->

<a id="ref-integrating_a_configuration_language"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
## Integrating a Configuration Language
-->

## 集成配置语言

<!-- English original
This section uses Jsonnet to discuss how to integrate a configuration language with the application you need to<a id="ref-idm140087953643888"></a> configure, but <a id="ref-idm140087953646176"></a>the same techniques also transfer to other configuration languages.
-->

本节使用 Jsonnet 讨论如何将配置语言与你需要<a id="ref-idm140087953643888"></a> 配置的应用程序集成，但<a id="ref-idm140087953646176"></a>同样的技术也转移到其他配置语言中。

<!-- English original
<a id="ref-generating_config_in_specific_formats"></a>
-->

<a id="ref-generating_config_in_specific_formats"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Generating Config in Specific Formats
-->

### 生成特定格式的配置

<!-- English original
A configuration language might natively output in the correct format. For example, Jsonnet outputs JSON, which is compatible with many applications.<a id="ref-idm140087953641824"></a><a id="ref-idm140087953640096"></a> JSON is also sufficient for consumers of languages that extend<a id="ref-idm140087953637456"></a> JSON, such as JavaScript, <a id="ref-idm140087953638240"></a>YAML, or [HashiCorp’s Configuration Language](https://github.com/hashicorp/hcl). If this is your situation, you don’t need to perform any further integration work.<a id="ref-idm140087953633952"></a>
-->

配置语言可能以正确的格式本地输出。例如，Jsonnet 输出 JSON，它与许多应用程序兼容。<a id="ref-idm140087953641824"></a><a id="ref-idm140087953640096"></a> 对于扩展<a id="ref-idm140087953637456"></a> JSON 的语言的消费者，如 JavaScript、<a id="ref-idm140087953638240"></a>YAML 或[HashiCorp 的配置语言](https://github.com/hashicorp/hcl)，JSON 也就足够了。如果这是你的情况，你不需要执行任何进一步的集成工作。<a id="ref-idm140087953633952"></a>

<!-- English original
For other configuration formats that are not natively supported:
-->

对于不受本地支持的其他配置格式：

<!-- English original
1. You need to find a way to represent configuration data within the configuration language. Usually, this is not hard because configuration values like maps, lists, strings, and other primitive values are generic and available in all languages.
2. Once this data is represented in the config language, you can use the constructs of that language to reduce duplication (and thus, toil).
3. You need to write (or reuse) a serialization function for the necessary output format. For example, the Jsonnet standard library has functions for outputting INI and XML from its internal JSON-like representation. <a id="ref-idm140087953628096"></a>If configuration data resists representation within the configuration language (for example, a Bash script), you can use basic string templating techniques as a last resort. You can find practical examples at [<em>http://bit.ly/2La0zDe</em>](http://bit.ly/2La0zDe).
-->

1. 你需要找到一种在配置语言中表示配置数据的方法。通常，这并不难，因为映射、列表、字符串和其他原始值等配置值是通用的，并且在所有语言中都可用。
2. 一旦以配置语言表示此数据，你就可以使用该语言的结构来减少重复（因此，琐碎事务）。
3. 你需要为必要的输出格式编写（或重用）序列化函数。例如，Jsonnet 标准库具有从其内部类似 JSON 表示形式输出 INI 和 XML 的函数。<a id="ref-idm140087953628096"></a>如果配置数据无法在配置语言（例如，bash 脚本）中表示，则可以将基本的字符串模板技术作为最后的手段。你可以在 [<em>http://bit.ly/2La0zDe</em>](http://bit.ly/2La0zDe) 找到实际示例。

<!-- English original
<a id="ref-driving_multiple_applications"></a>
-->

<a id="ref-driving_multiple_applications"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Driving Multiple Applications
-->

### 驱动多个应用程序

<!-- English original
Once you can drive arbitrary existing applications from the config language, you might be able to target several applications from the same config.<a id="ref-idm140087953629840"></a> If your applications use different config formats, you’ll need to perform some conversion work. Once you’re able to generate configuration in the necessary formats, you can easily unify, synchronize, and eliminate repetition across your entire config corpus. Given the prevalence of JSON and JSON-based formats, you may not even have to generate different formats—for example, this is true if you use a deployment architecture that uses [GCP Deployment Manager](http://bit.ly/2JkMq9f), [AWS Cloud Formation](https://amzn.to/2kFPkHF), or [Terraform](https://www.terraform.io/) for base infrastructure, plus Kubernetes for containers.
-->

一旦你可以从配置语言驱动任意现有应用程序，你就可以从同一配置中定位多个应用程序。<a id="ref-idm140087953629840"></a> 如果你的应用程序使用不同的配置格式，则需要执行一些转换工作。一旦你能够以必要的格式生成配置，你就可以轻松地统一、同步和消除整个配置语料库中的重复。鉴于基于 JSON 和 JSON 的格式的普遍存在，你甚至不必生成不同的格式——例如，如果你使用使用 [GCP Deployment Manager](http://bit.ly/2JkMq9f)、[AWS Cloud 形成](https://amzn.to/2kFPkHF)，或[Terraform](https://www.terraform.io/)用于基础基础设施，以及用于容器的 Kubernetes。

<!-- English original
At this point, you can:
-->

此时，你可以：

<!-- English original
- Output an Nginx web server configuration and a Terraform firewall configuration from a single Jsonnet evaluation that defines the port only once.
- Configure your monitoring dashboards, retention policies, and alert notification pipelines from the same files.
- Manage the performance tradeoff between VM startup scripts and disk image-building scripts by moving initialization commands from one list to another.
-->

- 从仅定义端口一次的 Jsonnet 评估中输出 Nginx Web 服务器配置和 Terraform 防火墙配置。
- 从相同的文件配置监控仪表盘、保留策略和告警通知流水线。
- 通过将初始化命令从一个列表移动到另一个列表，管理 VM 启动脚本和磁盘映像构建脚本之间的性能权衡。

<!-- English original
After you unite disparate configs in one place, you have many opportunities to refine and abstract the config. Configs can even be nested—for example, a [Cassandra config](https://cassandra.apache.org/) may be embedded inside the Deployment Manager config of its base infrastructure or inside a Kubernetes ConfigMap. A good configuration language can handle any awkward string quoting and generally make this operation natural and simple.
-->

在一处统一不同的配置后，你就有很多机会来完善和抽象配置。配置甚至可以嵌套——例如，[Cassandra Config](https://cassandra.apache.org/) 可以嵌入其基础基础设施的 Deployment Manager 配置中或 Kubernetes ConfigMap 中。一个好的配置语言可以处理任何尴尬的字符串引用，通常使这个操作自然而简单。

<!-- English original
To make it easy to write many different files for various applications, Jsonnet has a mode that expects config execution to yield a single JSON object that maps filenames to file content (formatted as needed). You can simulate this facility in other configuration languages by emitting a map from string to string and using a postprocessing step or wrapper script to write the files.
-->

为了方便为各种应用编写许多不同的文件，Jsonnet 有一种模式，希望配置执行会产生一个将文件名映射到文件内容的 JSON 对象（根据需要进行格式化）。你可以通过在字符串到字符串中发出映射并使用后处理步骤或包装脚本来编写文件，以其他配置语言来模拟此功能。

<!-- English original
<a id="ref-integrating_an_existing_application_kuber"></a>
-->

<a id="ref-integrating_an_existing_application_kuber"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
## Integrating an Existing Application: Kubernetes
-->

## 集成现有应用程序：Kubernetes

<!-- English original
Kubernetes makes for an interesting case study<a id="ref-ix_Kubint"></a> for a couple <a id="ref-ix_cfgintKub"></a>of reasons:
-->

Kubernetes 是一个有趣的案例研究<a id="ref-ix_Kubint"></a>，原因有几个<a id="ref-ix_cfgintKub"></a>：

<!-- English original
- Jobs running on Kubernetes need to be configured, and their configuration can become complex.
- Kubernetes does not come with a bundled configuration language (not even an ad hoc one, thankfully).
-->

- 需要配置在 Kubernetes 上运行的作业，它们的配置可能会变得复杂。
- Kubernetes 没有捆绑的配置语言（谢天谢地，它甚至不是一种特设语言）。

<!-- English original
Kubernetes users with minimally complex objects simply use YAML. Users with larger infrastructure extend their Kubernetes workflow with languages like Jsonnet to provide the abstraction facilities needed at that scale.
-->

具有最小复杂对象的 Kubernetes 用户只需使用 YAML。具有较大基础设施的用户使用 Jsonnet 等语言扩展了他们的 Kubernetes 工作流程，以提供所需的抽象设施。

<!-- English original
<a id="ref-what_kubernetes_provides"></a>
-->

<a id="ref-what_kubernetes_provides"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
### What Kubernetes Provides
-->

### Kubernetes 提供的功能

<!-- English original
Kubernetes is an open source system for orchestrating containerized workloads on a cluster of machines.<a id="ref-idm140087953601680"></a> Its API allows you to manage the containers themselves and many important details, such as communication between containers, communication in/out of the cluster, load balancing, storage, progressive rollout, and autoscaling. Each item of configuration <a id="ref-idm140087953602368"></a>is represented with a JSON object that can be managed via an API endpoint. The command-line tool kubectl lets you read these objects from disk and send them to the API.
-->

Kubernetes 是一个开源系统，用于在一组机器上编排容器化的工作负载。<a id="ref-idm140087953601680"></a> 它的 API 允许你管理容器本身和许多重要细节，例如容器之间的通信、集群中的通信、负载均衡、存储、渐进式卷展和自动扩缩容。配置 <a id="ref-idm140087953602368"></a> 的每个项目都由一个 JSON 对象表示，该对象可以通过 API 端点进行管理。命令行工具 kubectl 允许你从磁盘读取这些对象并将它们发送到 API。

<!-- English original
On disk, the JSON objects are actually encoded as YAML streams.<sup><a id="ref-ch15fn3-marker"></a>[3](#ref-ch15fn3)</sup> YAML is easily readable and converts easily to JSON via commonly available libraries. The out-of-the-box user experience involves writing YAML files that represent Kubernetes objects and running kubectl to deploy them to a cluster.<a id="ref-idm140087953600160"></a>
-->

在磁盘上，JSON 对象实际上被编码为 YAML 流。<sup><a id="ref-ch15fn3-marker"></a>[3](#ref-ch15fn3)</sup> YAML 易于阅读，并通过常用的库轻松转换为 JSON。开箱即用的用户体验涉及编写表示 Kubernetes 对象的 YAML 文件，并运行 kubectl 将它们部署到集群中。<a id="ref-idm140087953600160"></a>

<!-- English original
To learn about best practices for configuring Kubernetes, see the [Kubernetes documentation on that topic](http://bit.ly/2J4kqr5).
-->

要了解配置 Kubernetes 的最佳实践，请参阅有关该主题的 [Kubernetes 文档](http://bit.ly/2J4kqr5)。

<!-- English original
<a id="ref-example_kubernetes_config"></a>
-->

<a id="ref-example_kubernetes_config"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Example Kubernetes Config
-->

### Kubernetes 配置示例

<!-- English original
YAML, the user interface to Kubernetes configuration, provides some simple features like comments, and has a concise syntax that most people prefer to raw JSON. <a id="ref-idm140087953592880"></a><a id="ref-idm140087953591184"></a>However, YAML falls short when it comes to abstraction: it only provides anchors,<sup><a id="ref-ch15fn4-marker"></a>[4](#ref-ch15fn4)</sup> which are rarely useful in practice and are not supported by Kubernetes.
-->

YAML 是 Kubernetes 配置的用户界面，它提供了一些简单的功能，如注释，并且具有大多数人更喜欢原始 JSON 的简洁语法。<a id="ref-idm140087953592880"></a><a id="ref-idm140087953591184"></a>然而，YAML 在抽象方面做不到：它只提供锚点，<sup><a id="ref-ch15fn4-marker"></a>[4](#ref-ch15fn4)</sup>，这在实践中很少有用，不受 Kubernetes 支持。

<!-- English original
Suppose you want to replicate a Kubernetes object four times with different namespaces, labels, and other minor variations. Following the best practices of immutable infrastructure, you store the config of all four variants, duplicating the other identical aspects of the configuration. The following code snippet presents one variant (for the sake of brevity, we omit the other three files):
-->

假设你想使用不同的命名空间、标签和其他细微的变体复制 4 次 Kubernetes 对象。遵循不可变基础设施的最佳实践，你可以存储所有四个变体的配置，复制配置的其他相同方面。以下代码片段提供了一种变体（为简洁起见，我们省略了其他三个文件）：

<!-- English original
~~~
# example1.yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: guestbook
    tier: frontend
  name: frontend
  namespace: prod
spec:
  externalTrafficPolicy: Cluster
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: guestbook
    tier: frontend
  sessionAffinity: None
  type: NodePort
~~~
-->

~~~
# example1.yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: guestbook
    tier: frontend
  name: frontend
  namespace: prod
spec:
  externalTrafficPolicy: Cluster
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: guestbook
    tier: frontend
  sessionAffinity: None
  type: NodePort
~~~

<!-- English original
The variants are hard to read and maintain because the important differences are obscured.
-->

变体难以阅读和维护，因为重要的差异被掩盖了。

<!-- English original
<a id="ref-integrating_the_configuration_language"></a>
-->

<a id="ref-integrating_the_configuration_language"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Integrating the Configuration Language
-->

### 集成配置语言

<!-- English original
As discussed in [“Configuration-Induced Toil”](#ref-configuration_induced_toil), managing a large number of YAML files can take a significant amount of time.<a id="ref-idm140087953581552"></a><a id="ref-idm140087953582640"></a><a id="ref-idm140087953579008"></a> A configuration language can help simplify this task. The most straightforward approach is to emit a single Kubernetes object from each execution of Jsonnet, then pipe the resulting JSON directly into kubectl, which processes the JSON as if it’s YAML.<a id="ref-idm140087953579312"></a><a id="ref-idm140087953577312"></a> Alternatively, you could emit a YAML stream (a sequence of such objects<sup><a id="ref-ch15fn5-marker"></a>[5](#ref-ch15fn5)</sup>) or a single kubectl list object, or have Jsonnet emit multiple files from the same config. For further discussion, see the [Jsonnet website](http://bit.ly/2snCIcC).
-->

如[“配置诱导的琐碎事务”](#ref-configuration_induced_toil)中所述，管理大量的 YAML 文件可能需要大量时间。<a id="ref-idm140087953581552"></a><a id="ref-idm140087953582640"></a><a id="ref-idm140087953579008"></a> 配置语言可以帮助简化此任务。最直接的方法是从每次执行 Jsonnet 中发出一个 Kubernetes 对象，然后将生成的 JSON 直接传递到 kubectl 中，将 json 处理为 yaml。<a id="ref-idm140087953579312"></a><a id="ref-idm140087953577312"></a> 或者，你可以发出 YAML 流（这些对象的序列<sup><a id="ref-ch15fn5-marker"></a>[5](#ref-ch15fn5)</sup>）或单个 kubectl 列表对象，或者让 Jsonnet 发出来自同一配置的多个文件。有关进一步讨论，请参阅 [Jsonnet 网站](http://bit.ly/2snCIcC)。

<!-- English original
Developers should be aware that in general, YAML allows you to write configs that are not expressible in JSON (and therefore, can’t be generated by Jsonnet). YAML configs can contain exceptional IEEE floating-point values like NaN, or objects with nonstring fields like arrays, other objects, or null. In practice, these features are very rarely used, and Kubernetes doesn’t allow them because the config must be JSON-encoded when sent to the API.
-->

开发人员应该意识到，一般来说，YAML 允许你编写在 JSON 中无法表达的配置（因此无法由 Jsonnet 生成）。YAML 配置可以包含特殊的 IEEE 浮点值，如 NaN，或具有非字符串字段（如数组、其他对象或 NULL）的对象。实际上，这些功能很少使用，Kubernetes 不允许使用这些功能，因为在发送到 API 时，配置必须是 JSON 编码的。

<!-- English original
The following snippet shows what our example Kubernetes configuration would look like in Jsonnet:
-->

以下代码段显示了我们的示例 Kubernetes 配置在 Jsonnet 中的样子：

<!-- English original
~~~
// templates.libsonnet
{
  MyTemplate:: {
    local service = self,
    tier:: error 'Needs tier',
    apiVersion: 'v1',
    kind: 'Service',

    local selector_labels = { app: 'guestbook', tier: service.tier },

    metadata: {
      labels: selector_labels,
      name: 'guestbook-' + service.tier,
      namespace: 'default',
    },

    spec: {
      externalTrafficPolicy: 'Cluster',
      ports: [{
        port: 80,
        protocol: 'TCP',
        targetPort: 80,
      }],
      selector: selector_labels,
      sessionAffinity: 'None',
      type: 'NodePort',
    },
  },
}

// example1.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'frontend',
}

// example2.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'backend',
  metadata+: {
    namespace: 'prod',
  },
}

// example3.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'frontend',
  metadata+: {
    namespace: 'prod',
    labels+: { foo: 'bar' },
  },
}

// example4.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'backend',
}
~~~
-->

~~~
// templates.libsonnet
{
  MyTemplate:: {
    local service = self,
    tier:: error 'Needs tier',
    apiVersion: 'v1',
    kind: 'Service',

    local selector_labels = { app: 'guestbook', tier: service.tier },

    metadata: {
      labels: selector_labels,
      name: 'guestbook-' + service.tier,
      namespace: 'default',
    },

    spec: {
      externalTrafficPolicy: 'Cluster',
      ports: [{
        port: 80,
        protocol: 'TCP',
        targetPort: 80,
      }],
      selector: selector_labels,
      sessionAffinity: 'None',
      type: 'NodePort',
    },
  },
}

// example1.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'frontend',
}

// example2.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'backend',
  metadata+: {
    namespace: 'prod',
  },
}

// example3.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'frontend',
  metadata+: {
    namespace: 'prod',
    labels+: { foo: 'bar' },
  },
}

// example4.jsonnet
local templates = import 'templates.libsonnet';

templates.MyTemplate {
  tier: 'backend',
}
~~~

<!-- English original
Note the following:
-->

注意以下几点：

<!-- English original
- We express all four variants by instantiating an abstract template four times, but you could also use functional abstractions.
- While we use a separate Jsonnet file for each instance, you might also consolidate them in a single file.
- In the abstract template, the namespace defaults to `default` and the tier must be overridden.
- At first glance, the Jsonnet is slightly more verbose, but reduces toil as the number of template instantiations grows.
-->

- 我们通过四次实例化一个抽象模板来表达所有四个变体，但你也可以使用功能抽象。
- 我们为每个实例使用单独的 Jsonnet 文件时，也可以将它们合并到单个文件中。
- 在抽象模板中，命名空间默认为 `default`，层必须被覆盖。
- 乍一看，Jsonnet 的冗长稍微多一些，但是随着模板实例数量的增加，琐碎事务会减少。

<!-- English original
Within `MyTemplate`, the `local` keyword defines a variable `service`, which is initialized to `self` (a reference to the closest enclosing object). This allows you to refer to the object from within nested objects, where `self` is redefined.
-->

在 `MyTemplate` 中，`local` 关键字定义了一个变量 `service`，该变量初始化为 `self`（对最近的封闭对象的引用）。这允许你从嵌套对象中引用对象，其中 `self` 被重新定义。

<!-- English original
The `tier` field has two colons (rather than the regular JSON single colon) and is hidden (not output) in the generated JSON. Otherwise, Kubernetes will reject `tier` as an unrecognized field. Hidden fields can still be overridden and referenced—in this case, as `service.tier`.
-->

`tier` 字段有两个冒号（而不是普通的 JSON 单冒号），并在生成的 JSON 中隐藏（不输出）。否则，Kubernetes 将拒绝 `tier` 作为无法识别的字段。隐藏的字段仍然可以被覆盖和引用——在这种情况下，如`service.tier`。

<!-- English original
The template cannot be used by itself because referencing `service.tier` triggers the `error` construct, which raises a runtime error with the given text. To avoid the error, each instance of the template overrides the `tier` field with some other expression. In other words, this pattern expresses something similar to a pure virtual/abstract method.
-->

模板本身不能使用，因为引用 `service.tier` 触发了 `error` 结构，它会引发给定文本的运行时错误。为避免错误，模板的每个实例都使用其他表达式覆盖 `tier` 字段。换句话说，这种模式表达了类似于纯虚拟/抽象方法的东西。

<!-- English original
Using functions for abstraction means that config can only be parameterized. In contrast, templates allow you to override any field from the parent. As described in [Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices), while simplicity should be fundamental to your design, the ability to escape simplicity is important. <a id="ref-idm140087953553120"></a><a id="ref-idm140087953552832"></a>Template overrides provide a useful escape hatch to change specific details that might normally be considered too low-level. For example:
-->

使用抽象函数意味着配置只能被参数化。相反，模板允许你从父级覆盖任何字段。如[第 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) 章所述，虽然简单性应该是你设计的基础，但逃避简单性的能力很重要。<a id="ref-idm140087953553120"></a><a id="ref-idm140087953552832"></a>模板覆盖提供了一个有用的逃生舱口来更改通常被认为太低级别的特定细节。例如：

<!-- English original
~~~
templates.MyTemplate {
  tier: 'frontend',
  spec+: {
    sessionAffinity: 'ClientIP',
  },
}
~~~
-->

~~~
templates.MyTemplate {
  tier: 'frontend',
  spec+: {
    sessionAffinity: 'ClientIP',
  },
}
~~~

<!-- English original
Here’s a typical workflow to convert an existing<a id="ref-idm140087953546688"></a> template to Jsonnet:
-->

这是将现有的<a id="ref-idm140087953546688"></a>模板转换为 Jsonnet 的典型工作流程：

<!-- English original
1. Convert one of the YAML variants to JSON.
2. Run the resulting JSON through the Jsonnet formatter.
3. Manually add Jsonnet constructs to abstract and instantiate the code (as shown in the example).
-->

1. 将 YAML 变体之一转换为 JSON。
2. 通过 Jsonnet 格式化程序运行生成的 JSON。
3. 手动添加 Jsonnet 结构以抽象和实例化代码（如示例中所示）。

<!-- English original
The example showed how to remove duplication while retaining certain fields that were different. Using a configuration language becomes more compelling as differences become more subtle (e.g., strings are slightly different) or challenging to express (e.g., configuration has structural differences like additional elements in arrays, or the same difference applied across all elements of an array).
-->

该示例显示了如何在保留某些不同字段的同时删除重复。随着差异变得更加微妙（例如，字符串略有不同）或难以表达（例如，配置具有结构差异，如数组中的附加元素，或对数组的所有元素应用的相同差异），使用配置语言变得更加引人注目。

<!-- English original
In general, abstracting commonalities across different configurations promotes separation of concerns and has the same benefits as modularity in programming languages. You can take advantage of abstraction capabilities for a number of different use cases:
-->

一般来说，在不同配置中抽象共性促进了关注点的分离，并具有与编程语言中的模块化相同的好处。你可以利用许多不同的用例的抽象功能：

<!-- English original
- A single team might need to create multiple versions of their configuration that are <em>almost</em> (but not quite) the same—for example, when managing deployments across varied environments (prod/stage/dev/test), tuning deployments on different architectures, or adjusting capacity in different geographies.
- An organization might have an infrastructure team that maintains reusable components—API serving frameworks, cache servers, or MapReduces—that are used by the application teams. For each component, the infrastructure team can maintain a template that defines the Kubernetes objects needed to run that component at scale. Each application team can instantiate that template to add the particulars of their application.<a id="ref-idm140087953536480"></a><a id="ref-idm140087953531360"></a>
-->

- 单个团队可能需要创建其配置的多个版本，这些版本<em>几乎</em>（但不完全相同）——例如，在管理不同环境（prod/stage/dev/test）的部署时，调整不同架构上的部署，或者调整不同地区的容量。
- 一个组织可能有一个基础设施团队，它维护应用团队使用的可重用组件——API 服务框架、缓存服务器或 MapReduce。对于每个组件，基础设施团队可以维护一个模板，定义大规模运行该组件所需的 Kubernetes 对象。每个应用程序团队都可以实例化该模板以添加其应用程序的详细信息。<a id="ref-idm140087953536480"></a><a id="ref-idm140087953531360"></a>

<!-- English original
<a id="ref-integrating_custom_applications_left_pare"></a>
-->

<a id="ref-integrating_custom_applications_left_pare"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
## Integrating Custom Applications (In-House Software)
-->

## 集成自研应用程序

<!-- English original
If your infrastructure utilizes any custom applications (i.e., software developed in-house, as opposed to off-the-shelf solutions), then you can design those applications to coexist with a reusable configuration language.<a id="ref-ix_cfgintcusapp"></a> The suggestions in this section should improve the overall user configuration experience when you are writing config files or interacting with the generated config data (e.g., for debugging purposes, or when integrating with other tools). They should also simplify the application’s design and separate configuration from data.
-->

如果你的基础设施使用任何自定义应用程序（即，内部开发的软件，而不是现成的解决方案），那么你可以设计这些应用程序以与可重用的配置语言共存。<a id="ref-ix_cfgintcusapp"></a> 本节中的建议应改善你在编写配置文件或与生成的配置数据交互（例如，用于调试目的或与其他工具集成时）的整体用户配置体验。它们还应该简化应用程序的设计和与数据分离的配置。

<!-- English original
Your broad strategy for approaching custom applications should be to:
-->

你处理自定义应用程序的广泛策略应该是：

<!-- English original
- Let the config language handle what it’s designed for: the language aspect of the problem.
- Let your application handle all other functionality.
-->

- 让配置语言处理它的设计：问题的语言方面。
- 让你的应用程序处理所有其他功能。

<!-- English original
The following best practices include examples that use Jsonnet, but the same recommendations apply to other languages:<a id="ref-idm140087953532752"></a>
-->

以下最佳实践包括使用 Jsonnet 的示例，但同样的建议适用于其他语言：<a id="ref-idm140087953532752"></a>

<!-- English original
- Consume a single pure data file, and let the config language split the config into files using imports. This means the config language implementation only has to emit (and the application only has to consume) a single file. Also, since applications can combine files in different ways, this strategy explicitly and clearly delineates how the files are combined to form the application configuration.
- Represent collections of named entities using objects, where the field contains the object name and the value contains the rest of the entity. Avoid using an array of objects where each element<a id="ref-idm140087953519728"></a> has a name field.

  Bad JSON:

  ~~~
  [
    { "name": "cat", ... },
    { "name": "dog", ... }
  ]
  ~~~

  Good JSON:

  ~~~
  {
    "cat": { ... },
    "dog": { ... }
  }
  ~~~

  This strategy makes the collection (and individual animals) easier to extend, and you can reference entities by name (e.g., `animals.cat`) instead of referencing brittle indexes (e.g., `animals[0]`).
- Avoid grouping entities by type at the top level. Structure the JSON so that logically related configuration is grouped in the same subtree. This allows abstraction (at the config language level) to follow functional boundaries.

  Bad JSON:

  ~~~
  {
    "pots": { "pot1": { ... }, "pot2": { ... } },
    "lids": { "lid1": { ... }, "lid2": { ... } }
  }
  ~~~

  Good JSON:

  ~~~
  {
    "pot_assembly1": { "pot": { ... }, "lid": { ... } },
    "pot_assembly2": { "pot": { ... }, "lid": { ... } }
  }
  ~~~

  At the config language level, this strategy enables abstractions like the following:

  ~~~
  local kitchen = import 'kitchen.libsonnet';
  {
    pot_assembly1: kitchen.CrockPot,
    pot_assembly2: kitchen.SaucePan { pot+: { color: 'red' } },
  }
  ~~~
- Generally keep the data representation design simple:

  - Avoid embedding language features in the data representation (as mentioned in [“Pitfall 1: Failing to Recognize Configuration as a Programming Language Problem”](#ref-pitfall_1_failing_to_recognize_configurat)). These types of abstractions will be underpowered and only create confusion, since they force users to decide whether to use the abstraction features in the data representation or in the configuration language.
  - Don’t worry about overly verbose data representation. Solutions to reduce verbosity introduce complexity, and the problem can be managed in the configuration language.
  - Avoid interpreting custom string interpolation syntax, such as conditionals or placeholder references in strings, in your application. Sometimes interpretation is unavoidable—for example, when you need to describe actions that are performed after the pure data version of the config is generated (alerts, handlers, etc.). But otherwise, let the config language do as much of the language-level work as possible.
-->

- 使用单个纯数据文件，并让配置语言使用导入将配置拆分为文件。这意味着配置语言实现只需发出（应用程序只需使用）单个文件。此外，由于应用程序可以以不同的方式组合文件，因此该策略明确明确地描述了文件的组合方式以形成应用程序配置。
- 使用对象表示命名实体的集合，其中字段包含对象名称，值包含实体的其余部分。避免使用每个 element<a id="ref-idm140087953519728"></a> 具有 name 字段的对象数组。

  坏 JSON：

  ~~~
  [
    { "name": "cat", ... },
    { "name": "dog", ... }
  ]
  ~~~

  好 JSON：

  ~~~
  {
    "cat": { ... },
    "dog": { ... }
  }
  ~~~

  这种策略使集合（和单个动物）更容易扩展，你可以按名称（例如，`animals.cat`）而不是引用脆性索引（例如，`animals[0]`）来引用实体。
- 避免在顶层按类型对实体进行分组。将 JSON 结构化，以便将逻辑相关的配置分组在同一个子树中。这允许抽象（在配置语言级别）遵循功能边界。

  坏 JSON：

  ~~~
  {
    "pots": { "pot1": { ... }, "pot2": { ... } },
    "lids": { "lid1": { ... }, "lid2": { ... } }
  }
  ~~~

  好 JSON：

  ~~~
  {
    "pot_assembly1": { "pot": { ... }, "lid": { ... } },
    "pot_assembly2": { "pot": { ... }, "lid": { ... } }
  }
  ~~~

  在配置语言层面，此策略可实现如下抽象：

  ~~~
  local kitchen = import 'kitchen.libsonnet';
  {
    pot_assembly1: kitchen.CrockPot,
    pot_assembly2: kitchen.SaucePan { pot+: { color: 'red' } },
  }
  ~~~
- 通常保持数据表示设计简单：

  - 避免在数据表示中嵌入语言特征（如[“陷阱 1：无法将配置识别为编程语言问题”](#ref-pitfall_1_failing_to_recognize_configurat)）。这些类型的抽象将被不足并只会造成混淆，因为它们迫使用户决定是在数据表示中还是在配置语言中使用抽象特征。
  - 不要担心过于冗长的数据表示。减少冗长的解决方案引入了复杂性，并且可以用配置语言来管理问题。
  - 避免在应用程序中解释自定义字符串插值语法，例如字符串中的条件或占位符引用。有时解释是不可避免的——例如，当你需要描述在生成配置的纯数据版本（告警、处理程序等）之后执行的操作时。但除此之外，让配置语言尽可能多地完成语言级别的工作。

<!-- English original
As mentioned earlier, if you <em>can</em> remove configuration altogether, doing so is always your best option. Although the configuration language can hide the complexity of the underlying model by using templates with default values, the generated config data is not completely hidden—it may be processed by tools, inspected by humans, or loaded into config databases. For the same reason, don’t rely on the configuration language to fix inconsistent naming, plurals, or mistakes in the underlying model—fix them in the model itself. If you can’t fix inconsistencies in the model, it is better to live with them at the language level to avoid even more inconsistency.
-->

如前所述，如果你 <em>can</em> 完全删除配置，那么这样做始终是你的最佳选择。尽管配置语言可以通过使用具有默认值的模板来隐藏底层模型的复杂性，但生成的配置数据不是完全隐藏的——它可以通过工具进行处理、人工检查或加载到配置数据库中。出于同样的原因，不要依赖配置语言来修复基础模型中的不一致命名、复数或错误——在模型本身中修复它们。如果你无法修复模型中的不一致之处，最好在语言级别与它们一起生活以避免更多的不一致。

<!-- English original
In our experience, configuration changes tend to dominate outage root causes over time in a system (see our list of top causes of outages in [Appendix C](appendix-c-results-of-postmortem-analysis.md#ref-results_of_postmortem_analysis)). Validating your config changes is a key step to maintaining reliability. We recommend validating the generated config data immediately after configuration execution. Syntactic validation alone (i.e., checking whether JSON is parsable) won’t find many bugs. After generic schema validation, check properties that are specific to your application’s domain—for example, whether required fields are present, referenced filenames exist, and provided values are within allowed ranges.
-->

根据我们的经验，随着时间的推移，配置更改倾向于在系统中主导中断根本原因（请参阅我们在 [附录 C](appendix-c-results-of-postmortem-analysis.md#ref-results_of_postmortem_analysis) 中的主要中断原因列表）。验证你的配置更改是保持可靠性的关键步骤。我们建议在配置执行后立即验证生成的配置数据。单独的语法验证（即检查 JSON 是否可解析）不会发现很多错误。在通用模式验证之后，检查特定于应用程序域的属性——例如，是否存在必填字段、引用的文件名以及提供的值在允许的范围内。

<!-- English original
You can <a id="ref-idm140087953505856"></a>validate Jsonnet’s JSON with [JSONschema](http://json-schema.org/). For applications using [protocol buffers](http://bit.ly/2szjO1l), you can easily generate the canonical JSON form of these buffers from Jsonnet, and the protocol buffer implementation will validate during deserialization.<a id="ref-idm140087953498944"></a>
-->

你可以 <a id="ref-idm140087953505856"></a> 使用 [JsonSchema](http://json-schema.org/) 验证 Jsonnet 的 JSON。对于使用 [Protocol Buffers](http://bit.ly/2szjO1l) 的应用程序，你可以轻松地从 Jsonnet 生成这些缓冲区的规范 JSON 形式，并且协议缓冲区实现将在反序列化期间进行验证。<a id="ref-idm140087953498944"></a>

<!-- English original
No matter how you decide to validate, do not ignore unrecognized field names, as they may indicate a typo at the configuration language level. Jsonnet can mask fields that should not be output using the `::` syntax. It’s also a good idea to perform the same validation in a precommit hook.<a id="ref-idm140087953495712"></a>
-->

无论你决定如何验证，都不要忽略无法识别的字段名称，因为它们可能指示配置语言级别的错字。Jsonnet 可以使用 `::` 语法屏蔽不应输出的字段。在预提交挂钩中执行相同的验证也是一个好主意。<a id="ref-idm140087953495712"></a>

<!-- English original
<a id="ref-effectively_operating_a_configuration_sys"></a>
-->

<a id="ref-effectively_operating_a_configuration_sys"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
## Effectively Operating a Configuration System
-->

## 有效运维配置系统

<!-- English original
When implementing “configuration as code” in any language, <a id="ref-ix_cfgopsys"></a>we recommend following the discipline and processes that aid software engineering generally.
-->

在以任何语言实现“配置为代码”时，<a id="ref-ix_cfgopsys"></a>我们建议遵循有助于软件工程的一般学科和流程。

<!-- English original
<a id="ref-versioning"></a>
-->

<a id="ref-versioning"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Versioning
-->

### 版本管理

<!-- English original
Configuration languages usually trigger engineers to write libraries of templates and utility functions. <a id="ref-idm140087953488704"></a>Often, one team maintains <a id="ref-idm140087953487616"></a>these libraries, but many other teams may consume them. When you need to make a breaking change to the library, you have two choices:
-->

配置语言通常会触发工程师编写模板和实用程序函数的库。<a id="ref-idm140087953488704"></a> 通常，一支团队维护 <a id="ref-idm140087953487616"></a>这些库，但许多其他团队可能会消耗它们。当你需要对库进行重大更改时，你有两个选择：

<!-- English original
- Commit a global update of all client code, refactoring the code so that it still works (this may not be organizationally possible).
- Version the library so that different consumers can use different versions and migrate independently. Consumers who opt to use deprecated versions won’t get the benefits of the new versions and will incur technical debt—someday, they will have to refactor their code to use the new library.
-->

- 提交所有客户端代码的全局更新，重构代码以使其仍然有效（这可能在组织上不可能）。
- 版本库，以便不同的使用者可以使用不同的版本并独立迁移。选择使用弃用版本的消费者不会获得新版本的好处，并且会产生技术债务——总有一天，他们将不得不重构他们的代码以使用新的库。

<!-- English original
Most languages, including Jsonnet, do not provide any specific support for versioning; instead, you can easily use directories.<a id="ref-idm140087953483280"></a> For a practical example in Jsonnet, see the [ksonnet-lib repository](http://bit.ly/2snzCW0), where the version is the first component of the imported path:
-->

大多数语言（包括 Jsonnet）不提供任何特定的版本控制支持；相反，你可以轻松使用目录。<a id="ref-idm140087953483280"></a> 有关 Jsonnet 中的一个实际示例，请参阅 [ksonnet-lib 存储库](http://bit.ly/2snzCW0)，其中版本是导入路径的第一个组件：

<!-- English original
~~~
local k = import 'ksonnet.beta.2/k.libsonnet';
~~~
-->

~~~
local k = import 'ksonnet.beta.2/k.libsonnet';
~~~

<!-- English original
<a id="ref-source_control"></a>
-->

<a id="ref-source_control"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Source Control
-->

### 源码管理

<!-- English original
[Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) advocates keeping a historical record of config changes (including who made them) and ensuring that rollbacks are easy and reliable.<a id="ref-idm140087953476336"></a><a id="ref-idm140087953475088"></a> Checking configuration into source control brings all these capabilities, plus the ability to code review config changes.
-->

[第 14 章](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) 提倡保留配置更改（包括谁制作）的历史记录，并确保回滚简单可靠。<a id="ref-idm140087953476336"></a><a id="ref-idm140087953475088"></a> 将配置检查到源代码管理中带来了所有这些功能，以及对配置更改进行编码的能力。

<!-- English original
<a id="ref-tooling"></a>
-->

<a id="ref-tooling"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Tooling
-->

### 工具

<!-- English original
Consider how you will enforce style and lint your configurations, and investigate if there’s an editor plug-in that integrates these tools into your workflow. <a id="ref-idm140087953470464"></a>Your goals here are to maintain a consistent style across all authors, to improve readability, and to detect errors. Some editors support post-write hooks that can run formatters and other external tools for you. You can also use precommit hooks to run the same tools to ensure checked-in config is high quality.
-->

考虑你将如何强制执行样式和 lint 配置，并调查是否有将这些工具集成到你的工作流程中的编辑器插件。<a id="ref-idm140087953470464"></a>你在这里的目标是在所有作者之间保持一致的风格，提高可读性并检测错误。一些编辑器支持可以为你运行格式化程序和其他外部工具的后写挂钩。你还可以使用预提交挂钩运行相同的工具，以确保签入的配置是高质量的。

<!-- English original
<a id="ref-testing"></a>
-->

<a id="ref-testing"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
### Testing
-->

### 测试

<!-- English original
We recommend implementing unit tests for upstream template libraries.<a id="ref-idm140087953466288"></a><a id="ref-idm140087953466688"></a><a id="ref-idm140087953464160"></a> Make sure the libraries generate the expected concrete configuration when instantiated in various ways. Similarly, libraries of functions should include unit tests so they can be maintained with confidence.
-->

我们建议对上游模板库实施单元测试。<a id="ref-idm140087953466288"></a><a id="ref-idm140087953466688"></a><a id="ref-idm140087953464160"></a> 确保以各种方式实例化时库生成预期的具体配置。同样，函数库应该包括单元测试，以便可以自信地维护它们。

<!-- English original
In Jsonnet, you can <a id="ref-idm140087953461968"></a>write tests as Jsonnet files that:
-->

在 Jsonnet 中，你可以 <a id="ref-idm140087953461968"></a> 将测试写成 Jsonnet 文件：

<!-- English original
1. Import the library to be tested.
2. Exercise the library.
3. Use either the `assert` statement or the standard library `assertEqual` function to validate its output. The latter presents any mismatching values in its error messages.
-->

1. 导入要测试的库。
2. 锻炼图书馆。
3. 使用 `assert` 语句或标准库 `assertEqual` 函数来验证其输出。后者在其错误消息中显示任何不匹配的值。

<!-- English original
The following example tests the `joinName` function and `MyTemplate`:
-->

以下示例测试 `joinName` 函数和 `MyTemplate`：

<!-- English original
~~~
// utils_test.jsonnet
local utils = import 'utils.libsonnet';

std.assertEqual(utils.joinName(['foo', 'bar']), 'foo-bar') &&
std.assertEqual(utils.MyTemplate { tier: 'frontend' }, { ... })
~~~
-->

~~~
// utils_test.jsonnet
local utils = import 'utils.libsonnet';

std.assertEqual(utils.joinName(['foo', 'bar']), 'foo-bar') &&
std.assertEqual(utils.MyTemplate { tier: 'frontend' }, { ... })
~~~

<!-- English original
For larger test suites, you can take advantage of a [more comprehensive unit test framework developed by Jsonnet community members](http://bit.ly/2xzbOTZ). You can use this framework to define and run suites of tests in a structured manner—for example, to report the set of all failing tests instead of aborting execution at the first failing assertion.<a id="ref-idm140087953450672"></a>
-->

对于较大的测试套件，你可以利用 Jsonnet 社区成员开发的 [更全面的单元测试框架](http://bit.ly/2xzbOTZ)。你可以使用此框架以结构化的方式定义和运行测试套件，例如，报告所有失败测试的集合，而不是在第一个失败断言时中止执行。<a id="ref-idm140087953450672"></a>

<!-- English original
<a id="ref-when_to_evaluate_configuration"></a>
-->

<a id="ref-when_to_evaluate_configuration"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
## When to Evaluate Configuration
-->

## 何时对配置求值

<!-- English original
Our critical properties include <em>hermeticity</em>; that is, configuration languages must generate the same config data regardless of where or when they execute.<a id="ref-ix_cfgeval"></a> As described in [Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) a system can be hard or impossible to roll back if it depends on resources that can change outside of its hermetic environment.<a id="ref-ix_Jsonnet"></a> Generally, hermeticism means that Jsonnet code is always interchangeable with the expanded JSON it represents. Accordingly, you can generate JSON from Jsonnet at any time between when the Jsonnet is updated and when you need the JSON—even each time you need the JSON.
-->

我们的关键特性包括 <em>封闭性</em>；也就是说，无论何时或何时执行，配置语言都必须生成相同的配置数据。<a id="ref-ix_cfgeval"></a> 如[第 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices) 章所述，如果系统依赖于可以在其密封环境之外变化的资源，它可能很难或不可能回滚。<a id="ref-ix_Jsonnet"></a> 一般来说，Hermeticism 意味着 Jsonnet 代码始终与它所代表的扩展 JSON 互换。因此，你可以在 Jsonnet 更新到需要 JSON 之间的任何时间从 Jsonnet 生成 json ——即使每次需要 json 时也是如此。

<!-- English original
We recommend storing configuration in version control. Then your earliest opportunity to validate the config is before check-in. At the other extreme, an application can evaluate the config when it needs the JSON data. As a middle-of-the-road option, you can evaluate at build time. Each of these options has various tradeoffs, and you should optimize according to the specifics of your use case.
-->

我们建议将配置存储在版本控制中。然后，你最早验证配置的机会是在办理登机手续之前。在另一个极端，应用程序可以在需要 JSON 数据时评估配置。作为中路选项，你可以在构建时进行评估。这些选项中的每一个都有各种权衡，你应该根据用例的具体情况进行优化。

<!-- English original
<a id="ref-very_early_checking_in_the_json"></a>
-->

<a id="ref-very_early_checking_in_the_json"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Very Early: Checking in the JSON
-->

### 尽早求值：将 JSON 文件提交到代码库

<!-- English original
You can generate JSON from the Jsonnet code before<a id="ref-idm140087953438848"></a> checking both in to version control. The typical workflow is as follows:
-->

你可以从<a id="ref-idm140087953438848"></a> 之前的 Jsonnet 代码中生成 JSON，将两者都检入到版本控制中。典型的工作流程如下：

<!-- English original
1. Modify the Jsonnet files.
2. Run the Jsonnet command-line tool (perhaps wrapped in a script) to regenerate JSON files.
3. Use a precommit hook to ensure that the Jsonnet code and JSON output are always consistent.
4. Package everything into a pull request for a code review.
-->

1. 修改 Jsonnet 文件。
2. 运行 Jsonnet 命令行工具（可能包装在脚本中）以重新生成 JSON 文件。
3. 使用预提交挂钩来确保 Jsonnet 代码和 json 输出始终保持一致。
4. 将所有内容打包成用于代码审查的拉取请求。

<!-- English original
<a id="ref-pros"></a>
-->

<a id="ref-pros"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Pros
-->

#### 优点

<!-- English original
- The reviewer can sanity-check the concrete changes—for example, a refactoring should not affect the generated JSON at all.
- You can inspect line annotations by multiple authors across different versions at both the generated and abstracted level. This is useful for auditing changes.
- You don’t need to run Jsonnet at runtime, which can help to limit complexity, binary size, and/or risk exposure.
-->

- 审阅者可以合理地检查具体的变化——例如，重构不应该影响生成的 JSON。
- 你可以在生成的和抽象的级别上检查不同版本中多个作者的行注释。这对于审计更改很有用。
- 你不需要在运行时运行 Jsonnet，这有助于限制复杂性、二进制大小和/或风险暴露。

<!-- English original
<a id="ref-cons"></a>
-->

<a id="ref-cons"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Cons
-->

#### 缺点

<!-- English original
- The generated JSON is not necessarily readable—for example, if it embeds long strings.
- The JSON may not be suitable for checking into version control for other reasons—for example, if it’s too large or contains secrets.
- Merge conflicts may arise if many concurrent edits to separate Jsonnet files converge to a single JSON file.
-->

- 生成的 JSON 不一定是可读的——例如，如果它嵌入长字符串。
- JSON 可能不适合出于其他原因检查版本控制，例如，如果它太大或包含秘密。
- 如果对单独的 Jsonnet 文件进行许多并发编辑会收敛到单个 JSON 文件，则可能会出现合并冲突。

<!-- English original
<a id="ref-middle_of_the_road_evaluate_at_build_time"></a>
-->

<a id="ref-middle_of_the_road_evaluate_at_build_time"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Middle of the Road: Evaluate at Build Time
-->

### 折中方案：在构建时求值

<!-- English original
You can avoid checking JSON into source control by running the Jsonnet command-line utility at build time and embedding the generated JSON into the release artifact (e.g., as a tarball).<a id="ref-idm140087953420864"></a> The application code simply reads the JSON file from disk at initialization time. If you’re using Bazel, you can easily achieve this using the [Jsonnet Bazel rules](http://bit.ly/2xz0QxH). At Google, we commonly favor this approach because of the pros listed next.
-->

你可以通过在构建时运行 Jsonnet 命令行实用程序并将生成的 JSON 嵌入到释放工件中（例如，作为 tarball）来避免将 JSON 检查到源代码控制中。<a id="ref-idm140087953420864"></a> 应用程序代码只是在初始化时从磁盘中读取 JSON 文件。如果你使用的是 Bazel，你可以使用 [Jsonnet Bazel 规则](http://bit.ly/2xz0QxH) 轻松实现这一点。在 Google，我们通常喜欢这种方法，因为接下来列出了专业人士。

<!-- English original
<a id="ref-pros-id00075"></a>
-->

<a id="ref-pros-id00075"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Pros
-->

#### 优点

<!-- English original
- You have the ability to control runtime complexity, binary size, and risk exposure without having to rebuild the JSON files in each pull request.
- There’s no risk of desynchronization between originating Jsonnet code and resulting JSON.
-->

- 你可以控制运行时复杂度、二进制大小和风险暴露，而无需在每个拉取请求中重建 JSON 文件。
- 原始 Jsonnet 代码和生成的 JSON 之间没有同步的风险。

<!-- English original
<a id="ref-cons-id00076"></a>
-->

<a id="ref-cons-id00076"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Cons
-->

#### 缺点

<!-- English original
- The build is more complex.
- It’s harder to evaluate the concrete change during code review.
-->

- 构建更复杂。
- 在代码审查期间评估具体变化更难。

<!-- English original
<a id="ref-late_evaluate_at_runtime"></a>
-->

<a id="ref-late_evaluate_at_runtime"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Late: Evaluate at Runtime
-->

### 延后求值：在运行时求值

<!-- English original
Linking the Jsonnet library allows the application itself to interpret<a id="ref-idm140087953407168"></a> the config at any time, yielding an in-memory representation of the generated JSON config.
-->

链接 Jsonnet 库允许应用程序本身随时解释 <a id="ref-idm140087953407168"></a> 配置，从而产生生成的 JSON 配置的内存表示。

<!-- English original
<a id="ref-pros-id00077"></a>
-->

<a id="ref-pros-id00077"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
#### Pros
-->

#### 优点

<!-- English original
- It’s simpler, as you don’t need a prior evaluation.
- You gain the ability to evaluate Jsonnet code provided by the user during execution.
-->

- 它更简单，因为你不需要事先评估。
- 你可以在执行期间评估用户提供的 Jsonnet 代码。

<!-- English original
<a id="ref-cons-id00078"></a>
-->

<a id="ref-cons-id00078"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
#### Cons
-->

#### 缺点

<!-- English original
- Any linked library increases the footprint and risk exposure.
- Configuration bugs may be discovered at runtime, which is too late.
- If the Jsonnet code is untrusted, you must take special care. (We discuss why in [“Guarding Against Abusive Configuration”](#ref-guarding_against_abusive_configuration).)
-->

- 任何链接的图书馆都会增加占地面积和风险暴露。
- 运行时可能会发现配置错误，这为时已晚。
- 如果 Jsonnet 代码不受信任，你必须特别小心。（我们在[“防范滥用配置”中讨论了为什么](#ref-guarding_against_abusive_configuration)。）

<!-- English original
To follow our running example, when should you run Jsonnet if you’re generating Kubernetes objects?
-->

按照我们运行的示例，如果要生成 Kubernetes 对象，应该何时运行 Jsonnet？

<!-- English original
The answer depends on your implementation. If you’re building something like ksonnet (a client-side command-line tool that runs Jsonnet code from the local filesystem), the easiest solution is to link the Jsonnet library into the tool and evaluate the Jsonnet in process. Doing so is safe because code runs on the author’s own machine.
-->

答案取决于你的实施。如果你正在构建类似 ksonnet（从本地文件系统运行 Jsonnet 代码的客户端命令行工具），最简单的解决方案是将 Jsonnet 库链接到该工具并评估 Jsonnet 进程中。这样做是安全的，因为代码在作者自己的机器上运行。

<!-- English original
[Box.com](http://Box.com)’s infrastructure uses Git hooks to push configuration changes to production. To avoid executing Jsonnet on the server, the Git hooks act on generated JSON that’s kept in the repository. For a deployment management daemon like Helm or Spinnaker, your only choice is to evaluate the Jsonnet on the server at runtime (with the caveats described in the next section).<a id="ref-idm140087953394544"></a><a id="ref-idm140087953392608"></a>
-->

[Box.com](http://Box.com) 的基础设施使用 Git Hooks 将配置更改推送到生产中。为了避免在服务器上执行 Jsonnet，git 钩子作用于保存在存储库中的生成的 json。对于像 Helm 或 Spinnaker 这样的部署管理守护程序，你唯一的选择是在运行时评估服务器上的 Jsonnet（在下一节中描述了警告）。<a id="ref-idm140087953394544"></a><a id="ref-idm140087953392608"></a>

<!-- English original
<a id="ref-guarding_against_abusive_configuration"></a>
-->

<a id="ref-guarding_against_abusive_configuration"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
## Guarding Against Abusive Configuration
-->

## 防范配置滥用

<!-- English original
Unlike long-running services, configuration execution should quickly terminate with the resulting config. Unfortunately, due to bugs or deliberate attacks, configuration may take an arbitrary amount of CPU time or memory.<a id="ref-idm140087953386224"></a><a id="ref-idm140087953384896"></a> To illustrate why, consider the following nonterminating Jsonnet program:
-->

与长期运行的服务不同，配置执行应使用生成的配置快速终止。不幸的是，由于错误或故意攻击，配置可能占用任意数量的 CPU 时间或内存。<a id="ref-idm140087953386224"></a><a id="ref-idm140087953384896"></a> 为了说明原因，请考虑以下非终止 Jsonnet 程序：

<!-- English original
~~~
local f(x) = f(x + 1); f(0)
~~~
-->

~~~
local f(x) = f(x + 1); f(0)
~~~

<!-- English original
A program that uses unbounded memory is similar:
-->

使用无限制内存的程序类似：

<!-- English original
~~~
local f(x) = f(x + [1]); f([])
~~~
-->

~~~
local f(x) = f(x + [1]); f([])
~~~

<!-- English original
You can write equivalent examples using objects instead of functions, or in other configuration languages.
-->

你可以使用对象而不是函数或其他配置语言编写等效示例。

<!-- English original
You might try to avoid overconsuming resources by restricting the language so that it is no longer [Turing complete](http://bit.ly/2J4jgfi). However, enforcing that all configurations terminate doesn’t necessarily prevent overconsuming resources. It’s easy to write a program that consumes enough time or memory to be practically nonterminating. For example:
-->

你可能会尝试通过限制语言来避免过度消耗资源，使其不再 [turing Complete](http://bit.ly/2J4jgfi)。但是，强制所有配置终止并不一定能防止过度消耗资源。编写一个消耗足够的时间或内存的程序几乎是非终止的程序是很容易的。例如：

<!-- English original
~~~
local f(x) = if x == 0 then [] else [f(x - 1), f(x - 1)]; f(100)
~~~
-->

~~~
local f(x) = if x == 0 then [] else [f(x - 1), f(x - 1)]; f(100)
~~~

<!-- English original
In fact, [such programs exist](http://bit.ly/2szYkl5) even with simple config formats like XML and YAML.
-->

事实上，[即使使用 XML 和 YAML 等简单的配置格式，也存在这样的程序](http://bit.ly/2szYkl5)。

<!-- English original
In practice, the risk of these scenarios depends on the situation. On the less problematic side, suppose a command-line tool uses Jsonnet to build Kubernetes objects and then deploys those objects.<a id="ref-idm140087953377632"></a> In this case, the Jsonnet code is trusted: accidents that produce nontermination are rare, and you can use Ctrl-C to mitigate them. Accidental memory exhaustion is extremely unlikely. At the other extreme, with a service like Helm or Spinnaker, which accepts arbitrary config code from an end user and evaluates it in a request handler, you must be very careful to avoid DOS attacks that might tie up request handlers or exhaust memory.
-->

在实践中，这些情况的风险取决于情况。在问题较少的方面，假设一个命令行工具使用 Jsonnet 来构建 Kubernetes 对象，然后部署这些对象。<a id="ref-idm140087953377632"></a> 在这种情况下，Jsonnet 代码是可信的：产生非终止的事故很少见，你可以使用 Ctrl-C 来缓解它们。意外的内存耗尽是极不可能的。在另一个极端，使用像 Helm 或 Spinnaker 这样的服务，它接受来自最终用户的任意配置代码并在请求处理程序中对其进行评估，你必须非常小心地避免可能束缚请求处理程序或耗尽内存的 DOS 攻击。

<!-- English original
If you evaluate untrusted Jsonnet code in a request handler, you can avoid such attacks by sandboxing the Jsonnet execution. One easy strategy is to use a separate process and `ulimit` (or its non-UNIX equivalent).<a id="ref-idm140087953373520"></a> Typically, you need to fork to the command-line executable instead of linking the Jsonnet library. As a result, programs that do not complete within given resources fail safely and inform the end user. For additional defense against C++ memory exploits, you can use the native Go implementation of Jsonnet.
-->

如果你在请求处理程序中评估不受信任的 Jsonnet 代码，则可以通过对 Jsonnet 执行进行沙盒来避免此类攻击。一种简单的策略是使用单独的过程和 `ulimit`（或其非 UNIX 等价物）。<a id="ref-idm140087953373520"></a> 通常，你需要分叉到命令行可执行文件，而不是链接 Jsonnet 库。结果，在给定资源内未完成的程序安全地失败并通知最终用户。为了对 C++ 内存漏洞进行额外的防御，你可以使用 Jsonnet 的本机 Go 实现。

<!-- English original
<a id="ref-conclusion-id00079"></a>
-->

<a id="ref-conclusion-id00079"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Whether you use Jsonnet, adopt another configuration language, or develop your own, we hope that you can apply these best practices to manage the complexity and operational load required to configure your production system with confidence.
-->

无论你使用 Jsonnet、采用另一种配置语言还是开发自己的配置语言，我们都希望你可以应用这些最佳实践来管理自信地配置生产系统所需的复杂性和操作负荷。

<!-- English original
At a minimum, the critical properties of a configuration language are good <em>tooling</em>, <em>hermetic</em> configurations, and <em>separation of configuration and data</em>.
-->

至少，配置语言的关键属性是良好的<em>工具</em>、<em>Hermetic</em>配置和<em>配置和数据的分离</em>。

<!-- English original
Your system may not be complex enough to need a configuration language. Transitioning to a domain-specific language like Jsonnet is a strategy to consider when your complexity increases. Doing so will allow you to provide a consistent and well-structured interface, and will free up your SRE team’s time to work on other important projects.
-->

你的系统可能不够复杂，无法使用配置语言。过渡到像 Jsonnet 这样的特定领域的语言是当你的复杂性增加时要考虑的策略。这样做将使你能够提供一致且结构良好的界面，并节省你的 SRE 团队在其他重要项目上工作的时间。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch15fn1"></a><sup>[1](#ref-ch15fn1-marker)</sup> Note that you may be able to write software to convert your old configuration language to the new language; however, if your original source language is nonstandard or broken, this isn’t a viable option.
-->

<a id="ref-ch15fn1"></a><sup>[1](#ref-ch15fn1-marker)</sup> 请注意，你可以编写软件来将你的旧配置语言转换为新语言；但是，如果你的原始源语言是非标准的或损坏的，这不是一个可行的选择。

<!-- English original
<a id="ref-ch15fn2"></a><sup>[2](#ref-ch15fn2-marker)</sup> While fields from computational biology to video games use Jsonnet, the most enthusiastic adopters are from the Kubernetes community. Box.com uses Jsonnet to describe the workloads that run on their Kubernetes-based internal infrastructure platform. Databricks and Bitnami also use the language extensively.
-->

<a id="ref-ch15fn2"></a><sup>[2](#ref-ch15fn2-marker)</sup> 虽然从计算生物学到视频游戏的领域使用 Jsonnet，但最热情的采用者来自 Kubernetes 社区。Box.com 使用 Jsonnet 来描述在其基于 Kubernetes 的内部基础设施平台上运行的工作负载。Databricks 和 Bitnami 也广泛使用该语言。

<!-- English original
<a id="ref-ch15fn3"></a><sup>[3](#ref-ch15fn3-marker)</sup> A YAML stream is a file that contains many YAML documents separated by `"---"`.
-->

<a id="ref-ch15fn3"></a><sup>[3](#ref-ch15fn3-marker)</sup> YAML 流是一个文件，其中包含 `"---"` 分隔的许多 YAML 文档。

<!-- English original
<a id="ref-ch15fn4"></a><sup>[4](#ref-ch15fn4-marker)</sup> YAML Specification §6.9.2.
-->

<a id="ref-ch15fn4"></a><sup>[4](#ref-ch15fn4-marker)</sup> YAML 规范 §6.9.2。

<!-- English original
<a id="ref-ch15fn5"></a><sup>[5](#ref-ch15fn5-marker)</sup> In the YAML specification, <em>objects</em> are known as <em>documents</em>.
-->

<a id="ref-ch15fn5"></a><sup>[5](#ref-ch15fn5-marker)</sup> 在 YAML 规范中，<em>objects</em> 被称为 <em>文档</em>。
