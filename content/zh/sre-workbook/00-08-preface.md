{
  "title": "前言",
  "heading": "前言",
  "weight": 7,
  "translationKey": "sre-workbook/00-08-preface",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/preface01.html",
  "previous": "00-07-foreword-ii",
  "following": "01-how-sre-relates-to-devops"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Preface
-->

<!-- English original
<a id="ref-preface"></a>
-->

<a id="ref-preface"></a>

<!-- English original
When we wrote the original [<em>Site Reliability Engineering</em> book](http://bit.ly/2kIcNYM), we had a goal: explain the philosophy and the principles of production engineering and operations at Google. The book was our attempt to share our teams’ best practices and lessons with the rest of the computing world. We assumed that the SRE book might appeal to a modest number of engineers working in large, reliability-conscious endeavors, and that both the quantity and the focus of the content would tend to limit the book’s appeal.
-->

撰写[《<em>站点可靠性工程</em>》](http://bit.ly/2kIcNYM)时，我们希望向读者介绍 Google 生产工程与运维的理念和原则。我们想借这本书与整个计算机行业分享团队的最佳实践和经验教训。当时我们以为，只有少数从事大规模系统建设、高度关注可靠性的工程师会对这本书感兴趣。书的篇幅和内容的专业性恐怕都会限制它的读者群。

<!-- English original
As it turned out, we were happily mistaken on both counts.
-->

令人欣喜的是，这两个判断都错了。

<!-- English original
To our surprise and delight, the SRE book was a best-seller in computing for an exhilarating period after its release, and it was not just being sold or downloaded; it was being <em>read</em>. We received questions from around the world about the book, the team, the practices, and the outcomes. We were asked to speak about chapters, approaches, and incidents. We found ourselves in the unexpected position of having to turn down outside requests because we were out of cycles.
-->

出乎意料的是，《站点可靠性工程》出版后一度成为计算机类畅销书。更让我们高兴的是，人们买了书、下载了书，还真的在<em>读</em>。世界各地的读者纷纷来信，询问书中的内容、团队的情况、具体做法及其成效。人们还邀请我们就某些章节、方法和事件发表演讲。我们从没想到，自己竟然会忙到不得不谢绝一些邀请。

<!-- English original
Like most success disasters, the SRE book created an opportunity to respond with human effort (“Hire more people! Do more speaking engagements!”) or with something more scalable. And being SREs, it will surprise few readers that we gravitated toward the latter approach. We decided to write a second SRE book—one that expanded on the content we were most frequently being asked to speak about, and that addressed the most common questions readers had about the first book.
-->

和大多数因成功而生的难题一样，这次我们也有两种选择。可以继续投入人力，多招些人、多做些演讲，也可以想办法让同样的投入惠及更多读者。作为 SRE 工程师，我们自然倾向于后一种做法。于是，我们决定再写一本书，深入讨论最常受邀分享的主题，集中回答读者对第一本书提出的常见问题。

<!-- English original
Out of the many different questions, requests, and comments we received about the first SRE book, two themes were particularly interesting to us; if left unaddressed, they were barriers to putting SRE’s lessons to productive use. These themes are colloquially summarized as:
-->

在我们收到的关于第一本 SRE 书的许多不同问题、要求和评论中，有两个主题对我们来说特别有趣；如果没有解决，它们是将 SRE 课程用于富有成效的使用的障碍。这些主题通俗地概括为：

<!-- English original
- Principles are interesting, but how do I turn them into practice in <em>my</em> project/team/company?
- SRE’s approach would not work for me; it is feasible only in Google’s culture, and makes sense only at Google’s scale.
-->

- 原则很有趣，但我如何将它们转化为 <em>my</em> 项目/团队/公司的实践？
- SRE 方法对我不起作用；它仅在 Google 的文化中是可行的，并且仅在 Google 的规模上才有意义。

<!-- English original
The purpose of this second SRE book is (a) to add more implementation detail to the principles outlined in the first volume, and (b) to dispel the idea that SRE is implementable only at “Google scale” or in “Google culture.”
-->

第二本 SRE 书的目的是（a） 在第一卷中概述的原则中添加更多实现细节，以及（b） 消除 SRE 只能在“Google 规模”或“Google 文化”中实现的想法。

<!-- English original
This volume is a <em>companion</em> to the previous work—not a new version. The two books should be taken together as a pair. You will get the most from this book if you’re already familiar with its predecessor. The first SRE book is available [online for free](http://www.google.com/sre).
-->

本卷是与以前的作品的 <em>companion</em> 而不是新版本。这两本书应该作为一对放在一起。如果你已经熟悉它的前身，你将从这本书中获得最大收益。第一本 SRE 书可免费在线 [在线提供](http://www.google.com/sre)。

<!-- English original
By design, the structure of this book roughly follows the structure of the first volume. We want you to be able to read the chapters in tandem. Each chapter in this volume assumes you’re familiar with its counterpart from the previous work; our goal is to allow you to jump back and forth between principle and practice as you go. That way, you can use both volumes as ongoing references.
-->

根据设计，本书的结构大致遵循第一卷的结构。我们希望你能够同时阅读这些章节。本卷中的每一章都假设你熟悉之前作品中的对应部分；我们的目标是让你在原则和实践之间来回跳跃。这样，你可以将这两个卷用作正在进行的引用。

<!-- English original
Next, a word about ethos: We heard from some readers that while describing Google’s journey toward better operations we concentrated too much on <em>just us</em>. Some readers suggested that we were too removed from the practicalities of the world outside Google, and failed to address [the interaction of our ideas](http://bit.ly/2J5S63y) with the principles of DevOps. That’s an entirely fair criticism that we’ve tried to take to heart in this volume.
-->

接下来，关于精神的一句话：我们从一些读者那里听说，在描述 Google 走向更好运营的旅程时，我们过分关注 <em>Just Us</em>。一些读者认为，我们太偏离了 Google 之外的世界的实用性，未能解决 [我们的想法](http://bit.ly/2J5S63y) 与 DevOps 原理的相互作用。这是我们在本卷中试图牢记的一个完全公平的批评。

<!-- English original
However, we do think that the highly opinionated nature of SRE contributes to its usefulness as a discipline. To us that’s a feature, not a bug. We do not advocate that SRE is the only way (or even universally the best way) to build and operate highly reliable systems. It’s just the way that has been most successful for us.
-->

然而，我们确实认为 SRE 的高度固执的性质有助于其作为一门学科的有用性。对我们来说，这是一个功能，而不是一个错误。我们不主张 SRE 是构建和运行高度可靠的系统的唯一途径（甚至普遍是最好的方式）。这对我们来说是最成功的方式。

<!-- English original
We’ll also spend a few words talking about how SRE and DevOps relate to each other. The important point to keep in mind is that they are not in conflict.
-->

我们还将花几句话讨论 SRE 和 DevOps 之间的关系。要记住的重要一点是它们没有冲突。

<!-- English original
We’d like to acknowledge up front that this volume is necessarily incomplete. The SRE discipline is a broad field even inside the confines of Google, and it is evolving even faster now that it’s practiced widely outside of Google. Rather than go broad and superficial, we focused this volume to answer the most requested implementation details from the first volume.
-->

我们要提前承认这本书必然是不完整的。SRE 学科即使在 Google 的范围内也是一个广泛的领域，现在它在 Google 之外广泛实践，它的发展速度更快。我们没有进行广泛和肤浅的研究，而是将本卷集中在第一卷中最需要的实现细节。

<!-- English original
Finally, this volume and its predecessor are not intended to be gospel. Please don’t treat them that way. Even after all these years, we’re still finding conditions and cases that cause us to tweak (or in some cases, replace) previously firmly held beliefs. SRE is a journey as much as it is a discipline.
-->

最后，本卷及其前身并非旨在成为福音。请不要那样对待他们。即使经过这么多年，我们仍在寻找导致我们调整（或在某些情况下，取代）以前坚定信念的条件和案例。SRE 是一段旅程，就像它是一门学科一样。

<!-- English original
We hope that you enjoy what you read in these pages and find the book useful. Assembling it has been a labor of love. We’re delighted that there’s a growing and skilled community of SRE professionals with whom we can learn and improve.
-->

我们希望你喜欢在这些值班告警中阅读的内容，并发现这本书很有用。集结它一直是爱的劳动。我们很高兴有一个不断发展和熟练的 SRE 专业人士社区，我们可以与他们一起学习和改进。

<!-- English original
As always, your direct feedback is much appreciated. It teaches us something valuable every time you contribute it.
-->

与往常一样，非常感谢你的直接反馈。每次你贡献它时，它都会教会我们一些有价值的东西。

<!-- English original
> <a id="ref-how_to_read_this_book"></a>
>
> **How to Read This Book**
>
> This book is the companion volume to Google’s first book, [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM). To get the most out of this volume, we recommend that you have read, or can refer to, the first SRE book (available to read online for free at [<em>google.com/sre</em>](http://google.com/sre)). The two works complement each other in the following ways:
>
> - The previous work was an introduction to principles and philosophy. This volume concentrates on how those principles are applied. (In a few areas—particularly configuration management and canarying—we also cover some new ground to provide background for the practical treatment of other subjects.)
> - The earlier volume concentrated exclusively on how SRE is practiced at Google. This work includes perspectives from a number of other firms—from traditional enterprises (including The Home Depot and the <em>New York Times</em>) to digital natives (Evernote, Spotify, and others).
> - The first book didn’t directly refer to the larger operations community—especially DevOps—whereas this book speaks directly to how SRE and DevOps relate to each other.
>
> This volume assumes that you will bounce between this volume and its predecessor. You might, for example, read [Chapter 4, “Service Level Objectives”](http://bit.ly/2szBKsK) in the first book and then read its implementation complement ([Chapter 2](02-implementing-slos.md#ref-implementing_slos)) in this volume.
>
> This book assumes that every chapter is just the starting point for a longer discussion and journey. Accordingly, this book is intended to be a conversation starter rather than the last word.
>
> —The Editors
-->

> <a id="ref-how_to_read_this_book"></a>
>
> **如何阅读这本书**
>
> 这本书是 Google 第一本书的配套卷，[<em>SRE</em>](http://bit.ly/2kIcNYM)。为了充分利用本卷，我们建议你阅读或参考第一本 SRE 书籍（可在 [<em>Google.com/SRE</em>](http://google.com/sre) 上免费在线阅读）。这两部作品在以下方面相辅相成：
>
> - 以前的作品是对原则和哲学的介绍。本卷集中于如何应用这些原则。（在一些领域——特别是配置管理和金丝雀部署——我们还涵盖了一些新领域，为其他学科的实际治疗提供背景。）
> - 较早的卷仅集中在 Google 上如何实践 SRE。这项工作包括来自许多其他公司的观点——从传统企业（包括 Home Depot 和 <em>New York Times</em>）到数字原住民（Evernote、Spotify 等）。
> - 第一本书没有直接提到更大的运营社区——尤其是 DevOps——而这本书直接说明了 SRE 和 DevOps 之间的关系。
>
> 本卷假定你将在该卷与其前身之间反弹。例如，你可能会在第一本书中阅读 [第 4 章“服务等级目标”](http://bit.ly/2szBKsK)，然后阅读本卷中的实现补充（[第 2](02-implementing-slos.md#ref-implementing_slos)）。
>
> 这本书假设每一章都只是更长的讨论和旅程的起点。因此，本书旨在成为对话的开始者，而不是最后的话语。
>
> ——编辑

<!-- English original
<a id="ref-_conventions_used_in_this_book"></a>
-->

<a id="ref-_conventions_used_in_this_book"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Conventions Used in This Book
-->

## 本书的排版约定

<!-- English original
The following typographical conventions are used in this book:
-->

本书中使用了以下印刷约定：

<!-- English original
**<em>Italic</em>**
-->

**<em>斜体</em>**

<!-- English original
Indicates new terms, URLs, email addresses, filenames, and file extensions.
-->

指示新的术语、URL、电子邮件地址、文件名和文件扩展名。

<!-- English original
**`Constant width`**
-->

**`Constant width`**

<!-- English original
Used for program listings, as well as within paragraphs to refer to program elements such as variable or function names, databases, data types, environment variables, statements, and keywords.
-->

用于程序列表，以及段落中用于引用程序元素，例如变量或函数名称、数据库、数据类型、环境变量、语句和关键字。

<!-- English original
**<strong>`Constant width bold`</strong>**
-->

**<strong>`Constant width bold`</strong>**

<!-- English original
Shows commands or other text that should be typed literally by the user.
-->

显示应由用户字面意思键入的命令或其他文本。

<!-- English original
**<em>`Constant width italic`</em>**
-->

**<em>`Constant width italic`</em>**

<!-- English original
Shows text that should be replaced with user-supplied values or by values determined by context.
-->

显示应由用户提供的值或由上下文确定的值替换的文本。

<!-- English original
> **Tip**
>
> This element signifies a tip or suggestion.
-->

> **小费**
>
> 这个元素表示提示或建议。

<!-- English original
> **Note**
>
> This element signifies a general note.
-->

> **注意**
>
> 该元素表示一般注释。

<!-- English original
> **Warning**
>
> This element indicates a warning or caution.
-->

> **警告**
>
> 此元素表示警告或警告。

<!-- English original
<a id="ref-_safari_books_online"></a>
-->

<a id="ref-_safari_books_online"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## O’Reilly Safari
-->

## O’Reilly Safari

<!-- English original
> **Note**
>
> [<em>Safari</em>](http://oreilly.com/safari) (formerly Safari Books Online) is a membership-based training and reference platform for enterprise, government, educators, and individuals.
-->

> **注意**
>
> [<em>Safari</em>](http://oreilly.com/safari)（前身为 Safari Books Online）是面向企业、政府、教育工作者和个人的基于会员资格的培训和参考平台。

<!-- English original
Members have access to thousands of books, training videos, Learning Paths, interactive tutorials, and curated playlists from over 250 publishers, including O’Reilly Media, Harvard Business Review, Prentice Hall Professional, Addison-Wesley Professional, Microsoft Press, Sams, Que, Peachpit Press, Adobe, Focal Press, Cisco Press, John Wiley &amp; Sons, Syngress, Morgan Kaufmann, IBM Redbooks, Packt, Adobe Press, FT Press, Apress, Manning, New Riders, McGraw-Hill, Jones &amp; Bartlett, and Course Technology, among others.
-->

会员可以访问来自 250 多家出版商的数千本书、培训视频、学习路径、交互式教程和精选播放列表，包括 O'Reilly Media、哈佛商业评论、Prentice Hall Professional、Addison-Wesley Professional、Microsoft Press、SAMS、QUE、Peachpit Press、Adobe、Focal Press、Cisco Press、John Wiley &amp; Syngress、Syngress、Morgan Kaufmann、IBM Redbooks、Packt、Adobe Press、Ft Press、Apress、Manning、New Riders、McGraw-Hill、Jones &amp; 巴特利特和课程技术等。

<!-- English original
For more information, please visit [<em>http://oreilly.com/safari</em>](http://www.oreilly.com/safari).
-->

如需更多信息，请访问 [<em>http://oreilly.com/safari</em>](http://www.oreilly.com/safari)。

<!-- English original
<a id="ref-_how_to_contact_us"></a>
-->

<a id="ref-_how_to_contact_us"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
## How to Contact Us
-->

## 联系我们

<!-- English original
Please address comments and questions concerning this book to the publisher:
-->

请向出版商解决有关本书的评论和问题：

<!-- English original
- O’Reilly Media, Inc.
- 1005 Gravenstein Highway North
- Sebastopol, CA 95472
- 800-998-9938 (in the United States or Canada)
- 707-829-0515 (international or local)
- 707-829-0104 (fax)
-->

- 奥莱利媒体公司
- 1005 格拉文斯坦高速公路北
- 塞巴斯托波尔，CA 95472
- 800-998-9938（在美国或加拿大）
- 707-829-0515（国际或本地）
- 707-829-0104（传真）

<!-- English original
We have a web page for this book, where we list errata, examples, and any additional information. You can access this page at [<em>http://bit.ly/siteReliabilityWkbk</em>](http://bit.ly/siteReliabilityWkbk).
-->

本书有一个网页，其中列出了勘误、示例和任何其他信息。你可以在 [<em>http://bit.ly/siteReliabilityWkbk</em>](http://bit.ly/siteReliabilityWkbk) 访问此页面。

<!-- English original
To comment or ask technical questions about this book, send email to [<em>bookquestions@oreilly.com</em>](mailto:bookquestions@oreilly.com).
-->

要评论或询问有关本书的技术问题，请发送电子邮件至 [<em>bookquestions@oreilly.com</em>](mailto:bookquestions@oreilly.com)。

<!-- English original
For more information about our books, courses, conferences, and news, see our website at [<em>http://www.oreilly.com</em>](http://www.oreilly.com).
-->

有关我们的书籍、课程、会议和新闻的更多信息，请参阅我们的网站 [<em>http://www.oreilly.com</em>](http://www.oreilly.com)。

<!-- English original
Find us on Facebook: [<em>http://facebook.com/oreilly</em>](http://facebook.com/oreilly)
-->

在 Facebook 上找到我们： [<em>http://facebook.com/oreilly</em>](http://facebook.com/oreilly)

<!-- English original
Follow us on Twitter: [<em>http://twitter.com/oreillymedia</em>](http://twitter.com/oreillymedia)
-->

在推特上关注我们： [<em>http://twitter.com/oreillymedia</em>](http://twitter.com/oreillymedia)

<!-- English original
Watch us on YouTube: [<em>http://www.youtube.com/oreillymedia</em>](http://www.youtube.com/oreillymedia)
-->

在 YouTube 上观看我们： [<em>http://www.youtube.com/oreillymedia</em>](http://www.youtube.com/oreillymedia)

<!-- English original
<a id="ref-acknowledgments"></a>
-->

<a id="ref-acknowledgments"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
## Acknowledgments
-->

## 致谢

<!-- English original
This book is the product of the enthusiastic and generous contributions of more than 100 people, including authors, tech writers, and reviewers. Each chapter has a byline for the individual authors and tech writers. We’d also like to take a moment to thank everyone not listed there.
-->

这本书是作者、技术作家和审稿人等 100 多人的热情和慷慨贡献的产物。每章都有一个作者和技术作者的署名。我们还想花点时间感谢没有在那里列出的每个人。

<!-- English original
We would like to thank the following reviewers for providing valuable (and sometimes pointed) feedback: Abe Hassan, Alex Perry, Cara Donnelly, Chris Jones, Cody Smith, Dermot Duffy, Jarrod Todd, Jay Judkowitz, John T. Reese, Liz Fong-Jones, Mike Danese, Murali Suriar, Narayan Desai, Niccolò Cascarano, Ralph Pearson, Salim Virji, Todd Underwood, Vivek Rau, and Zoltan Egyed.
-->

我们要感谢以下审稿人提供有价值的（有时是尖锐的）反馈：Abe Hassan、Alex Perry、Cara Donnelly、Chris Jones、Cody Smith、Dermot Duffy、Jarrod Todd、Jay Judkowitz、John T. Reese，Liz Fong-Jones、Mike Danese、Murali Suriar、Narayan Desai、Niccolò Cascarano、Ralph Pearson、Salim Virji、Todd Underwood、Vivek Rau 和 Zoltan Egyed。

<!-- English original
We would like to express our deepest appreciation to the following people for serving as our overall quality bar for this volume. They made substantial contributions throughout the entire volume: Alex Matey, Max Luebbe, Matt Brown, and JC van Winkel.
-->

我们要对以下人员表示最深切的感谢，因为我们是本卷的整体质量标准。他们在整本书中做出了重大贡献：Alex Matey、Max Luebbe、Matt Brown 和 JC Van Winkel。

<!-- English original
As the leaders of Google SRE, Benjamin Treynor Sloss and Ben Lutch were this book’s primary executive sponsors within Google; their strong and unwavering belief in a follow-up project that was a worthy companion of the first SRE book was essential to making this book happen.
-->

作为 Google SRE 的领导者，Benjamin Treynor Sloss 和 Ben Lutch 是这本书在 Google 中的主要执行赞助商；他们坚定而坚定地相信后续项目是第一本 SRE 书的有价值的伴侣，这对于使这本书发生至关重要。

<!-- English original
While the authors and technical writers are specifically acknowledged in each chapter, we’d like to recognize those that contributed to each chapter by providing thoughtful input, discussion, and review. In chapter order, they are:
-->

虽然每章都特别承认作者和技术作者，但我们希望通过提供深思熟虑的意见、讨论和复习来表彰那些为每章做出贡献的人。按章节顺序，它们是：

<!-- English original
- <strong>[Chapter 2](02-implementing-slos.md#ref-implementing_slos):</strong> Javier Kohen, Patrick Eaton, Richard Bondi, Yaniv Aknin
- <strong>[Chapter 4](04-monitoring.md#ref-monitoring):</strong> Alex Matey, Clint Pauline, Cody Smith, JC van Winkel, Ola Kłapcińska, Štěpán Davidovič
- <strong>[Chapter 5](05-alerting-on-slos.md#ref-alerting_on_slos):</strong> Alex Matey, Clint Pauline, Cody Smith, Iain Cooke, JC van Winkel, Štěpán Davidovič
- <strong>[Chapter 6](06-eliminating-toil.md#ref-eliminating_toil):</strong> Dermot Duffy, James O’Keeffe, Stephen Thorne
- <strong>[Chapter 7](07-simplicity.md#ref-simplicity):</strong> Mark Brody
- <strong>[Chapter 8](08-on-call.md#ref-on_call):</strong> Alex Perry, Alex Hidalgo, David Huska, Sebastian Kirsch, Sabrina Farmer, Steven Carstensen, Liz Fong-Jones, Nandu Shah (Evernote), Robert Holley (Evernote)
- <strong>[Chapter 9](09-incident-response.md#ref-incident_response):</strong> Alex Hidalgo, Alex Matey, Alex Perry, Dave Rensin, Matt Brown, Tor Gunnar Houeland, Trevor Strohman
- <strong>[Chapter 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure):</strong> John T. Reese
- <strong>[Chapter 11](11-managing-load.md#ref-managing_load):</strong> Daniel E. Eisenbud, Dave Rensin, Dmitry Nefedkin, Dževad Trumić, Edward Wu (Niantic), JC van Winkel, Lucas Pereira, Luke Stone, Matt Brown, Natalia Sakowska, Niall Richard Murphy, Phil Keslin (Niantic), Rita Sodt, Scott Devoid, Simon Donovan, Tomasz Kulczyński
- <strong>[Chapter 12](12-introducing-non-abstract-large-system-design.md#ref-introducing_non_abstract_large_system_des):</strong> Ivo Krka, Matt Brown, Nicky Nicolosi, Tanya Reilly
- <strong>[Chapter 13](13-data-processing-pipelines.md#ref-data_processing_pipelines):</strong> Bartosz Janota (Spotify), Cara Donnelly, Chris Farrar, Johannes Rußek (Spotify), Max Charas, Max Luebbe, Michelle Duffy, Nelson Arapé (Spotify), Riccardo Petrocco (Spotify), Rickard Zwahlen (Spotify), Robert Stephenson (Spotify), Steven Thurgood
- <strong>[Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices):</strong> Charlene Perez, Dave Cunningham, Dave Rensin, JC van Winkel, John Reese, Stephen Thorne
- <strong>[Chapter 15](15-configuration-specifics.md#ref-configuration_specifics):</strong> Alex Matey, Bo Shi, Charlene Perez, Dave Rensin, Eric Johnson, Juliette Benton, Lars Wander, Mike Danese, Narayan Desai, Niall Richard Murphy, Štěpán Davidovič, Stephen Thorne
- <strong>[Chapter 16](16-canarying-releases.md#ref-canarying_releases):</strong> Alex Matey, Liz Fong-Jones, Max Luebbe
- <strong>[Chapter 17](17-identifying-and-recovering-from-overload.md#ref-identifying_and_recovering_from_overload):</strong> Andrew Harvey, Aleksander Szymanek, Brad Kratochvil, Ed Wehrwein, Duncan Sargeant, Jessika Reissland, Matt Brown, Piotr Sieklucki and Thomas Adamcik
- <strong>[Chapter 18](18-sre-engagement-model.md#ref-sre_engagement_model):</strong> Brian Balser (<em>New York Times</em>), Deep Kapadia (<em>New York Times</em>), Michelle Duffy, Xavier Llorà
- <strong>[Chapter 19](19-sre-reaching-beyond-your-walls.md#ref-sre_reaching_beyond_your_walls):</strong> Matt Brown
- <strong>[Chapter 20](20-sre-team-lifecycles.md#ref-sre_team_lifecycles):</strong> Brian Balser (<em>New York Times</em>), Christophe Kalt, Daniel Rogers, Max Luebbe, Niall Richard Murphy, Ramón Medrano Llamas, Richard Bondi, Steven Carstensen, Stephen Thorne, Steven Thurgood, Thomas Wright
- <strong>[Chapter 21](21-organizational-change-management-in-sre.md#ref-organizational_change_management_in_sre):</strong> Dave Rensin, JC Van Winkel, Max Luebbe, Ronen Louvton, Stephen Thorne, Tom Feiner, Tsiki Rosenman
-->

- <strong>[第 2 章](02-implementing-slos.md#ref-implementing_slos)：</strong> Javier Kohen、Patrick Eaton、Richard Bondi、Yaniv Aknin
- <strong>[第 4 章](04-monitoring.md#ref-monitoring)：</strong> Alex Matey、Clint Pauline、Cody Smith、JC van Winkel、Ola Kłapcińska、Štěpán Davidovič
- <strong>[第 5 章](05-alerting-on-slos.md#ref-alerting_on_slos)：</strong>Alex Matey，Clint Pauline，Cody Smith，Iain Cooke
- <strong>[第 6 章](06-eliminating-toil.md#ref-eliminating_toil)：</strong>Dermot Duffy，James O’Keeffe，Stephen Thorne
- <strong>[第 7 章](07-simplicity.md#ref-simplicity)：</strong>Mark Brody
- <strong>[第 8 章](08-on-call.md#ref-on_call)：</strong>Alex Perry，Alex Hidalgo，David Huska，Sebastian Kirsch，Sabrina Farmer，Steven Carstensen，Liz Fong-Jones，Nandu Shah（Evernote），Robert Holley （Evernote）
- <strong>[第 9 章](09-incident-response.md#ref-incident_response)：</strong> Alex Matey，Alex Perry，Dave Rensin，Matt Brown，Tor Gunnar Houeland
- <strong>[第 10 章](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure)：</strong>John T. Reese
- <strong>[第 11 章](11-managing-load.md#ref-managing_load)：</strong> Daniel E. Eisenbud, Dave Rensin, Dmitry Nefedkin, Dževad Trumić, Edward Wu (Niantic), JC Van Winkel, Lucas Pereira, Luke Stone，Matt Brown，Natalia Sakowska，Niall Richard Murphy，Phil Keslin（Niantic），Rita Sodt，Scott Devoid，Simon Donovan，Tomasz Kulczyński
- <strong>[第 12 章](12-introducing-non-abstract-large-system-design.md#ref-introducing_non_abstract_large_system_des)：</strong>Ivo Krka，Matt Brown，Nicky Nicolosi，Tanya Reilly
- <strong>[第 13 章](13-data-processing-pipelines.md#ref-data_processing_pipelines)：</strong> Bartosz Janota (Spotify)、Cara Donnelly、Chris Farrar、Johannes Rußek(Spotify)、Max Charas、Max Luebbe、Michelle Duffy、Nelson Arapé（Spotify），Riccardo Petrocco（Spotify），Rickard Zwahlen（Spotify），Robert Stephenson（Spotify），Steven Thurgood
- <strong>[第 14 章](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices)：</strong> Charlene Perez，Dave Cunningham，Dave Rensin，JC van Winkel，John Reese，Stephen Thorne
- <strong>[第 15 章](15-configuration-specifics.md#ref-configuration_specifics)：</strong>Alex Matey，Bo Shi，Charlene Perez，Dave Rensin，Eric Johnson，Juliette Benton，Lars Wander，Narayan Desai，Niall Richard Murphy，Stephen Thorne
- <strong>[第 16 章](16-canarying-releases.md#ref-canarying_releases)：</strong> Alex Matey，Liz Fong-Jones，Max Luebbe
- <strong>[第 17 章](17-identifying-and-recovering-from-overload.md#ref-identifying_and_recovering_from_overload)：</strong>Andrew Harvey，Aleksander Szymanek，Brad Kratochvil，Ed Wehrwein，Duncan Sargeant，Jessika Reissland，Matt Brown，Piotr Sieklucki和 Thomas Adamcik
- <strong>[第 18 章](18-sre-engagement-model.md#ref-sre_engagement_model)：</strong>Brian Balser（<em>纽约时报</em>），Deep Kapadia（<em>纽约时报</em>），Michelle Duffy，Xavier Llorà
- <strong>[第 19 章](19-sre-reaching-beyond-your-walls.md#ref-sre_reaching_beyond_your_walls)：</strong>Matt Brown
- <strong>[第 20 章](20-sre-team-lifecycles.md#ref-sre_team_lifecycles)：</strong>Brian Balser（<em>纽约时报</em>），Christophe Kalt，Daniel Rogers，Max Luebbe，Niall Richard Murphy，Ramón Medrano Llamas，Richard Bondi，Steven Carstensen，Stephen Thorne，Steven Thurgood，Thomas Wright
- <strong>[第 21 章](21-organizational-change-management-in-sre.md#ref-organizational_change_management_in_sre)：</strong>Dave Rensin，JC van Winkel，Max Luebbe，Ronen Louvton，Stephen Thorne，Tom Feiner，Tsiki Rosenman

<!-- English original
We are also grateful to the following contributors, who supplied significant expertise or resources, or had some otherwise excellent effect on this work: Caleb Donaldson, Charlene Perez, Evan Leonard, Jennifer Petoff, Juliette Benton, and Lea Miller.
-->

我们也感谢以下贡献者，他们提供了重要的专业知识或资源，或者对这项工作产生了一些其他出色的影响：Caleb Donaldson、Charlene Perez、Evan Leonard、Jennifer Petoff、Juliette Benton 和 Lea Miller。

<!-- English original
We very much appreciate the thoughtful and in-depth feedback that we received from industry reviewers: Mark Burgess, David Blank-Edelman, John Looney, Jennifer Davis, Björn Rabenstein, Susan Fowler, Thomas A. Limoncelli, James Meickle, Theo Schlossangle, Jez Humble, Alice Goldfuss, Arup Chakrabarti, John Allspaw, Angus Lees, Eric Liang, Brendan Gregg, and Bryan Liles.
-->

我们非常感谢我们从行业评论家那里得到的深思熟虑和深入的反馈：Mark Burgess、David Blank-Edelman、John Looney、Jennifer Davis、Björn Rabenstein、Susan Fowler、Thomas A. Limoncelli、James Meickle、Theo Schlossangle、Jez Humble、Alice Goldfuss、Arup Chakrabarti、John Allspaw、Angus Lees、Eric Liang、Brendan Gregg 和 Bryan Liles。

<!-- English original
We would like to extend a special thanks to Shylaja Nukala, who generously committed the time and skills of the SRE Technical Writing Team. She enthusiastically supported their necessary and valued efforts.
-->

我们要特别感谢 Shylaja Nukala，他慷慨地致力于 SRE 技术写作团队的时间和技能。她热情地支持他们必要和有价值的努力。

<!-- English original
Thanks also to the O’Reilly Media team—Virginia Wilson, Kristen Brown, Rachel Monaghan, Nikki McDonald, Melanie Yarbrough, and Gloria Lukos—for their help and support making the book a reality in our ambitious timeline.
-->

还要感谢 O'Reilly 媒体团队——Virginia Wilson、Kristen Brown、Rachel Monaghan、Nikki McDonald、Melanie Yarbrough 和 Gloria Lukos——他们的帮助和支持使这本书在我们雄心勃勃的时间线中成为现实。

<!-- English original
And an <em>extra</em> special thanks to Niall Richard Murphy: despite the fact that he moved on from Google before this book hit the shelves, his continual insights and dedication were crucial for getting a goodly portion of meaningful content over the finish line. His leadership, thoughtfulness, tenacity, and wit are nothing short of inspirational!
-->

以及 <em>Extra</em> 特别感谢 Niall Richard Murphy：尽管他在这本书上架之前从 Google 转会，但他的持续洞察力和奉献精神对于在终点线上获得大量有意义的内容至关重要。他的领导、体贴、坚韧和机智简直是鼓舞人心的！

<!-- English original
Finally, the editors would also like to personally thank the following people:
-->

最后，编辑们还要亲自感谢以下人员：

<!-- English original
- <strong>Betsy Beyer:</strong> To Grandmother, my go-to source for encouragement, inspiration, popcorn, pep, and puzzling. You made both this book and my everyday life better! To Duzzie, Hammer, Joan, Kiki, and Mini (note the alphabetical order—ha!) who helped shape me into the obsessive writer slash person I am today. And of course, Riba, for providing the DMD and other provisions necessary to fuel this effort.
- <strong>Niall Richard Murphy:</strong> To Léan, Oisín, Fiachra, and Kay, north stars. To someone whose protestations of self-interest are entirely out of odds with how he acts. To Sharon, more influential than she knows. To Alex, in a light-filled sitting room, with a cup of tea, a book, a box of dice, and thou.
- <strong>Stephen Thorne:</strong> To my mum and dad, who have always encouraged me to push myself. To my wife, Elspeth. To my colleagues who have given me more respect and encouragement than I think I deserve: Ola, Štěpán, Perry, and David.
- <strong>Dave Rensin:</strong> After I wrote my first book, I swore I’d never write another. That was six books ago and I say exactly the same thing each time. To my wife, Lia, who gives me the space to do it and never says “I told you so.” (Even though she tells me so.) To my colleagues at Google—and particularly to the family of SRE—who have taught me more these last few years about production engineering at scale than I had learned in the previous 20. Finally, to Benjamin Treynor Sloss, who interviewed me and convinced me to come to Google in the first place.
- <strong>Kent Kawahara:</strong> To my parents, Denby and Setsuko, and my Aunt Asako for helping me get to where I am. To my siblings, Randy and Patti, for their support over the years. To my wife, Angela, and my sons, Ryan, Ethan, and Brady, for their love and support. Finally, to the core team of Dave, Betsy, Niall, Juliette, and Stephen, I feel honored to have worked with you on this project.
-->

- <strong>Betsy Beyer：</strong> 致祖母，我的鼓励、灵感、爆米花、鼓舞和令人费解的来源。你让这本书和我的日常生活变得更好！致 Duzzie、Hammer、Joan、Kiki 和 Mini（注意字母顺序——哈！），他们帮助我将我塑造成了今天的痴迷作家 Slash Person。当然，Riba 提供了 DMD 和其他为推动这项工作所必需的规定。
- <strong>Niall Richard Murphy：</strong> 到 Léan、Oisín、Fiachra 和 Kay，North Stars。对于那些对自身利益的抗议完全不符合他的行为方式的人来说。对莎伦来说，比她所知道的更有影响力。致 Alex，在一个光明的客厅里，拿着一杯茶、一本书、一盒骰子和你。
- <strong>Stephen Thorne：</strong> 献给我的妈妈和爸爸，他们一直鼓励我推动自己。给我的妻子，埃尔斯佩斯。致我的同事们给了我比我认为的更多的尊重和鼓励：Ola、Štěpán、Perry 和 David。
- <strong>Dave Rensin：</strong> 在我写了我的第一本书之后，我发誓我永远不会写另一本书。那是六本书前的事了，我每次都说同样的话。给我的妻子莉亚，她给了我做这件事的空间，从不说“我告诉过你”。（尽管她告诉我。）我在 Google 的同事——尤其是 SRE 大家庭——在过去几年里，他们教会了我更多关于生产工程的知识，而不是我在过去 20 年学到的知识。最后，感谢采访我并说服的 Benjamin Treynor Sloss 我首先来 Google。
- <strong>Kent Kawahara：</strong> 感谢我的父母 Denby 和 Setsuko，以及我的 Asako 阿姨帮助我到达现在的位置。感谢我的兄弟姐妹兰迪和帕蒂，他们多年来的支持。感谢我的妻子安吉拉和我的儿子瑞恩、伊桑和布雷迪，感谢他们的爱和支持。最后，对于 Dave、Betsy、Niall、Juliette 和 Stephen 的核心团队，我很荣幸能与你一起参与这个项目。
