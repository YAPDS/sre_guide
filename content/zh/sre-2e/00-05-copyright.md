{
  "title": "版权页",
  "heading": "版权页",
  "weight": 4,
  "translationKey": "sre-2e/00-05-copyright",
  "original": false,
  "math": false,
  "previous": "00-04-title-page",
  "following": "00-06-dedication"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/4)

<!-- English original
# Site Reliability Engineering
-->


<!-- English original
Edited by Betsy  Beyer, Chris  Jones, Christof  Leng, David  Huska, Jennifer  Petoff, and Niall  Richard  Murphy
-->

编者：Betsy Beyer、Chris Jones、Christof Leng、David Huska、Jennifer Petoff、Niall Richard Murphy

<!-- English original
Copyright © 2026 Google LLC and Niall Murphy. All rights reserved.
-->

© 2026 Google LLC 和 Niall Murphy 版权所有。保留一切权利。

<!-- English original
Published by O’Reilly Media, Inc., 141 Stony Circle, Suite 195, Santa Rosa, CA 95401.
-->

本书由 O’Reilly Media, Inc. 出版。出版方地址为 141 Stony Circle, Suite 195, Santa Rosa, CA 95401。

<!-- English original
O’Reilly books may be purchased for educational, business, or sales promotional use. Online editions are also available for most titles ([http://oreilly.com](http://oreilly.com)). For more information, contact our corporate/institutional sales department: 800-998-9938 or *corporate@oreilly.com*.

- Acquisitions Editor: Andy Kwan
- Development Editor: Jill Leonard
- Production Editor: Clare Laylock
- Copyeditor: Rachel Wheeler
- Proofreader: Piper Content Partners
- Indexer: nSight, Inc.
- Cover Designer: Susan Brown
- Cover Illustrator: José Marzan Jr.
- Interior Designer: David Futato
- Interior Illustrator: Kate Dullea

- April 2016: First Edition
- September 2026: Second Edition
-->

如有教育、商业或销售推广需要，可采购 O’Reilly 图书。多数书目也有[在线版](http://oreilly.com)。如需了解采购详情，请致电 800-998-9938 或发送邮件至 *corporate@oreilly.com*，联系 O’Reilly 的企业与机构销售部。

- 选题编辑：Andy Kwan
- 内容编辑：Jill Leonard
- 制作编辑：Clare Laylock
- 文字编辑：Rachel Wheeler
- 校对：Piper Content Partners
- 索引编制：nSight, Inc.
- 封面设计：Susan Brown
- 封面插图：José Marzan Jr.
- 内页版式设计：David Futato
- 内页插图：Kate Dullea

- 2016 年 4 月：第一版
- 2026 年 9 月：第二版

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Revision History for the Second Edition

- 2026-09-16: First Release
-->

## 第二版修订记录

- 2026-09-16：首次发行

<!-- English original
See [http://oreilly.com/catalog/errata.csp?isbn=9798341607682](http://oreilly.com/catalog/errata.csp?isbn=9798341607682) for release details.
-->

有关发行详情，请参阅[本书勘误页](http://oreilly.com/catalog/errata.csp?isbn=9798341607682)。

<!-- English original
The O’Reilly logo is a registered trademark of O’Reilly Media, Inc. *Site Reliability Engineering*, the cover image, and related trade dress are trademarks of O’Reilly Media, Inc.
-->

O’Reilly 标志是 O’Reilly Media, Inc. 的注册商标。书名《*站点可靠性工程*》、封面图像及相关商业外观均为 O’Reilly Media, Inc. 的商标。

<!-- English original
The views expressed in this work are those of the authors and do not represent the publisher’s views. While the publisher and the authors have used good faith efforts to ensure that the information and instructions contained in this work are accurate, the publisher and the authors disclaim all responsibility for errors or omissions, including without limitation responsibility for damages resulting from the use of or reliance on this work. Use of the information and instructions contained in this work is at your own risk. If any code samples or other technology this work contains or describes is subject to open source licenses or the intellectual property rights of others, it is your responsibility to ensure that your use thereof complies with such licenses and/or rights.
-->

本书所述观点属于作者，不代表出版方的观点。出版方和作者已本着诚信原则，尽力确保本书所载信息和说明准确。出版方和作者对任何错误或遗漏均不承担责任，包括但不限于因使用或依赖本书而产生的损害赔偿责任。读者使用本书所载信息和说明，须自行承担风险。如果本书收录或介绍的示例代码或其他技术受开源许可证或他人的知识产权约束，读者有责任确保自己的使用方式遵守所有适用的许可条款和知识产权要求。

<!-- English original
*Site Reliability Engineering*, 2nd edition, is available under the Creative Commons Attribution-Noncommercial-No Derivative Works 4.0 International Public License (CC BY-NC-ND 4.0). The authors maintain an online version at [*sre.google/books*](https://sre.google/books).
-->

《*站点可靠性工程*》第二版依据「知识共享署名—非商业性使用—禁止演绎 4.0 国际公共许可协议」（CC BY-NC-ND 4.0）提供。作者在 [*sre.google/books*](https://sre.google/books) 维护本书的在线版。

<!-- English original
979-8-341-60768-2
-->

979-8-341-60768-2

<!-- English original
\[LSI\]
-->

\[LSI\]

<!-- English original
---

[← Previous](00-04-Title-Page.md) · [Contents](00-00-Contents.md) · [Next →](00-06-Dedication.md)
-->
