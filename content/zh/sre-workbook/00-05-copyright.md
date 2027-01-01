{
  "title": "版权页",
  "heading": "版权页",
  "weight": 4,
  "translationKey": "sre-workbook/00-05-copyright",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/copyright-page01.html",
  "previous": "00-04-title-page",
  "following": "00-06-foreword-i"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Copyright
-->

<!-- English original
<a id="ref-idm140087959657152"></a>
-->

<a id="ref-idm140087959657152"></a>

<!-- English original
**The Site Reliability Workbook**
-->

**SRE 实践手册**

<!-- English original
<em>edited by Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, and Stephen Thorne</em>
-->

<em>编者：Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, and Stephen Thorne</em>

<!-- English original
Copyright © 2018 Google LLC. All rights reserved.
-->

版权所有 © 2018 Google LLC。保留所有权利。

<!-- English original
Printed in the United States of America.
-->

印刷地：美国

<!-- English original
Published by O’Reilly Media, Inc., 1005 Gravenstein Highway North, Sebastopol, CA 95472.
-->

由 O'Reilly Media, Inc. 出版，1005 Gravenstein Highway North, Sebastopol, CA 95472。

<!-- English original
O’Reilly books may be purchased for educational, business, or sales promotional use. Online editions are also available for most titles ([<em>http://oreilly.com/safari</em>](http://oreilly.com/safari)). For more information, contact our corporate/institutional sales department: 800-998-9938 or <em>corporate@oreilly.com</em>.
-->

O'Reilly 书籍可用于教育、商业或促销用途。大多数标题也提供在线版本（[<em>http://oreilly.com/safari</em>](http://oreilly.com/safari)）。如需更多信息，请联系我们的公司/机构销售部门：800-998-9938 或 <em>corporate@oreilly.com</em>。

<!-- English original
<table class="stafflist_table">
<tbody>
<tr>
<td><p>Acquisitions Editor: Nikki McDonald</p></td>
<td><p>Indexer: Ellen Troutman-Zaig</p></td>
</tr>
<tr>
<td><p>Developmental Editor: Virginia Wilson</p></td>
<td><p>Interior Designer: David Futato</p></td>
</tr>
<tr>
<td><p>Production Editor: Kristen Brown</p></td>
<td><p>Cover Designer: Karen Montgomery</p></td>
</tr>
<tr>
<td><p>Copyeditor: Rachel Monaghan</p></td>
<td><p>Illustrator: Rebecca Demarest</p></td>
</tr>
<tr>
<td><p>Proofreader: Kim Cofer</p></td>
<td><p> </p></td>
</tr>
</tbody>
</table>
-->

<table class="stafflist_table">
<tbody>
<tr>
<td><p>收购编辑：Nikki McDonald</p></td>
<td><p>索引器：Ellen Troutman-Zaig</p></td>
</tr>
<tr>
<td><p>发展编辑：Virginia Wilson</p></td>
<td><p>室内设计师：David Futato</p></td>
</tr>
<tr>
<td><p>制作编辑：Kristen Brown</p></td>
<td><p>封面设计师：Karen Montgomery</p></td>
</tr>
<tr>
<td><p>文案编辑：Rachel Monaghan</p></td>
<td><p>插画家：Rebecca Demarest</p></td>
</tr>
<tr>
<td><p>校对员：Kim Cofer</p></td>
<td><p> </p></td>
</tr>
</tbody>
</table>

<!-- English original
- August 2018: First Edition
-->

- 2018 年 8 月：第一版

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Revision History for the First Edition
-->

## 第一版修订记录

<!-- English original
- 2018-06-08: First Release
- 2018-06-22: Second Release
- 2018-08-10: Third Release
-->

- 2018-06-08：首次发布
- 2018-06-22：第二版
- 2018-08-10：第三版

<!-- English original
See [<em>http://oreilly.com/catalog/errata.csp?isbn=9781492029502</em>](http://oreilly.com/catalog/errata.csp?isbn=9781492029502) for release details.
-->

有关发布的详细信息，请参阅 [<em>http://oreilly.com/catalog/errata.csp?isbn=9781492029502</em>](http://oreilly.com/catalog/errata.csp?isbn=9781492029502)。

<!-- English original
This work is part of a collaboration between O’Reilly and Google. See our [statement of editorial independence](http://www.oreilly.com/about/editorial_independence.html).
-->

这项工作是 O'Reilly 和 Google 合作的一部分。请参阅我们的 [编辑独立声明](http://www.oreilly.com/about/editorial_independence.html)。

<!-- English original
The O’Reilly logo is a registered trademark of O’Reilly Media, Inc. <em>The Site Reliability Workbook</em>, the cover image, and related trade dress are trademarks of O’Reilly Media, Inc.
-->

O'Reilly 徽标是 O'Reilly Media, Inc. 的注册商标。<em>SRE 实践手册</em>、封面图片和相关贸易着装是 O'Reilly Media, Inc. 的商标。

<!-- English original
The views expressed in this work are those of the authors, and do not represent the publisher’s views. While the publisher and the authors have used good faith efforts to ensure that the information and instructions contained in this work are accurate, the publisher and the authors disclaim all responsibility for errors or omissions, including without limitation responsibility for damages resulting from the use of or reliance on this work. Use of the information and instructions contained in this work is at your own risk. If any code samples or other technology this work contains or describes is subject to open source licenses or the intellectual property rights of others, it is your responsibility to ensure that your use thereof complies with such licenses and/or rights.
-->

本文中表达的观点是作者的观点，并不代表出版商的观点。虽然出版商和作者已尽心尽力确保本作品中包含的信息和说明准确无误，但出版商和作者对错误或遗漏的任何责任不承担任何责任，包括但不限于因使用或依赖本作品而造成的损害赔偿责任。使用本作品中包含的信息和说明由你自行承担风险。如果此作品包含或描述的任何代码示例或其他技术受开源许可或其他人的知识产权约束，你有责任确保你的使用符合此类许可和/或权利。

<!-- English original
978-1-492-02950-2
-->

978-1-492-02950-2

<!-- English original
[LSCH]
-->

[LSCH]
