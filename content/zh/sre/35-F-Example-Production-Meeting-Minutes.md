{
  "title": "附录 F. 生产会议记录范例",
  "heading": "附录 F. 生产会议记录范例",
  "weight": 48,
  "slug": "production-meeting",
  "previous": "35-e-launch-coordination-checklist",
  "following": "36-bibliography",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/app06.html"
}

<a id="appendix_effective-meetings"></a>

<strong>日期</strong>： 2015-10-23<a id="idm46158844631624"></a><a id="idm46158844630680"></a><a id="SSSprod40"></a>

<strong>与会者</strong>：Ageogler、Clarac、Docbrown、Jennifer、Martym

<strong>公告</strong>：

<ul>
<li>
<p>重大故障（#465），耗尽错误预算</p>
</li>
</ul>

<strong>上一个行动项目审查</strong>

<ul>
<li>
<p>认证山羊传送器可与牛一起使用（错误 1011101）</p>
<ul>
<li>
<p>质量加速度的非线性现在是可以预测的，应该可以在几天内精确瞄准目标。</p>
</li>
</ul>
</li>
</ul>

<strong>停电审查</strong>

<ul>
<li>
<p>新十四行诗（中断 465）</p>
<ul>
<li>
<p>由于潜在错误（搜索无结果时文件描述符泄露）+语料库中没有新的十四行诗+空前和意外的流量之间的交互作用，出现了级联故障，导致 12.1 亿次查询丢失</p>
</li>
<li>
<p>文件描述符泄漏错误已修复（错误 5554825），并已部署到 prod 中</p>
</li>
<li>
<p>正在研究使用磁通电容器平衡负载（错误 5554823）和使用负载分流（错误 5554826）以防止再次发生问题</p>
</li>
<li>
<p>可用性错误预算被摧毁；除非 docbrown 能以事件离奇且不可预见为由获得例外（但一致认为例外的可能性不大），否则推送将被冻结 1 个月。</p>
</li>
</ul>
</li>
</ul>

<strong>寻呼事件</strong>

<ul>
<li>
<p><code>AnnotationConsistencyTooEventual</code>：本周分页 5 次，可能是由于 Bigtables 之间的跨区域复制延迟。</p>
<ul>
<li>
<p>调查仍在进行中，请参见错误 4821600</p>
</li>
<li>
<p>预计很快不会修复，将提高可接受的一致性阈值，以减少无法执行的警报</p>
</li>
</ul>
</li>
</ul>

<strong>非分页事件</strong>

<ul>
<li>
<p>无</p>
</li>
</ul>

<strong>监测变化和/或沉默</strong>

<ul>
<li>
<p><code>AnnotationConsistencyTooEventual</code>可接受的延迟阈值从 60s 提高到 180s，参见 bug 4821600；TODO(martym)。</p>
</li>
</ul>

<strong>生产计划变更</strong>

<ul>
<li>
<p>USA-1 集群在 2015-10-29 至 2015-11-02 期间进行离线维护。</p>
<ul>
<li>
<p>无需回复，流量将自动路由到区域内的其他群集。</p>
</li>
</ul>
</li>
</ul>

<strong>资源</strong>

<ul>
<li>
<p>借用资源应对 sonnet++ 事件，下周将分拆其他服务器实例并归还资源</p>
</li>
<li>
<p>CPU 使用率为 60%，内存为 75%，磁盘为 44%（上周分别为 40%、70% 和 40%）。</p>
</li>
</ul>

<strong>关键服务指标</strong>

<ul>
<li>
<p><strong>确定</strong>99ile 延迟：88 ms &lt; 100 ms SLO 目标 [跟踪 30 天]</p>
</li>
<li>
<p>可用性<strong>不良</strong>：86.95% &lt; 99.99% SLO 目标[跟踪 30 天]</p>
</li>
</ul>

<strong>讨论 / 项目更新</strong>

<ul>
<li>
<p>莫里哀项目两周后启动。</p>
</li>
</ul>

<strong>新行动项目</strong>

<ul>
<li>
<p>TODO(martym)：提高<code>AnnotationConsistencyTooEventual</code> 临界值。</p>
</li>
<li>
<p>TODO(docbrown)：将实例计数返回正常值，并返回资源。<a id="idm46158844591144"></a></p>
</li>
</ul>
