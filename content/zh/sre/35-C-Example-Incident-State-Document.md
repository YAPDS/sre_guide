{
  "title": "附录 C. 事件状态文件示例",
  "heading": "附录 C. 事件状态文件示例",
  "weight": 45,
  "slug": "incident-document",
  "previous": "35-b-a-collection-of-best-practices-for-production-services",
  "following": "35-d-example-postmortem",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/app03.html"
}

<a id="appendix_managing-incidents_template"></a>

<strong>莎士比亚十四行诗++超载：2015-10-21</strong><br/> <a id="idm46158844832392"></a><a id="idm46158844831448"></a>事件管理信息<a href="http://incident-management-cheat-sheet"><em>：http://incident-management-cheat-sheet</em></a>

<em>(通信牵头人将随时更新摘要）。</em><br/> <strong>摘要</strong>：由于新发现的十四行诗不在搜索索引中，莎士比亚搜索服务出现级联故障。

<strong>状态</strong>：激活，事件编号 465

<strong>指挥所</strong>：<code>#shakespeare</code> on IRC

<strong>指挥层级</strong> <em>（所有响应者）</em>

<ul>
<li>
<p>现任事件指挥官： Jennifer</p>
<ul>
<li>
<p>业务负责人：docbrown</p>
</li>
<li>
<p>规划领导：珍妮弗</p>
</li>
<li>
<p>通讯负责人：珍妮弗</p>
</li>
</ul>
</li>
<li>
<p>下一任事件指挥官：<em>待定</em></p>
</li>
</ul>

<em>(至少每四小时更新一次，并在通信领导角色交接时更新）。</em><br/> <strong>详细状态</strong>（最后更新于 2015-10-21 15:28 UTC，更新者：jennifer）

<strong>退出标准：</strong>

<ul>
<li>
<p>莎士比亚搜索语料库中新增十四行诗<strong>TODO</strong></p>
</li>
<li>
<p>在可用性（99.99%）和延迟（99%ile &lt; 100 ms）SLO 范围内持续 30 分钟以上<strong>TODO</strong></p>
</li>
</ul>

<strong>TODO 列表和错误已归档：</strong>

<ul>
<li>
<p>运行 MapReduce 作业，重新索引莎士比亚语料库<strong>已完成</strong></p>
</li>
<li>
<p>借用紧急资源以提高额外能力<strong>DONE</strong></p>
</li>
<li>
<p>启用通量电容器以平衡群集之间的负载（错误 5554823）<strong>TODO</strong></p>
</li>
</ul>

<strong>事件时间轴</strong> <em>（最新时间在前：时间单位为 UTC）</em>

<ul>
<li>
<p>2015-10-21 15:28 UTC jennifer</p>
<ul>
<li>
<p>全球服务能力提高 2 倍</p>
</li>
</ul>
</li>
<li>
<p>2015-10-21 15:21 UTC jennifer</p>
<ul>
<li>
<p>将所有流量导向 USA-2 牺牲群集，并耗尽其他群集的流量，以便它们能从级联故障中恢复，同时启动更多任务</p>
</li>
<li>
<p>MapReduce 索引作业完成，等待 Bigtable 复制到所有集群</p>
</li>
</ul>
</li>
<li>
<p>2015-10-21 15:10 UTC martym</p>
<ul>
<li>
<p>为莎士比亚语料库添加新十四行诗并启动索引 MapReduce</p>
</li>
</ul>
</li>
<li>
<p>2015-10-21 15:04 UTC martym</p>
<ul>
<li>
<p>从<em>shakespeare-discuss@</em>邮件列表获取新发现的十四行诗文本</p>
</li>
</ul>
</li>
<li>
<p>2015-10-21 15:01 UTC docbrown</p>
<ul>
<li>
<p>因连锁故障而宣布发生事故</p>
</li>
</ul>
</li>
<li>
<p>2015-10-21 14:55 UTC docbrown</p>
<ul>
<li>
<p>呼叫器风暴，<code>ManyHttp500s</code> 在所有群组中</p>
</li>
</ul>
</li>
</ul>
