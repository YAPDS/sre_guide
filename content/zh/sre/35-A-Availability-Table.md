{
  "title": "附录 A. 可用性表",
  "heading": "附录 A. 可用性表",
  "weight": 43,
  "slug": "availability-table",
  "previous": "34-conclusion",
  "following": "35-b-a-collection-of-best-practices-for-production-services",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/app01.html"
}

<a id="appendix_table-of-nines"></a>

<a id="idm46158844974744"></a><a id="idm46158844974072"></a><a id="idm46158844973128"></a><a id="idm46158844972440"></a><a id="idm46158844971752"></a>可用性通常根据服务在某段时间内不可用的时间长短来计算。  假定没有计划停机时间，<a href="#tablea1">表 A-1</a>列出了达到特定可用性水平所允许的停机时间。

<table id="tablea1">
<caption>表 A-1. 可用性表</caption>
<thead>
<tr>
<th><strong>可用性级别</strong></th>
<th colspan="6"><strong>允许的不可用窗口</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td><p> </p></td>
<td><p><strong>每年</strong></p></td>
<td><p><strong>每季度</strong></p></td>
<td><p><strong>每月</strong></p></td>
<td><p><strong>每周</strong></p></td>
<td><p><strong>每天</strong></p></td>
<td><p><strong>每小时</strong></p></td>
</tr>
<tr>
<td><p>90%</p></td>
<td><p>36.5 天</p></td>
<td><p>9 天</p></td>
<td><p>3 天</p></td>
<td><p>16.8 小时</p></td>
<td><p>2.4 小时</p></td>
<td><p>6 分钟</p></td>
</tr>
<tr>
<td><p>95%</p></td>
<td><p>18.25 天</p></td>
<td><p>4.5 天</p></td>
<td><p>1.5 天</p></td>
<td><p>8.4 小时</p></td>
<td><p>1.2 小时</p></td>
<td><p>3 分钟</p></td>
</tr>
<tr>
<td><p>99%</p></td>
<td><p>3.65 天</p></td>
<td><p>21.6 小时</p></td>
<td><p>7.2 小时</p></td>
<td><p>1.68 小时</p></td>
<td><p>14.4 分钟</p></td>
<td><p>36 秒</p></td>
</tr>
<tr>
<td><p>99.5%</p></td>
<td><p>1.83 天</p></td>
<td><p>10.8 小时</p></td>
<td><p>3.6 小时</p></td>
<td><p>50.4 分钟</p></td>
<td><p>7.20 分钟</p></td>
<td><p>18 秒</p></td>
</tr>
<tr>
<td><p>99.9%</p></td>
<td><p>8.76 小时</p></td>
<td><p>2.16 小时</p></td>
<td><p>43.2 分钟</p></td>
<td><p>10.1 分钟</p></td>
<td><p>1.44 分钟</p></td>
<td><p>3.6 秒</p></td>
</tr>
<tr>
<td><p>99.95%</p></td>
<td><p>4.38 小时</p></td>
<td><p>1.08 小时</p></td>
<td><p>21.6 分钟</p></td>
<td><p>5.04 分钟</p></td>
<td><p>43.2 秒</p></td>
<td><p>1.8 秒</p></td>
</tr>
<tr>
<td><p>99.99%</p></td>
<td><p>52.6 分钟</p></td>
<td><p>12.96 分钟</p></td>
<td><p>4.32 分钟</p></td>
<td><p>60.5 秒</p></td>
<td><p>8.64 秒</p></td>
<td><p>0.36 秒</p></td>
</tr>
<tr>
<td><p>99.999%</p></td>
<td><p>5.26 分钟</p></td>
<td><p>1.30 分钟</p></td>
<td><p>25.9 秒</p></td>
<td><p>6.05 秒</p></td>
<td><p>0.87 秒</p></td>
<td><p>0.04 秒</p></td>
</tr>
</tbody>
</table>

对于可能部分可用的服务（例如，由于有多个副本，其中只有部分不可用），以及负载在一天或一周内变化而不是保持不变的服务，使用总体不可用度量（即 "所有操作中有<em>X%</em> 出现故障"）比关注中断长度更有用。

计算方法见<a href="../embracing-risk/#chapter_risk-management">第 3 章</a>公式<a href="../embracing-risk/#risk-management_measuring-service-risk_time-availability-equation">3-1</a>和<a href="../embracing-risk/#risk-management_measuring-service-risk_aggregate-availability-equation">3-2</a>。
