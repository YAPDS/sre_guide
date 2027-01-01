{
  "title": "10. 从时间序列数据发出实用警报",
  "heading": "第 10 章 从时间序列数据发出实用警报",
  "weight": 16,
  "slug": "practical-alerting",
  "previous": "10-00-part-iii-practices",
  "following": "11-being-on-call",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/ch10.html"
}

<a id="chapter_borgmon"></a>

> 本作品已使用人工智能进行翻译。欢迎您提供反馈和意见：[translation-feedback@oreilly.com](mailto:translation-feedback@oreilly.com)

作者：Jamie Wilkinson

编辑：Kavita Guliani

> 愿问询源源不断，传呼机保持沉默。
>
> 传统 SRE 的祝福

<a id="idm46158849477656"></a>监控是<em>生产需求层次结构</em>的底层，是运行稳定服务的基础。监控使服务所有者能够就服务变更的影响做出合理决策，将科学方法应用于事件响应，当然还能确保其存在的理由：衡量服务与业务目标的一致性（见<a href="../monitoring-distributed-systems/#chapter_monitoring">第 6 章</a>）。

无论一项服务是否得到 SRE 的支持，它都应该在与监控的共生关系中运行。  但是，SRE 肩负着 Google 生产的最终责任，因此他们对支持其服务的监控基础设施有着特别深入的了解。

<a id="idm46158849473896"></a>监控超大型系统具有挑战性，原因有以下几点：

<ul>
<li>
<p>分析的组件数量庞大</p>
</li>
<li>
<p>负责系统的工程师需要承受较低的维护负担</p>
</li>
</ul>

谷歌的监控系统不只是测量简单的指标，如未负载的欧洲网络服务器的平均响应时间；我们还需要了解这些响应时间在该地区所有网络服务器中的分布情况。有了这些知识，我们才能确定造成延迟尾部的因素。

<a id="idm46158849469064"></a>在我们的系统运行规模中，单机故障警报是不可接受的，因为此类数据过于嘈杂，无法采取行动。 相反，我们试图构建的系统能够抵御其所依赖系统的故障。  大型系统不需要管理许多单独的组件，而是应该设计成能够汇总信号并清除异常值。我们需要的监控系统既能为高级服务目标发出警报，又能保持一定的粒度，以便在需要时检查各个组件。

谷歌的监控系统经过 10 年的发展，从完全脱离趋势可视化显示的自定义脚本检查响应和警报的传统模式，转变为一种新的模式。这种新模式将收集时间序列作为监控系统的首要任务，并用丰富的语言将时间序列处理成图表和警报，从而取代了检查脚本。

<a id="idm46158849466440"></a>

### 博格门的崛起 {#section-1}

<a id="idm46158849465304"></a><a id="brgmn10"></a>在作业调度基础架构 Borg<a href="../bibliography/#Ver15">[Ver15]</a>于 2003 年创建后不久，一个新的监控系统--Borgmon- 应运而生。

<a id="idm46158849461880"></a>

##### 谷歌之外的时间序列监控 {#section-2}

<a id="idm46158849460712"></a>本章介绍了一个内部监控工具的架构和编程界面，该工具在近 10 年的时间里为谷歌的发展和可靠性奠定了基础......但是，亲爱的读者，这对您有什么帮助呢？

近年来，监控技术经历了寒武纪大爆发：Riemann、Heka、Bosun 和 Prometheus 等开源工具的出现与 Borgmon 基于时间序列的警报非常相似。尤其是普罗米修斯<sup><a href="#idm46158849458744" id="idm46158849458744-marker">1</a></sup>与 Borgmon 有许多相似之处，尤其是在比较两种规则语言时。在所有这些工具中，变量收集和规则评估的原则都是相同的，并且提供了一个实验环境，让你可以将本章所启发的想法付诸实施。

<a id="idm46158849456088"></a>Borgmon 不需要执行自定义脚本来检测系统故障，而是依赖通用的数据阐述格式；这样就能以较低的开销收集大量数据，并避免了子进程执行和网络连接设置的成本。  我们称之为<em>白盒监控</em>（白<em>盒</em>监控与黑盒监控的比较见<a href="../monitoring-distributed-systems/#chapter_monitoring">第 6 章</a>）。

这些数据既可用于渲染图表，也可用于创建警报，只需通过简单的运算即可完成。  由于数据收集不再是一个短暂的过程，因此所收集数据的历史记录也可用于警报计算。

这些功能有助于实现<a href="../monitoring-distributed-systems/#chapter_monitoring">第 6 章</a>所述的简化目标。它们使系统开销保持在较低水平，这样运行服务的人员就能保持敏捷，并随着系统的增长对系统的持续变化做出响应。

为了便于大规模收集，必须对指标格式进行标准化。导出内部状态的旧方法（称为<em>varz</em><sup><a href="#idm46158849450520" id="idm46158849450520-marker">2</a></sup>正式化，以便在一次 HTTP 抓取中收集来自单一目标的所有指标。  例如，要手动查看一页度量值，可以使用以下命令：

~~~
% curl http://webserver:80/varz
http_requests 37
errors_total 12
~~~

一个 Borgmon 可以从其他 Borgmon 收集信息、<sup><a href="#idm46158849447640" id="idm46158849447640-marker">3</a></sup>通常情况下，一个团队会在每个集群运行一个 Borgmon，在全局层面运行一对 Borgmon。  一些非常大型的服务会在集群级别以下分拆成许多<em>刮板</em>Borgmon，然后再将其反馈给集群级别的 Borgmon。

<a id="idm46158849445784"></a>

## 应用仪器 {#section-3}

<a id="idm46158849444632"></a><a id="idm46158849443672"></a> <code>/varz</code> HTTP 处理程序只是以纯文本形式列出所有导出变量，以空格分隔键和值，每行一个。后来的扩展增加了映射变量，允许导出者在一个变量名上定义多个标签，然后导出一个值表或柱状图。 <em>映射值</em>变量的示例如下，显示了 25 个 HTTP 200 响应和 12 个 HTTP 500 响应：

~~~
http_responses map:code 200:25 404:0 500:12
~~~

在程序中添加度量只需在需要度量的代码中声明一次即可。

事后看来，这种无模式的文本界面显然降低了添加新工具的门槛，这对软件工程和 SRE 团队都是有利的。  不过，这也会对持续维护造成影响；变量定义与其在 Borgmon 规则中的使用脱钩，这就要求对变更进行谨慎管理。在实践中，这种权衡是令人满意的，因为验证和生成规则的工具也已经编写完成。<sup><a href="#idm46158849439416" id="idm46158849439416-marker">4</a></sup>

<a id="idm46158849438520"></a>

##### 导出变量 {#section-4}

谷歌的网络根基深厚：谷歌使用的每种主要语言都有导出变量接口的实现，可自动注册到谷歌二进制文件中内置的 HTTP 服务器。<sup><a href="#idm46158849437016" id="idm46158849437016-marker">5</a></sup>要导出的变量实例允许服务器作者执行一些显而易见的操作，如在当前值的基础上增加一个数量，将一个键设置为一个特定值，等等。Go<code>expvar</code>库<sup><a href="#idm46158849434168" id="idm46158849434168-marker">6</a></sup>及其 JSON 输出形式拥有该 API 的一个变体。

<a id="idm46158849432104"></a>

## 收集导出数据 {#section-5}

<a id="idm46158849430952"></a>为了找到目标，Borgmon 实例会使用多种名称解析方法之一配置目标列表。<sup><a href="#idm46158849429736" id="idm46158849429736-marker">7</a></sup>目标列表通常是动态的，因此使用服务发现可以降低维护成本，并允许监控扩展。

在预定义的时间间隔内，Borgmon 会获取每个目标的<code>/varz</code> URI，对结果进行解码，并将值存储在内存中。Borgmon 还会在整个时间间隔内分散收集目标列表中每个实例的数据，这样每个目标的数据收集就不会与其他目标同步。

Borgmon 还记录每个目标的 "合成 "变量，以便识别：

<ul>
<li>
<p>如果名称已解析为主机和端口</p>
</li>
<li>
<p>如果目标对收集的</p>
</li>
<li>
<p>如果目标响应健康检查</p>
</li>
<li>
<p>收集工作何时结束</p>
</li>
</ul>

有了这些合成变量，就可以轻松编写规则，检测监控任务是否不可用。

<a id="idm46158849421416"></a>有趣的是，varz 与 SNMP（简单网络管理协议）大相径庭，后者 "在设计上[......]对传输的要求极低，并能在大多数其他网络应用程序出现故障时继续工作"<a href="../bibliography/#Mic03">[Mic03]</a>。 通过 HTTP 抓取目标似乎与这一设计原则相悖；不过，经验表明这很少成为问题。<sup><a href="#idm46158849419400" id="idm46158849419400-marker">8</a></sup>  系统本身已经被设计成能够抵御网络和机器故障，而且 Borgmon 允许工程师将收集失败本身作为信号，从而编写出更智能的警报规则。

<a id="idm46158849417288"></a>

## 时间序列领域的存储 {#section-6}

<a id="TSMdata10"></a><a id="idm46158849414904"></a>一项服务通常由许多二进制文件组成，这些二进制文件作为许多任务在许多集群中的许多机器上运行。  Borgmon 需要对所有数据进行整理，同时允许对数据进行灵活的查询和切分。

Borgmon 将所有数据存储在内存数据库中，并定期检查点到磁盘。  数据点的形式为<code>(timestamp, value)</code> ，并按时间顺序存储在称为<em>时间序列的</em>列表中，每个时间序列由一组唯一的<em>标签</em>命名，其形式为<code>name=value</code> 。

<a href="#fig_structure_of_timeseries">如图 10-1</a> 所示，从概念上讲，时间序列是一个随着时间推移而变化的一维数字矩阵。  在时间序列中添加标签排列组合后，矩阵就变成了多维矩阵。

<a id="fig_structure_of_timeseries"></a>

![.A time-series for errors labeled by the original host each was collected from.](assets/srle_1001.png)

<em>图 10-1. 图 10-1 收集了由原始主机标注的错误时间序列。</em>

Change the label from &quot;errors&quot; to &quot;http_requests&quot; to match the other examples&lt;/remark&gt;

在实际应用中，该结构是一个固定大小的内存块，称为<em>时间序列区域</em>，一旦区域满了，垃圾回收器就会将最旧的条目过期。  竞技场中最新条目和最旧条目之间的时间间隔为<em>水平线</em>，它表示 RAM 中保留了多少可查询数据。  通常情况下，数据中心和全局 Borgmon 的大小可容纳约 12 小时的数据。<sup><a href="#idm46158849405464" id="idm46158849405464-marker">9</a></sup>对于渲染控制台来说，如果它们是最低级的收集器分片，所需的时间则要少得多。  单个数据点所需内存约为 24 字节，因此我们可以在不到 17 GB 的内存中容纳 12 小时、间隔为 1 分钟的 100 万个唯一时间序列。

<a id="idm46158849403640"></a>内存中的状态会定期存档到一个名为时间序列数据库（TSDB）的外部系统中。  Borgmon 可以查询 TSDB 中的旧数据，虽然速度较慢，但 TSDB 比 Borgmon 的 RAM 更便宜、更大。

<a id="idm46158849402424"></a>

### 标签和向量 {#section-7}

<a id="idm46158849401288"></a><a id="idm46158849400600"></a><a id="Bvect10"></a><a href="#fig_timestamp">如图 10-2</a> 中的时间序列示例所示，时间序列以数字和时间戳序列的形式存储，这些数字和时间戳被称为<em>矢量</em>。  与线性代数中的向量一样，这些向量是赛场数据点多维矩阵的切片和横截面。  从概念上讲，时间戳可以忽略不计，因为数值是以固定的时间间隔插入矢量的--例如，相隔 1 秒、10 秒或 1 分钟。

<a id="fig_timestamp"></a>

![An example time-series.](assets/srle_1002.png)

<em>图 10-2. 时间序列示例</em>

<a id="idm46158849394536"></a>时间序列的名称是一个<em>标签集</em>，因为它是由一组以<code>key=value</code> 对表示的标签组成的。其中一个标签就是变量名本身，即显示在 varz 页面上的关键字。

有几个标签名称被宣布为重要标签。要识别时间序列数据库中的时间序列，至少必须有以下标签：

<dl>
<dt><code>var</code></dt>
<dd>
<p>变量的名称</p>
</dd>
<dt><code>job</code></dt>
<dd>
<p>被监控服务器类型的名称</p>
</dd>
<dt><code>service</code></dt>
<dd>
<p>为内部或外部用户提供服务的松散定义的工作集合</p>
</dd>
<dt><code>zone</code></dt>
<dd>
<p>Google 惯例，指的是收集该变量的 Borgmon 的位置（通常是数据中心）。</p>
</dd>
</dl>

<a id="idm46158849385192"></a>这些变量组合在一起，就像下面这样，称为<em>变量表达式</em>：

~~~
{var=http_requests,job=webserver,instance=host0:80,service=web,zone=us-west}
~~~

对时间序列的查询不需要指定所有这些标签，而对<em>标签集的</em>搜索会返回向量中所有匹配的时间序列。  因此，如果簇中有一个以上的实例，我们可以通过删除前面查询中的<code>instance</code> 标签来返回结果向量。例如

~~~
{var=http_requests,job=webserver,service=web,zone=us-west}
~~~

的结果可能是一个向量中的五行，时间序列中的最新值是这样的：

~~~
{var=http_requests,job=webserver,instance=host0:80,service=web,zone=us-west} 10
{var=http_requests,job=webserver,instance=host1:80,service=web,zone=us-west} 9
{var=http_requests,job=webserver,instance=host2:80,service=web,zone=us-west} 11
{var=http_requests,job=webserver,instance=host3:80,service=web,zone=us-west} 0
{var=http_requests,job=webserver,instance=host4:80,service=web,zone=us-west} 10
~~~

可以为时间序列添加标签：

<ul>
<li>
<p>目标名称，如工作和实例</p>
</li>
<li>
<p>目标本身，例如通过映射值变量</p>
</li>
<li>
<p>Borgmon 配置，例如关于位置或重新标记的注释</p>
</li>
<li>
<p>正在评估的博格门规则</p>
</li>
</ul>

<a id="idm46158849374136"></a>我们还可以通过在变量表达式中指定持续时间来查询时间序列：

<a id="historical_variable_expression"></a>

~~~
{var=http_requests,job=webserver,service=web,zone=us-west}[10m]
~~~

这将返回与表达式匹配的时间序列的最后 10 分钟历史数据。  如果我们每分钟收集一次数据点，就会在 10 分钟的窗口中返回 10 个数据点，就像这样：<sup><a href="#idm46158849371240" id="idm46158849371240-marker">10</a></sup><a id="idm46158849369720"></a>

~~~
{var=http_requests,job=webserver,instance=host0:80, ...} 0 1 2 3 4 5 6 7 8 9 10
{var=http_requests,job=webserver,instance=host1:80, ...} 0 1 2 3 4 4 5 6 7 8 9
{var=http_requests,job=webserver,instance=host2:80, ...} 0 1 2 3 5 6 7 8 9 9 11
{var=http_requests,job=webserver,instance=host3:80, ...} 0 0 0 0 0 0 0 0 0 0 0
{var=http_requests,job=webserver,instance=host4:80, ...} 0 1 2 3 4 5 6 7 8 9 10
~~~

<a id="idm46158849367192"></a>

## 规则评估 {#section-8}

<a id="TSMrule10"></a><a id="rule10"></a>Borgmon 实际上只是一个可编程的计算器，加上一些语法糖，使其能够生成警报。  已经描述过的数据收集和存储组件只是使可编程计算器最终成为监控系统的必要手段。

> ##### 备注 {#section-9}
>
> 将规则评估集中在监控系统中，而不是委托给分叉子进程，这意味着可以针对许多类似目标并行计算。  这种做法可以使配置保持相对较小的规模（例如，通过消除代码的重复），同时又能通过其表现力而变得更加强大。

<a id="Brule10"></a>Borgmon 程序代码（也称作<em>Borgmon 规则</em>）由简单的代数表达式组成，用于从其他时间序列计算时间序列。这些规则的功能相当强大，因为它们可以查询单个时间序列的历史（即时间轴），一次查询多个时间序列的不同标签子集（即空间轴），并应用多种数学运算。

规则尽可能在并行线程池中运行，但在使用以前定义的规则作为输入时，则取决于排序。  查询表达式所返回向量的大小也决定了规则的整体运行时间。  因此，通常情况下，如果 Borgmon 任务运行缓慢，我们可以为其增加 CPU 资源。  为了帮助进行更详细的分析，Borgmon 会输出规则运行时间的内部指标，用于性能调试和监控。

<a id="idm46158849358280"></a>聚合是分布式环境中规则评估的基石。聚合需要从作业中的任务中提取一组时间序列的总和，以便将作业视为一个整体。根据这些总和，就可以计算出总体比率。例如，数据中心任务的每秒总查询率是所有查询计数器变化率的总和。<sup><a href="#idm46158849357112" id="idm46158849357112-marker">11</a></sup>的总和。<sup><a href="#idm46158849356216" id="idm46158849356216-marker">12</a></sup>

> ##### 提示 {#section-10}
>
> 计数器是任何单调不递减的变量，也就是说，计数器的值只会增加。  而仪表则可以任意取值。  计数器测量的是不断增加的数值，例如行驶的总公里数，而仪表则显示当前状态，例如剩余油量或当前速度。  在收集 Borgmon-style 数据时，最好使用计数器，因为在采样间隔之间发生事件时，计数器不会失去意义。如果在采样间隔之间发生任何活动或变化，仪表采集很可能会错过该活动。

以网络服务器为例，当网络服务器集群的错误率占请求数的百分比开始高于我们认为的正常值时，我们可能希望发出警报；或者更严格地说，当集群中所有任务的非 HTTP-200 返回代码率之和除以集群中所有任务的请求率之和大于某个值时，我们可能希望发出警报。

具体做法是

<ol>
<li>
<p>汇总所有任务的响应代码比率，输出该时间点的比率向量，每个代码一个向量。</p>
</li>
<li>
<p>计算总错误率，将其作为该向量的总和，输出该群组在该时间点的单一值。 总错误率不包括 200 代码，因为它不属于错误。</p>
</li>
<li>
<p>计算整个集群的错误与请求比率，用总错误率除以到达的请求率，再次输出集群在该时间点的单一数值。</p>
</li>
</ol>

这些输出中的每一个时间点都会被附加到其命名的变量表达式中，从而创建新的时间序列。  这样，我们就可以在其他时间查看误差率和误差比的历史记录。

申请率规则可以用 Borgmon 的规则语言编写如下：

~~~
rules <<<
  # Compute the rate of requests for each task from the count of requests
  {var=task:http_requests:rate10m,job=webserver} =
    rate({var=http_requests,job=webserver}[10m]);

  # Sum the rates to get the aggregate rate of queries for the cluster;
  # ‘without instance’ instructs Borgmon to remove the instance label
  # from the right hand side.
  {var=dc:http_requests:rate10m,job=webserver} =
    sum without instance({var=task:http_requests:rate10m,job=webserver})
>>>
~~~

<a id="idm46158849345528"></a> <code>rate()</code> 函数使用所附表达式，并返回最早值和最近值之间的总三角除以总时间。

使用之前查询的时间序列数据示例，<code>task:http_requests:rate10m</code> 规则的结果如下：<sup><a href="#idm46158849342888" id="idm46158849342888-marker">13</a></sup>

~~~
{var=task:http_requests:rate10m,job=webserver,instance=host0:80, ...} 1
{var=task:http_requests:rate10m,job=webserver,instance=host1:80, ...} 0.9
{var=task:http_requests:rate10m,job=webserver,instance=host2:80, ...} 1.1
{var=task:http_requests:rate10m,job=webserver,instance=host3:80, ...} 0
{var=task:http_requests:rate10m,job=webserver,instance=host4:80, ...} 1
~~~

而<code>dc:http_requests:rate10m</code> 规则的结果将是

~~~
{var=dc:http_requests:rate10m,job=webserver,service=web,zone=us-west} 4
~~~

因为第二条规则使用第一条规则作为输入。

> ##### 备注 {#section-11}
>
> <code>instance</code> 标签在输出中消失了，被汇总规则丢弃了。  如果它还留在规则中，那么 Borgmon 就无法将五行相加。

在这些示例中，我们使用了时间窗口，因为我们处理的是时间序列中的离散点，而不是连续函数。 这样做使速率计算比执行微积分更容易，但意味着要计算速率，我们需要选择足够数量的数据点。此外，我们还必须处理最近一些数据收集失败的可能性。回想一下，历史变量表达式符号使用范围<code>[10m]</code> ，以避免因收集错误而遗漏数据点。

该示例还使用了有助于阅读的 Google 惯例。每个计算变量名都包含一个以冒号分隔的三元组，表示聚合级别、变量名和创建该变量名的操作。在本示例中，左侧变量为 "任务 HTTP 请求 10 分钟率 "和 "数据中心 HTTP 请求 10 分钟率"。

既然我们知道如何创建查询率，就可以在此基础上计算错误率，然后计算响应与请求的比率，以了解服务正在做多少有用的工作。我们可以将错误率与我们的服务级别目标（见<a href="../service-level-objectives/#chapter_sli-slo-sla">第 4 章</a>）进行比较，并在该目标未实现或有可能未实现时发出警报：

~~~
rules <<<
  # Compute a rate pertask and per ‘code’ label
  {var=task:http_responses:rate10m,job=webserver} =
    rate by code({var=http_responses,job=webserver}[10m]);

  # Compute a cluster level response rate per ‘code’ label
  {var=dc:http_responses:rate10m,job=webserver} =
    sum without instance({var=task:http_responses:rate10m,job=webserver});

  # Compute a new cluster level rate summing all non 200 codes
  {var=dc:http_errors:rate10m,job=webserver} =
    sum without code({var=dc:http_responses:rate10m,job=webserver,code=!/200/});

  # Compute the ratio of the rate of errors to the rate of requests
  {var=dc:http_errors:ratio_rate10m,job=webserver} =
    {var=dc:http_errors:rate10m,job=webserver}
      /
    {var=dc:http_requests:rate10m,job=webserver};
>>>
~~~

该计算再次展示了在新的时间序列变量名后加上创建该变量的操作后缀的惯例。该结果可读作 "数据中心 HTTP 错误 10 分钟比率"。

这些规则的输出结果可能是这样的<sup><a href="#idm46158849329048" id="idm46158849329048-marker">14</a></sup>

<code>{var=task:http_responses:rate10m,job=webserver}</code>

~~~
{var=task:http_responses:rate10m,job=webserver,code=200,instance=host0:80, ...} 1
{var=task:http_responses:rate10m,job=webserver,code=500,instance=host0:80, ...} 0
{var=task:http_responses:rate10m,job=webserver,code=200,instance=host1:80, ...} 0.5
{var=task:http_responses:rate10m,job=webserver,code=500,instance=host1:80, ...} 0.4
{var=task:http_responses:rate10m,job=webserver,code=200,instance=host2:80, ...} 1
{var=task:http_responses:rate10m,job=webserver,code=500,instance=host2:80, ...} 0.1
{var=task:http_responses:rate10m,job=webserver,code=200,instance=host3:80, ...} 0
{var=task:http_responses:rate10m,job=webserver,code=500,instance=host3:80, ...} 0
{var=task:http_responses:rate10m,job=webserver,code=200,instance=host4:80, ...} 0.9
{var=task:http_responses:rate10m,job=webserver,code=500,instance=host4:80, ...} 0.1
~~~

<code>{var=dc:http_responses:rate10m,job=webserver}</code>

~~~
{var=dc:http_responses:rate10m,job=webserver,code=200, ...} 3.4
{var=dc:http_responses:rate10m,job=webserver,code=500, ...} 0.6
~~~

<code>{var=dc:http_responses:rate10m,job=webserver,code=!/200/}</code>

~~~
{var=dc:http_responses:rate10m,job=webserver,code=500, ...} 0.6
~~~

<code>{var=dc:http_errors:rate10m,job=webserver}</code>

~~~
{var=dc:http_errors:rate10m,job=webserver, ...} 0.6
~~~

<code>{var=dc:http_errors:ratio_rate10m,job=webserver}</code>

~~~
{var=dc:http_errors:ratio_rate10m,job=webserver} 0.15
~~~

> ##### 备注 {#section-12}
>
> 前面的输出显示了在<code>dc:http_errors:rate10m</code> 规则中过滤非 200 错误代码的中间查询。虽然表达式的值相同，但注意到代码标签在其中一个中被保留，而在另一个中被删除。<a id="idm46158849318216"></a>

如前所述，Borgmon 规则会创建新的时间序列，因此计算结果会保留在时间序列中，并可以像源时间序列一样进行检查。有了这种能力，就能以表格或图表的形式进行特别查询、评估和探索。  如果这些临时查询被证明是有用的，它们可以在服务控制台上永久可视化。<a id="idm46158849316232"></a><a id="idm46158849315288"></a>

<a id="idm46158849314024"></a>

## 警报 {#section-13}

<a id="idm46158849312888"></a><a id="idm46158849311944"></a>当 Borgmon 评估警报规则时，结果要么是 "真"，即触发警报；要么是 "假"。经验表明，警报可能会 "闪烁"（快速切换状态）；因此，规则允许一个最短持续时间，警报规则必须为真，警报才会发送。通常情况下，该持续时间至少要设置为两个规则评估周期，以确保不会因为漏收而导致错误警报。

下面的示例会在 10 分钟内错误率超过 1%，且每秒错误总数超过 1 个时创建警报：

~~~
rules <<<
  {var=dc:http_errors:ratio_rate10m,job=webserver} > 0.01
    and by job, error
  {var=dc:http_errors:rate10m,job=webserver} > 1
    for 2m
    => ErrorRatioTooHigh
      details "webserver error ratio at %trigger_value%"
      labels { severity=page };
>>>
~~~

我们的示例将比率保持在 0.15，远远超过了警报规则中 0.01 的阈值。  一旦错误数超过 1，警报将<em>挂起</em>两分钟，以确保不是瞬时状态，然后才会<em>触发</em>。

警报规则包含一个小模板，用于填写包含上下文信息的信息：警报针对哪个任务、警报名称、触发规则的数值等。Borgmon 会在警报触发时填写上下文信息，并在警报 RPC 中发送。

<a id="idm46158849306200"></a>Borgmon 连接到一个集中运行的服务（称为 Alertmanager），该服务在规则首次触发时接收警报 RPC，然后在警报被视为 "触发 "时再次接收警报 RPC。Alertmanager 负责将警报通知路由到正确的目的地。可以对 Alertmanager 进行以下配置：

<ul>
<li>
<p>在其他警报激活时抑制某些警报</p>
</li>
<li>
<p>重复来自多个具有相同标签集的 Borgmon 的警报</p>
</li>
<li>
<p>当多个具有相似标签集的警报触发时，根据标签集扇入或扇出警报</p>
</li>
</ul>

如<a href="../monitoring-distributed-systems/#chapter_monitoring">第 6 章</a>所述，团队应将有页面价值的警报发送到待命轮换，将重要但次要的警报发送到票单队列。所有其他警报都应作为状态仪表板的信息数据保留。

更全面的警报设计指南见<a href="../service-level-objectives/#chapter_sli-slo-sla">第 4 章</a>。

<a id="idm46158849298632"></a>

## 监控拓扑分片 {#section-14}

<a id="idm46158849297480"></a><a id="idm46158849296536"></a>一个 Borgmon 也可以从其他 Borgmon 中导入时间序列数据。 虽然我们可以尝试从一个服务中的所有任务中全局收集数据，但这样做很快就会成为扩展瓶颈，并在设计中引入单点故障。取而代之的是，在 Borgmon 之间使用流协议传输时间序列数据，与基于文本的 varz 格式相比，可以节省 CPU 时间和网络字节数。典型的此类部署使用两个或更多的全局 Borgmon 进行顶层聚合，并在每个数据中心使用一个 Borgmon 监控该位置运行的所有作业。(谷歌将生产网络划分为多个区域，以便进行生产变更，因此拥有两个或更多的全局副本可以在面对维护和中断时提供多样性，否则就会出现单点故障）。

<a href="#fig_borgmon_dataflow">如图 10-3</a> 所示，更复杂的部署会将数据中心 Borgmon 进一步划分为纯粹的刮擦层（通常是由于大型服务的单个 Borgmon 的 RAM 和 CPU 限制）和 DC 聚合层（主要执行用于聚合的规则评估）。有时，全局层被分为规则评估层和仪表板层。上层 Borgmon 可以过滤它们希望从下层 Borgmon 流过的数据，这样全局 Borgmon 就不会把下层的所有按任务时间序列填满它的舞台。因此，聚合层级结构建立了相关时间序列的本地缓存，在需要时可以深入研究。

<a id="fig_borgmon_dataflow"></a>

![A data flow model of a hierarchy of Borgmon in three clusters.](assets/srle_1003.png)

<em>图 10-3. 三个群组中 Borgmon 层次结构的数据流模型</em>

Notes to production:
Feedback: &quot;Figure 14.2
Put Cluster A, B, C at the top of each rectangle&quot;
More feedback: The &quot;more complicated&quot; example in the data flow diagram is extremely busy and hard to follow. DC scraping Borgmon doesn’t help the simplicity here. It would be better to show a diagram of a simpler setup. And better separate out (perhaps color code) the different data flows so there are very few overlapping arrows.

<a id="idm46158849289528"></a>

## 黑盒子监控 {#section-15}

<a id="idm46158849288392"></a><a id="idm46158849287448"></a><a id="idm46158849286776"></a>Borgmon 是一种白盒监控系统--它会检查目标服务的内部状态，并且在编写规则时会考虑到内部知识。这种模式的透明性提供了强大的功能，无论是在应对突发事件时还是在测试新功能部署时，都能快速识别哪些组件出现故障、哪些队列已满以及哪里出现瓶颈。

然而，白盒监控并不能提供被监控系统的全貌；仅仅依靠白盒监控意味着你并不知道用户看到了什么。你只能看到到达目标的查询；由于 DNS 错误而无法到达的查询是不可见的，而由于服务器崩溃而丢失的查询也不会发出声音。你只能对预期的故障发出警报。

谷歌团队利用 Prober 解决了这一覆盖率问题。Prober 针对目标运行协议检查，并报告成功或失败。Prober 可以直接向 Alertmanager 发送警报，也可以由 Borgmon 收集自己的 varz。Prober 可以验证协议的响应有效载荷（如 HTTP 响应的 HTML 内容），并验证内容是否符合预期，甚至可以提取并导出值作为时间序列。团队经常使用 Prober 按操作类型和有效载荷大小导出响应时间直方图，以便对用户可见的性能进行切分。  Prober 是检查和测试模型的混合体，通过提取更丰富的变量来创建时间序列。

Prober 可以指向前端域或负载平衡器后面。通过使用这两个目标，我们可以检测局部故障并抑制警报。例如，我们可以同时监控负载平衡<em>www.google.com</em>和负载平衡器后面每个数据中心的网络服务器。通过这种设置，我们可以在数据中心发生故障时知道流量仍在提供服务，或者快速隔离流量流图中发生故障的边缘。

<a id="idm46158849281656"></a>

## 维护配置 {#section-16}

<a id="idm46158849280504"></a><a id="idm46158849279544"></a>Borgmon 配置将规则定义与监控目标分开。这意味着同一套规则可以同时应用于多个目标，而无需重复编写几乎完全相同的配置。  这种分离看似无关紧要，但却避免了大量重复描述目标系统的工作，从而大大降低了维护监控的成本。

Borgmon 还支持语言模板。这种类似宏的系统使工程师能够构建可重复使用的规则库。这一功能再次减少了重复，从而降低了配置中出现错误的可能性。

当然，任何高级编程环境都会产生复杂性，因此 Borgmon 提供了一种通过综合时间序列数据来建立广泛的单元测试和回归测试的方法，以确保规则的行为符合作者的想法。生产监控团队运行持续集成服务，执行这些测试的套件，打包配置，并将配置发送到生产中的所有 Borgmon，这些 Borgmon 在接受配置之前会对其进行验证。

在已创建的大量通用模板库中，出现了两类监控配置。第一类是将特定代码库中导出的变量模式进行简单编码，以便该库的任何用户都能重复使用其 varz 模板。此类模板适用于 HTTP 服务器库、内存分配、存储客户端库和通用 RPC 服务等。(虽然 varz 接口没有声明模式，但与代码库相关的规则库最终会声明模式）。

第二类库是在我们建立模板以管理从单个服务器任务到全局服务足迹的数据聚合时出现的。这些库包含导出变量的通用聚合规则，工程师可利用这些规则为其服务拓扑建模。

例如，一项服务可能只提供一个全局应用程序接口，但却分布在多个数据中心。在每个数据中心内，服务由多个分片组成，每个分片由多个任务组成，任务数量各不相同。  工程师可以使用 Borgmon 规则对这种分解进行建模，以便在调试时将子组件与系统的其他部分隔离开来。  这些分组通常遵循组件的共享命运；例如，单个任务因配置文件而共享命运，分片中的作业因归属于同一数据中心而共享命运，物理站点因联网而共享命运。

标签约定使这种划分成为可能：Borgmon 添加的标签显示了目标的实例名称及其所在的分片和数据中心，可用于将这些时间序列分组和聚合在一起。

因此，我们可以在时间序列上使用多种标签，尽管所有标签都可以互换：

<ul>
<li>
<p>定义数据本身细分的标签（例如，我们在<code>http_responses</code> 变量上的 HTTP 响应代码</p>
</li>
<li>
<p>定义数据来源的标签（如实例或工作名称</p>
</li>
<li>
<p>表示数据在整个服务中的位置或聚合的标签（例如，描述物理位置的区域标签，描述任务逻辑分组的分片标签</p>
</li>
</ul>

这些库的模板化特性允许灵活使用。  同一模板可用于聚合每个层。

<a id="idm46158849267416"></a>

## 十年来... {#section-17}

<a id="idm46158849266280"></a>Borgmon 将对每个目标进行检查和警报的模式转变为大规模变量收集，并对警报和诊断的时间序列进行集中规则评估。

这种解耦使被监控系统的规模能够独立于警报规则的规模而扩展。这些规则的维护成本较低，因为它们被抽象为通用的时间序列格式。新的应用程序在其链接的所有组件和库中都提供了度量导出，并提供了完善的聚合和控制台模板，从而进一步减轻了实施负担。

确保维护成本与服务规模呈亚线性关系，是使监控（以及所有持续运行工作）可维护的关键。这一主题在所有 SRE 工作中反复出现，因为 SRE 努力将其工作的各个方面扩展到全球范围。

当然，如今谷歌内部的监控环境也在不断地尝试和变化，并随着公司的发展而不断改进。

尽管 Borgmon 仍是谷歌的内部工具，但通过 Prometheus、Riemann、Heka 和 Bosun 等开源工具，将时间序列数据作为生成警报的数据源的想法现在已为每个人所接受。<a id="idm46158849261416"></a>

## 脚注 {#footnotes}

<a id="idm46158849458744"></a>

<sup><a href="#idm46158849458744-marker">1</a></sup>Prometheus 是一个开放源码的监控和时间序列数据库系统，可在<a href="http://prometheus.io"><em>http://prometheus.io</em></a> 上查阅。

<a id="idm46158849450520"></a>

<sup><a href="#idm46158849450520-marker">2</a></sup>谷歌诞生于美国，因此我们将其发音<em>为 "var-zee"。</em>

<a id="idm46158849447640"></a>

<sup><a href="#idm46158849447640-marker">3</a></sup>Borgmon 的复数是 Borgmon，就像羊一样。

<a id="idm46158849439416"></a>

<sup><a href="#idm46158849439416-marker">4</a></sup>许多非 SRE 团队使用生成器来冲印初始模板和持续更新，他们发现生成器比直接编辑规则更容易使用（尽管功能没那么强大）。

<a id="idm46158849437016"></a>

<sup><a href="#idm46158849437016-marker">5</a></sup>许多其他应用程序也使用其服务协议来导出内部状态。  OpenLDAP 通过<code>cn=Monitor</code> 子树导出；MySQL 可以通过<code>SHOW VARIABLES</code> 查询报告状态；Apache 有自己的<code>mod_status</code> 处理程序。

<a id="idm46158849434168"></a>

<sup><a href="#idm46158849434168-marker">6</a></sup> <a href="https://golang.org/pkg/expvar/"><em>https://golang.org/pkg/expvar/</em></a>

<a id="idm46158849429736"></a>

<sup><a href="#idm46158849429736-marker">7</a></sup>博格名称系统 (BNS) 在<a href="../production-environment/#chapter_production-environment">第 2 章中</a>有描述。

<a id="idm46158849419400"></a>

<sup><a href="#idm46158849419400-marker">8</a></sup>回顾<a href="../monitoring-distributed-systems/#chapter_monitoring">第 6 章中</a>对症状警报和原因警报的区分。

<a id="idm46158849405464"></a>

<sup><a href="#idm46158849405464-marker">9</a></sup>这个 12 小时的范围是一个神奇的数字，目的是在 RAM 中有足够的信息用于调试事件，以便快速查询，同时又不会耗费<em>太多的</em>RAM。

<a id="idm46158849371240"></a>

<sup><a href="#idm46158849371240-marker">10</a></sup> <code>service</code> 和<code>zone</code> 标签因篇幅原因在此省略，但在返回的表达式中是存在的。

<a id="idm46158849357112"></a>

<sup><a href="#idm46158849357112-marker">11</a></sup>计算比率总和而不是计算总和的比率，可以防止由于任务重启或数据收集失败而导致的计数器重置或数据丢失。

<a id="idm46158849356216"></a>

<sup><a href="#idm46158849356216-marker">12</a></sup>尽管 varz 是无类型的，但它大多数都是简单的计数器。Borgmon 的 rate 函数可以处理所有计数器重置的情况。

<a id="idm46158849342888"></a>

<sup><a href="#idm46158849342888-marker">13</a></sup> <code>service</code> 和<code>zone</code> 标签因篇幅原因被省略。

<a id="idm46158849329048"></a>

<sup><a href="#idm46158849329048-marker">14</a></sup> <code>service</code> 和<code>zone</code> 标签因篇幅原因被省略。
