{
  "title": "附录 D. 复盘示例",
  "heading": "附录 D. 复盘示例",
  "weight": 46,
  "slug": "example-postmortem",
  "previous": "35-c-example-incident-state-document",
  "following": "35-e-launch-coordination-checklist",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/app04.html"
}

<a id="appendix_postmortem-culture_template"></a>

### <strong>莎士比亚十四行诗++ 后记（事件 #465）</strong> {#section-1}

<strong>日期</strong>： 2015-10-21<a id="PMexample38"></a>

<strong>作者</strong>：Jennifer、Martym、Ageogler<a id="SSSpost38"></a>

<strong>状态</strong>：已完成，行动项目正在进行中

<strong>摘要</strong>：由于发现了一首新的十四行诗，在莎士比亚备受关注的时期，莎士比亚被搜索了 66 分钟。

<strong>影响</strong>：<sup><a href="#idm46158844783864" id="idm46158844783864-marker">1</a></sup>估计损失 12.1 亿查询次数，不影响收入。

<strong>根本原因</strong>：<a id="idm46158844782344"></a><a id="idm46158844781672"></a><sup><a href="#idm46158844780728" id="idm46158844780728-marker">2</a></sup>由于莎士比亚语料库中没有相关词条，导致搜索失败，造成超高负载和资源泄漏，从而引发级联故障。新发现的十四行诗使用了一个从未在莎士比亚作品中出现过的词，而这恰好是用户搜索的词。  在正常情况下，资源泄漏导致的任务失败率很低，不会引起注意。

<strong>触发器</strong>：流量突然增加引发的潜在错误。

<strong>解决方法</strong>将流量导向牺牲群集，并增加 10 倍容量，以缓解级联故障。  更新已部署的索引，解决与潜在错误的交互问题。  保持额外容量，直到公众对新十四行诗的兴趣激增。  发现资源泄漏并部署修复程序。

<strong>检测</strong>：Borgmon 检测到大量 HTTP 500，并进行了分页。

<strong>行动项目</strong>：<sup><a href="#idm46158844775336" id="idm46158844775336-marker">3</a></sup>

<table>
<thead>
<tr>
<th>行动项目</th>
<th>类型</th>
<th>业主</th>
<th>错误</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>更新游戏手册，说明如何应对级联故障</p></td>
<td><p>缓解</p></td>
<td><p>jennifer</p></td>
<td><p>不适用<strong>已完成</strong></p></td>
</tr>
<tr>
<td><p>使用磁通电容器平衡群集之间的负载</p></td>
<td><p>避免</p></td>
<td><p>martym</p></td>
<td><p>错误 5554823<strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>在下一次 DiRT 期间安排级联故障测试</p></td>
<td><p>处理</p></td>
<td><p>docbrown</p></td>
<td><p>不适用<strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>调查连续运行指数 MR/fusion</p></td>
<td><p>避免</p></td>
<td><p>jennifer</p></td>
<td><p>错误 5554824<strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>堵住搜索排名子系统中的文件描述符漏洞</p></td>
<td><p>避免</p></td>
<td><p>糊涂虫</p></td>
<td><p>错误 5554825<strong>已解决</strong></p></td>
</tr>
<tr>
<td><p>在莎士比亚搜索中添加负荷削减功能</p></td>
<td><p>避免</p></td>
<td><p>糊涂虫</p></td>
<td><p>错误 5554826<strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>建立回归测试，确保服务器对死亡查询做出合理响应</p></td>
<td><p>避免</p></td>
<td><p>澄清</p></td>
<td><p>错误 5554827<strong>TODO</strong></p></td>
</tr>
<tr>
<td><p>向 prod 部署更新的搜索排名子系统</p></td>
<td><p>避免</p></td>
<td><p>jennifer</p></td>
<td><p>不适用<strong>已完成</strong></p></td>
</tr>
<tr>
<td><p>因错误预算耗尽而冻结生产至 2015-11-20 日，或因怪诞、不可思议、离奇和前所未有的情况而寻求例外处理</p></td>
<td><p>其他</p></td>
<td><p>docbrown</p></td>
<td><p>不适用<strong>TODO</strong></p></td>
</tr>
</tbody>
</table>

<a id="idm46158844742888"></a>

### 经验教训 {#section-2}

<a id="idm46158844741880"></a>

#### 进展顺利 {#section-went-well}

<ul>
<li>
<p>监控很快提醒我们 HTTP 500 的高比率（达到约 100%）。</p>
</li>
<li>
<p>向所有集群快速分发更新的莎士比亚语料库</p>
</li>
</ul>

<a id="idm46158844738360"></a>

#### Go 出了什么问题 {#section-went-wrong}

<ul>
<li>
<p>我们在应对连锁故障方面缺乏实践经验</p>
</li>
<li>
<p>我们超出了可用性误差预算（超出了几个数量级），原因是流量异常激增，基本上所有流量都出现了故障</p>
</li>
</ul>

<a id="idm46158844734760"></a>

#### 我们幸运的地方<sup><a href="#idm46158844733640" id="idm46158844733640-marker">4</a></sup> {#section-lucky}

<ul>
<li>
<p>莎士比亚爱好者邮件列表中有一份新十四行诗的副本</p>
</li>
<li>
<p>服务器日志中的堆栈跟踪显示文件描述符耗尽是导致崩溃的原因</p>
</li>
<li>
<p>通过推送包含热门搜索词的新索引，解决了 "死亡查询 "问题</p>
</li>
</ul>

<a id="idm46158844729128"></a>

### 时间表<sup><a href="#idm46158844728280" id="idm46158844728280-marker">5</a></sup> {#section-3}

2015-10-21<em> （世界协调时所有时间）</em>

<ul>
<li>
<p>14:51 据新闻报道，在一辆德罗兰汽车的杂物箱中发现了一首新的莎士比亚十四行诗</p>
</li>
<li>
<p>14:53 向<em>/r/shakespeare</em>发帖指出莎士比亚搜索引擎是查找新十四行诗的地方后，莎士比亚搜索的流量增加了 88 倍（只是我们还没有这首十四行诗）</p>
</li>
<li>
<p>14:54<strong>故障开始</strong>- 搜索后端在负载下开始崩溃</p>
</li>
<li>
<p>14:55 docbrown 收到传呼机风暴，<code>ManyHttp500s</code> 来自所有群组</p>
</li>
<li>
<p>14:57 莎士比亚搜索的所有流量均已失效：请参阅<a href="http://monitor/shakespeare?end_time=20151021T145700"><em>http://monitor/shakespeare?end_time=20151021T145700</em></a></p>
</li>
<li>
<p>14:58 docbrown 开始调查，发现后台崩溃率非常高</p>
</li>
<li>
<p>15:01<strong>事件开始</strong>docbrown 宣布第 465 号事件由于级联故障，协调<code>#shakespeare</code> ，任命 Jennifer 为事件指挥官</p>
</li>
<li>
<p>15:02 有人不约而同地向<em>shakespeare-discuss@</em>发送了关于发现十四行诗的电子邮件，而这封邮件恰好在 martym 的收件箱中排在首位</p>
</li>
<li>
<p>15:03 jennifer 将事件通知<em>shakespeare-incidents@</em>列表</p>
</li>
<li>
<p>15:04 martym 追踪新十四行诗的文本，并查找有关语料库更新的文档</p>
</li>
<li>
<p>15:06 docbrown 发现所有集群中所有任务的崩溃症状相同，根据应用程序日志调查原因</p>
</li>
<li>
<p>15:07 martym 找到文档，开始语料库更新的准备工作</p>
</li>
<li>
<p>15:10 martym 将十四行诗添加到莎士比亚的已知作品中，开始索引工作</p>
</li>
<li>
<p>15:12 docbrown 联系 clarac 和 agoogler（来自抖音开发团队），帮助检查代码库，寻找可能的原因</p>
</li>
<li>
<p>15:18 clarac 在日志中发现了指向文件描述符耗尽的 "烟枪"，并根据代码确认，如果搜索语料库中没有的术语，就会出现泄漏。</p>
</li>
<li>
<p>15:20 martym 的索引 MapReduce 作业完成</p>
</li>
<li>
<p>15:21 詹妮弗和戴克布朗决定增加实例数量，以降低实例的负载，使它们能够在死亡和重启之前完成可观的工作。</p>
</li>
<li>
<p>15:23 docbrown 负载均衡所有到 USA-2 集群的流量，允许其他集群增加实例数量，而不会立即导致服务器故障</p>
</li>
<li>
<p>15:25 martym 开始向所有群集复制新索引</p>
</li>
<li>
<p>15:28 docbrown 开始增加 2 倍实例数</p>
</li>
<li>
<p>15:32 珍妮弗改变负载平衡，以增加非人工集群的流量</p>
</li>
<li>
<p>15:33 非人工群集中的任务开始失败，症状与之前相同</p>
</li>
<li>
<p>15:34 在白板计算实例数量增加时发现数量级错误</p>
</li>
<li>
<p>15:36 jennifer 将负载平衡还原到 resacrifice USA-2 集群，为全球实例数量增加 5 倍（总容量达到初始容量的 10 倍）做准备</p>
</li>
<li>
<p>15:36 已<strong>缓解中断</strong>，更新的索引已复制到所有群集</p>
</li>
<li>
<p>15:39 docbrown 开始第二波实例数量增加，达到初始容量的 10 倍</p>
</li>
<li>
<p>15:41 jennifer 恢复了所有群集的负载平衡，流量占 1%。</p>
</li>
<li>
<p>15:43 非人工集群的 HTTP 500 速率为额定速率，任务故障在低水平时时有发生</p>
</li>
<li>
<p>15:45 詹妮弗在非人工集群中平衡 10%的流量</p>
</li>
<li>
<p>15:47 非人工集群的 HTTP 500 使用率保持在 SLO 范围内，未观察到任务故障</p>
</li>
<li>
<p>15:50 30% 的流量在非人工集群间均衡分配</p>
</li>
<li>
<p>15:55 50%的流量在非人工集群间均衡分配</p>
</li>
<li>
<p>16:00<strong>故障结束</strong>，所有群集的流量达到平衡</p>
</li>
<li>
<p>16:30<strong>事件结束</strong>，达到 30 分钟名义性能的退出标准<a id="idm46158844687736"></a><a id="idm46158844686792"></a></p>
</li>
</ul>

<a id="idm46158844685208"></a>

### 佐证资料<sup><a href="#idm46158844684360" id="idm46158844684360-marker">6</a></sup> {#section-4}

<ul>
<li>
<p>监控仪表板、<br/><a href="http://monitor/shakespeare?end_time=20151021T160000&amp;duration=7200"><em>http://monitor/shakespeare?end_time=20151021T160000&amp;duration=7200</em></a></p>
</li>
</ul>

## 脚注 {#footnotes}

<a id="idm46158844783864"></a>

<sup><a href="#idm46158844783864-marker">1</a></sup>影响是指对用户、收入等的影响。

<a id="idm46158844780728"></a>

<sup><a href="#idm46158844780728-marker">2</a></sup>对事件发生情况的解释。  使用 "5 个为什么"<a href="../bibliography/#Ohn88">[Ohn88]</a>等方法来了解事件的起因通常会有所帮助。

<a id="idm46158844775336"></a>

<sup><a href="#idm46158844775336-marker">3</a></sup>"一蹴而就 "的人工智能往往会被证明过于极端或实施成本过高，因此可能需要做出判断，在更大的范围内重新确定人工智能的范围。过度优化特定问题的风险是存在的，例如在单元测试等可靠机制可以在开发过程中更早发现问题的情况下，增加特定的监控/警报功能。

<a id="idm46158844733640"></a>

<sup><a href="#idm46158844733640-marker">4</a></sup>这部分实际上是针对险情的，例如 "尽管缺乏认证，山羊传送器仍可紧急用于其他动物"。

<a id="idm46158844728280"></a>

<sup><a href="#idm46158844728280-marker">5</a></sup>事件的 "剧本"；使用 "事件管理 "文件中的事件时间轴开始填写尸检时间轴，然后补充其他相关条目。

<a id="idm46158844684360"></a>

<sup><a href="#idm46158844684360-marker">6</a></sup>有用信息、链接、日志、截图、图表、IRC 日志、IM 日志等。
