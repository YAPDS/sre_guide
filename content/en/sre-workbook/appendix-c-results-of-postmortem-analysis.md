{
  "title": "Appendix C. Results of Postmortem Analysis",
  "heading": "Appendix C. Results of Postmortem Analysis",
  "weight": 35,
  "translationKey": "sre-workbook/appendix-c-results-of-postmortem-analysis",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/app03.html",
  "previous": "appendix-b-example-error-budget-policy",
  "following": "back-matter-01-index"
}

<a id="ref-results_of_postmortem_analysis"></a>

At Google, we have a standard postmortem template that allows us to consistently capture the incident root cause and trigger, <a id="ref-idm140087951384416"></a>which enables trend analysis.<a id="ref-idm140087951385872"></a><a id="ref-idm140087951383344"></a> We use this trend analysis to help us target improvements that address systemic <a id="ref-idm140087951380624"></a>root-cause types, such as faulty software interface design or immature change deployment planning. [Table C-1](#ref-top_eight_outage_triggerscomma_2010en_das) shows the breakdown of our top eight triggers for outages, based on a sample of thousands of postmortems over the last seven years.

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

[Table C-2](#ref-top_five_root_cause_categories_for_outag) presents the top five contributing root-cause categories.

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
