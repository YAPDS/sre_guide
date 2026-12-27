{
  "title": "Appendix A. Availability Table",
  "heading": "Appendix A. Availability Table",
  "slug": "availability-table",
  "weight": 43,
  "source": "https://sre.google/sre-book/availability-table/",
  "license": "CC BY-NC-ND 4.0",
  "previous": "34-conclusion",
  "following": "35-b-a-collection-of-best-practices-for-production-services"
}

<a id="appendix_table-of-nines"></a>

Availability is generally calculated based on how long a service was unavailable over some period. Assuming no planned downtime, [Table 1-1](#tablea1) indicates how much downtime is permitted to reach a given availability level.

<table id="tablea1">
<caption class="jumptarget"><span class="label">Table 1-1. </span>Availability table</caption>
<thead>
<tr>
<th align="center"><strong>Availability level</strong></th>
<th align="center" colspan="6"><strong>Allowed unavailability window</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td><p> </p></td>
<td><p><strong>per year</strong></p></td>
<td><p><strong>per quarter</strong></p></td>
<td><p><strong>per month</strong></p></td>
<td><p><strong>per week</strong></p></td>
<td><p><strong>per day</strong></p></td>
<td><p><strong>per hour</strong></p></td>
</tr>
<tr>
<td><p>90%</p></td>
<td><p>36.5 days</p></td>
<td><p>9 days</p></td>
<td><p>3 days</p></td>
<td><p>16.8 hours</p></td>
<td><p>2.4 hours</p></td>
<td><p>6 minutes</p></td>
</tr>
<tr>
<td><p>95%</p></td>
<td><p>18.25 days</p></td>
<td><p>4.5 days</p></td>
<td><p>1.5 days</p></td>
<td><p>8.4 hours</p></td>
<td><p>1.2 hours</p></td>
<td><p>3 minutes</p></td>
</tr>
<tr>
<td><p>99%</p></td>
<td><p>3.65 days</p></td>
<td><p>21.6 hours</p></td>
<td><p>7.2 hours</p></td>
<td><p>1.68 hours</p></td>
<td><p>14.4 minutes</p></td>
<td><p>36 seconds</p></td>
</tr>
<tr>
<td><p>99.5%</p></td>
<td><p>1.83 days</p></td>
<td><p>10.8 hours</p></td>
<td><p>3.6 hours</p></td>
<td><p>50.4 minutes</p></td>
<td><p>7.20 minutes</p></td>
<td><p>18 seconds</p></td>
</tr>
<tr>
<td><p>99.9%</p></td>
<td><p>8.76 hours</p></td>
<td><p>2.16 hours</p></td>
<td><p>43.2 minutes</p></td>
<td><p>10.1 minutes</p></td>
<td><p>1.44 minutes</p></td>
<td><p>3.6 seconds</p></td>
</tr>
<tr>
<td><p>99.95%</p></td>
<td><p>4.38 hours</p></td>
<td><p>1.08 hours</p></td>
<td><p>21.6 minutes</p></td>
<td><p>5.04 minutes</p></td>
<td><p>43.2 seconds</p></td>
<td><p>1.8 seconds</p></td>
</tr>
<tr>
<td><p>99.99%</p></td>
<td><p>52.6 minutes</p></td>
<td><p>12.96 minutes</p></td>
<td><p>4.32 minutes</p></td>
<td><p>60.5 seconds</p></td>
<td><p>8.64 seconds</p></td>
<td><p>0.36 seconds</p></td>
</tr>
<tr>
<td><p>99.999%</p></td>
<td><p>5.26 minutes</p></td>
<td><p>1.30 minutes</p></td>
<td><p>25.9 seconds</p></td>
<td><p>6.05 seconds</p></td>
<td><p>0.87 seconds</p></td>
<td><p>0.04 seconds</p></td>
</tr>
</tbody>
</table>

Using an aggregate unavailability metric (i.e., "<em>X</em>% of all operations failed") is more useful than focusing on outage lengths for services that may be partially available—for instance, due to having multiple replicas, only some of which are unavailable—and for services whose load varies over the course of a day or week rather than remaining constant.

See Equations [Time-based availability](03-Embracing-Risk.md#risk-management_measuring-service-risk_time-availability-equation) and [Aggregate availability](03-Embracing-Risk.md#risk-management_measuring-service-risk_aggregate-availability-equation) in [Embracing Risk](03-Embracing-Risk.md) for calculations.

---

[Source · Google SRE, Appendix A. Availability Table](https://sre.google/sre-book/availability-table/)

Copyright © 2017 Google, Inc. Published by O'Reilly Media, Inc. Licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
