{
  "title": "附录 E. 发射协调核对表",
  "heading": "附录 E. 发射协调核对表",
  "weight": 47,
  "slug": "launch-checklist",
  "previous": "35-d-example-postmortem",
  "following": "35-f-example-production-meeting-minutes",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/app05.html"
}

<a id="appendix_launch-checklist"></a>

<a id="idm46158844679128"></a><a id="idm46158844678168"></a>这是 2005 年左右谷歌最初的 "发射协调清单"，为简洁起见略有删节：

<strong>建筑学</strong>

<ul>
<li>
<p>架构简图、服务器类型、客户请求类型</p>
</li>
<li>
<p>计划客户要求</p>
</li>
</ul>

<strong>机器和数据中心</strong>

<ul>
<li>
<p>机器和带宽、数据中心、N+2 冗余、网络 QoS</p>
</li>
<li>
<p>新域名、DNS 负载均衡</p>
</li>
</ul>

<strong>数量估计、容量和性能</strong>

<ul>
<li>
<p>HTTP 流量和带宽估算，发射 "高峰"，流量组合，6 个月后</p>
</li>
<li>
<p>负载测试、端到端测试、最大延迟时每个数据中心的容量</p>
</li>
<li>
<p>对我们最关心的其他服务的影响</p>
</li>
<li>
<p>存储容量</p>
</li>
</ul>

<strong>系统可靠性和故障切换</strong>

<ul>
<li>
<p>会发生什么？</p>
<ul>
<li>
<p>机器死机、机架故障或群集脱机</p>
</li>
<li>
<p>两个数据中心之间的网络出现故障</p>
</li>
</ul>
</li>
</ul>

<ul>
<li>
<p>对于每种与其他服务器（其后端）对话的服务器：</p>
<ul>
<li>
<p>如何检测后端死机，以及死机时该怎么办</p>
</li>
<li>
<p>如何在不影响客户端或用户的情况下终止或重新启动</p>
</li>
<li>
<p>负载平衡、速率限制、超时、重试和错误处理行为</p>
</li>
</ul>
</li>
<li>
<p>数据备份/恢复、灾难恢复</p>
</li>
</ul>

<strong>监控和服务器管理</strong>

<ul>
<li>
<p>监控内部状态、监控端到端行为、管理警报</p>
</li>
<li>
<p>监测监测</p>
</li>
<li>
<p>重要财务警报和日志</p>
</li>
<li>
<p>在集群环境中运行服务器的技巧</p>
</li>
<li>
<p>不要在自己的服务器代码中给自己发送电子邮件警报，以免邮件服务器崩溃</p>
</li>
</ul>

<strong>安全</strong>

<ul>
<li>
<p>安全设计审查、安全代码审计、垃圾邮件风险、身份验证、SSL</p>
</li>
<li>
<p>启动前可见性/访问控制，各种类型的黑名单</p>
</li>
</ul>

<strong>自动化和人工任务</strong>

<ul>
<li>
<p>更新服务器、数据和配置的方法和变更控制</p>
</li>
<li>
<p>发布流程、可重复构建、实时流量下的金丝雀、分阶段推出</p>
</li>
</ul>

<strong>增长问题</strong>

<ul>
<li>
<p>备用容量、10 倍增长、增长警报</p>
</li>
<li>
<p>可扩展性瓶颈、线性扩展、硬件扩展、所需更改</p>
</li>
<li>
<p>缓存、数据分片/刷新</p>
</li>
</ul>

<strong>外部依赖性</strong>

<ul>
<li>
<p>第三方系统、监控、Network+、流量、发射高峰</p>
</li>
<li>
<p>优雅降级，如何避免意外超时运行第三方服务</p>
</li>
<li>
<p>与 Google 内部的联合合作伙伴、邮件系统和服务保持良好关系</p>
</li>
</ul>

<strong>时间表和推出计划</strong>

<ul>
<li>
<p>硬性期限、外部活动、周一或周五</p>
</li>
<li>
<p>这项服务和其他服务的标准操作程序</p>
</li>
</ul>
