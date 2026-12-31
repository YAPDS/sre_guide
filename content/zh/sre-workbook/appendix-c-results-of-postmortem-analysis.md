{
  "title": "附录 C　事后复盘分析结果",
  "heading": "附录 C　事后复盘分析结果",
  "weight": 35,
  "translationKey": "sre-workbook/appendix-c-results-of-postmortem-analysis",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/app03.html",
  "previous": "appendix-b-example-error-budget-policy",
  "following": "back-matter-01-index"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Appendix C. Results of Postmortem Analysis
-->

<!-- English original
<a id="ref-results_of_postmortem_analysis"></a>
-->

<a id="ref-results_of_postmortem_analysis"></a>

<!-- English original
At Google, we have a standard postmortem template that allows us to consistently capture the incident root cause and trigger, <a id="ref-idm140087951384416"></a>which enables trend analysis.<a id="ref-idm140087951385872"></a><a id="ref-idm140087951383344"></a> We use this trend analysis to help us target improvements that address systemic <a id="ref-idm140087951380624"></a>root-cause types, such as faulty software interface design or immature change deployment planning. [Table C-1](#ref-top_eight_outage_triggerscomma_2010en_das) shows the breakdown of our top eight triggers for outages, based on a sample of thousands of postmortems over the last seven years.
-->

Google 采用统一的事后复盘模板，以一致的方式记录事件的根本原因和触发因素，<a id="ref-idm140087951384416"></a>便于分析趋势。<a id="ref-idm140087951385872"></a><a id="ref-idm140087951383344"></a>借助这些趋势，我们可以有针对性地改进系统，解决反复出现的<a id="ref-idm140087951380624"></a>问题，例如软件接口设计不当或变更部署规划不够成熟。[表 C-1](#ref-top_eight_outage_triggerscomma_2010en_das) 列出了过去七年数千份复盘报告样本中最常见的八类服务中断触发因素及其占比。

<!-- English original
<table class="border" id="ref-top_eight_outage_triggerscomma_2010en_das">
<caption>Table C-1. Top eight outage triggers, 2010–2017</caption>
<tbody>
<tr>
<td>Binary push</td>
<td>37%</td>
</tr>
<tr>
<td>Configuration push</td>
<td>31%</td>
</tr>
<tr>
<td>User behavior change</td>
<td>9%</td>
</tr>
<tr>
<td>Processing pipeline</td>
<td>6%</td>
</tr>
<tr>
<td>Service provider change</td>
<td>5%</td>
</tr>
<tr>
<td>Performance decay</td>
<td>5%</td>
</tr>
<tr>
<td>Capacity management</td>
<td>5%</td>
</tr>
<tr>
<td>Hardware</td>
<td>2%</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-top_eight_outage_triggerscomma_2010en_das">
<caption>表 C-1　2010 至 2017 年最常见的八类服务中断触发因素</caption>
<tbody>
<tr>
<td>发布二进制文件</td>
<td>37%</td>
</tr>
<tr>
<td>推送配置</td>
<td>31%</td>
</tr>
<tr>
<td>用户行为变化</td>
<td>9%</td>
</tr>
<tr>
<td>处理流水线</td>
<td>6%</td>
</tr>
<tr>
<td>服务提供商变更</td>
<td>5%</td>
</tr>
<tr>
<td>性能下降</td>
<td>5%</td>
</tr>
<tr>
<td>容量管理</td>
<td>5%</td>
</tr>
<tr>
<td>硬件</td>
<td>2%</td>
</tr>
</tbody>
</table>

<!-- English original
[Table C-2](#ref-top_five_root_cause_categories_for_outag) presents the top five contributing root-cause categories.
-->

[表 C-2](#ref-top_five_root_cause_categories_for_outag) 列出了最常见的五类根本原因。

<!-- English original
<table class="border" id="ref-top_five_root_cause_categories_for_outag">
<caption>Table C-2. Top five root-cause categories for outages</caption>
<tbody>
<tr>
<td>Software</td>
<td>41.35%</td>
</tr>
<tr>
<td>Development process failure</td>
<td>20.23%</td>
</tr>
<tr>
<td>Complex system behaviors</td>
<td>16.90%</td>
</tr>
<tr>
<td>Deployment planning</td>
<td>6.74%</td>
</tr>
<tr>
<td>Network failure</td>
<td>2.75%</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-top_five_root_cause_categories_for_outag">
<caption>表 C-2　最常见的五类服务中断根本原因</caption>
<tbody>
<tr>
<td>软件</td>
<td>41.35%</td>
</tr>
<tr>
<td>开发流程失效</td>
<td>20.23%</td>
</tr>
<tr>
<td>复杂的系统行为</td>
<td>16.90%</td>
</tr>
<tr>
<td>部署规划</td>
<td>6.74%</td>
</tr>
<tr>
<td>网络故障</td>
<td>2.75%</td>
</tr>
</tbody>
</table>
