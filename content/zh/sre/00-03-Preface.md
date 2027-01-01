{
  "title": "序言",
  "heading": "序言",
  "weight": 3,
  "slug": "preface",
  "previous": "00-02-foreword",
  "following": "01-00-part-i-introduction",
  "source": "https://learning.oreilly.com/library/view/zhan-dian-ke-kao-xing-gong-cheng/9798341657281/preface01.html"
}

<a id="chapter_preface"></a>

> 本作品已使用人工智能进行翻译。欢迎您提供反馈和意见：[translation-feedback@oreilly.com](mailto:translation-feedback@oreilly.com)

<a id="idm46158850188872"></a>软件工程与生儿育女有一个共同点：分娩<em>前的</em>过程是痛苦而艰难的，但分娩<em>后</em>的过程才是你真正要花费精力的地方。然而，尽管据估计，系统总成本的 40-90% 是在出生后产生的，但软件工程作为一门学科，却花了更多的时间讨论第一个阶段，而不是第二个阶段。<sup><a href="#idm46158850232088" id="idm46158850232088-marker">1</a></sup>流行的行业模式认为，已部署的、可运行的软件在生产过程中已经 "稳定"，因此不需要软件工程师过多关注，这种观点是错误的。因此，透过这一视角，我们可以看到，如果软件工程倾向于关注软件系统的设计与构建，那么就必须有另一门学科来关注软件对象的<em>整个</em>生命周期，即从诞生、部署、运行、完善到最终的和平退役。这门学科使用--也需要使用--广泛的技能，但与其他类型的工程师有着不同的关注点。今天，我们的答案就是谷歌称之为网站可靠性工程（Site Reliability Engineering）的学科。

那么，到底什么是网站可靠性工程（SRE）呢？我们承认这不是一个特别明确的名称--谷歌的几乎所有网站可靠性工程师都会经常被问到这到底是什么，以及他们到底在做什么。

稍微解释一下这个词，首先，SRE 是<em>工程师</em>。我们将计算机科学和工程学原理应用于计算系统的设计和开发：一般来说，是大型分布式系统。有时，我们的任务是与产品开发同行一起编写这些系统的软件；有时，我们的任务是构建这些系统所需的所有附加组件，如备份或负载平衡，最好能跨系统重复使用；有时，我们的任务是找出如何将现有解决方案应用于新问题。

<a id="idm46158850226968"></a>接下来，我们关注<em>系统可靠性</em>。谷歌全天候运营副总裁、SRE 一词的提出者 Ben Treynor Sloss 声称，可靠性是任何产品的最基本特征：如果没有人能使用一个系统，那么这个系统就没什么用！因为可靠性<sup><a href="#idm46158850219416" id="idm46158850219416-marker">2</a></sup>可靠性如此重要，因此 SRE 专注于寻找改进系统设计和运行的方法，使其更具可扩展性、更可靠、更高效。然而，我们在这方面的努力只能达到一定程度：当系统 "足够可靠 "时，我们就会将精力投入到增加功能或构建新产品上。<sup><a href="#idm46158850217352" id="idm46158850217352-marker">3</a></sup>

<a id="idm46158850215400"></a>最后，SRE 的工作重点是运营建立在我们分布式计算系统之上的<em>服务</em>，无论这些服务是星球级的存储、面向数亿用户的电子邮件，还是谷歌的起源--网络搜索。我们名字中的 "网站 "最初指的是 SRE 在维持<em>google.com</em>网站运行方面的作用，尽管我们现在运行着更多的服务，其中许多本身并不是网站--从 Bigtable 等内部基础设施到 Google Cloud Platform 等面向外部开发人员的产品。

<a id="idm46158850271640"></a>虽然我们将 SRE 表述为一门广泛的学科，但它产生于快速发展的网络服务世界并不令人惊奇，或许其起源与我们基础设施的特殊性有关。同样不足为奇的是，在我们可以选择特别关注的所有软件部署后特性中，可靠性被我们视为首要特性。<sup><a href="#idm46158850270184" id="idm46158850270184-marker">4</a></sup>  网络服务领域是一个天然的平台，因为改进和更改服务器端软件的过程是相对封闭的，而且管理更改本身与各种故障紧密相连，因此我们的方法可能会从中产生。

<a id="idm46158850267432"></a>尽管这门学科产生于谷歌以及更广泛的网络社区，但我们认为这门学科的经验适用于其他社区和其他组织。本书试图解释我们是如何做事的：一方面是为了让其他组织能够利用我们所学到的东西，另一方面是为了让我们能够更好地定义角色和术语的含义。为此，我们在编排本书时，尽可能将一般原则和更具体的做法分开，并在适当的地方用谷歌的特定信息来讨论特定主题，我们相信读者会纵容我们这样做，并且不会害怕在他们自己的环境中得出有用的结论。

我们还提供了一些引导性材料--对谷歌生产环境的描述，以及我们的一些内部软件和公开软件之间的映射--这些材料应该有助于理解我们所说的内容的来龙去脉，并使其更直接可用。

当然，归根结底，更加注重可靠性的软件和系统工程本质上是好的。  不过，我们也承认，规模较小的企业可能想知道如何才能更好地利用这里的经验：与安全性一样，越早关注可靠性越好。  这意味着，即使小型企业有许多急需解决的问题，而且你们所做的软件选择可能与 Google 所做的不同，但仍然值得尽早提供轻量级的可靠性支持，因为日后扩展一个结构的成本要低于引入一个不存在的结构的成本。<a href="../part-iv-management/#part_sre-management">第四部分</a>包含了许多培训、沟通和会议方面的最佳实践，我们发现这些实践对我们来说非常有效，其中许多对您的组织来说也可以立即使用。

但是，对于初创企业和跨国公司之间的规模而言，企业中可能已经有人在从事 SRE 工作，但不一定被称为 SRE，也不一定被认可为 SRE。为企业提高可靠性的另一种方法是正式认可这项工作，或者找到这些人并对他们的工作给予奖励。他们是站在看待世界的一种方式和另一种方式之间的边缘的人：就像牛顿，他有时不是被称为世界上第一个物理学家，而是被称为世界上最后一个炼金术士。

<a id="idm46158850319624"></a>从历史的角度看，那么，回顾过去，谁可能是第一个 SRE 呢？

我们愿意认为，从麻省理工学院借调到阿波罗计划工作的Margaret Hamilton具有第一位 SRE 的所有重要特征。<sup><a href="#idm46158850317960" id="idm46158850317960-marker">5</a></sup>用她自己的话说，"企业文化的一部分就是从每个人和每件事中学习，包括从人们最意想不到的事情中学习"。

<a id="idm46158850241464"></a>有一天，她的小女儿劳伦和她一起上班，当时团队中的一些人正在混合模拟计算机上运行任务场景，这就是一个很好的例子。就像小孩子一样，劳伦开始探索，她以一种意想不到的方式选择了 DSKY 键，导致了一次 "任务 "的崩溃，这让团队意识到，如果真正的宇航员在真正的任务中途无意中选择了发射前程序 P01，将会发生什么。(在实际飞行任务中不慎启动 P01 将是一个大问题，因为它会清除导航数据，而计算机不具备在没有导航数据的情况下驾驶飞船的能力）。

凭着 SRE 的直觉，Margaret 提交了一份程序修改申请，要求在机载飞行软件中添加特殊的错误检查代码，以防宇航员在飞行过程中不小心选择了 P01。但美国国家航空航天局的 "高层 "认为此举没有必要：当然，这种情况不可能发生！因此，玛格丽特并没有添加错误检查代码，而是更新了任务说明文档，写上了 "飞行期间请勿选择 P01 "的字样。(显然，这一更新让项目中的许多人感到好笑，他们曾多次被告知宇航员不会犯任何错误--毕竟，他们被训练得完美无缺）。

玛格丽特建议的保障措施被认为是不必要的，直到阿波罗8号的下一次任务，也就是规格更新后的几天。  在宇航员Jim Lovell、William Anders和Frank Borman执行飞行任务的第四天，在飞行途中，Jim Lovell 错误地选择了P01--碰巧那天是圣诞节--给所有相关人员带来了巨大的灾难。这是一个关键问题，因为在没有变通办法的情况下，没有导航数据就意味着宇航员们永远回不了家。幸运的是，文件更新明确指出了这种可能性，这对我们在时间紧迫的情况下找出上传可用数据和恢复任务的方法非常重要。

正如玛格丽特所说，"对系统操作方法的透彻了解不足以防止人为错误"，在发射前程序 P01 中添加错误检测和恢复软件的变更请求很快就获得了批准。

虽然 "阿波罗 8 号 "事件发生在几十年前，但以上段落中的许多内容都与工程师今天的生活直接相关，而且在未来也将继续直接相关。因此，对于您所关注的系统、您所工作的团队或您正在建设的组织，请牢记 SRE 之道：彻底和专注、相信准备和文档的价值、意识到可能出错的情况，以及防止出错的强烈愿望。欢迎加入我们这个新兴行业！

<a id="idm46158850235352"></a>

##### 如何阅读本书 {#section-1}

<a id="idm46158850214072"></a>本书是由谷歌网站可靠性工程组织的成员和校友撰写的系列文章。它更像是会议论文集，而不是由一位或几位作者撰写的标准书籍。每一章都是作为一个连贯整体的一部分来阅读的，但无论你对哪个主题特别感兴趣，都可以通过阅读获得很多收获。(如果有其他文章为正文提供了支持或信息，我们会将其作为参考，以便您进行相应的跟进）。

您不必按照特定顺序阅读，不过我们建议您至少从<a href="../production-environment/#chapter_production-environment">第 2</a>章和<a href="../embracing-risk/#chapter_risk-management">第 3</a> 章开始阅读，这两章分别描述了 Google 的生产环境，并概述了 SRE 如何应对风险。(风险在很多方面都是我们专业的关键品质。）当然，从头到尾阅读也是有用的，也是可能的；我们的章节按主题分组，分为原则（<a href="../part-ii-principles/#part_sre-principles">第二部分</a>）、实践<a href="../part-iii-practices/#part_sre-practices">（第三部分</a>）和管理<a href="../part-iv-management/#part_sre-management">（第四部分</a>）。  每章都有一个小导言，重点介绍各个部分的内容，并引用 Google SRE 发表的其他文章，更详细地介绍特定主题。此外，本书的配套网站<a href="https://g.co/SREBook"><em>https://g.co/SREBook</em></a> 上还有许多有用的资源。

我们希望这本书对您至少会像我们编写这本书一样有用和有趣。

- 编辑

<a id="idm46158850203656"></a>

## 本书使用的约定 {#section-2}

<a id="idm46158850202504"></a>本书使用以下排版规则：

<dl>
<dt><em>斜体</em></dt>
<dd>
<p>表示新术语、URL、电子邮件地址、文件名和文件扩展名。</p>
</dd>
<dt><code>Constant width</code></dt>
<dd>
<p>用于程序列表以及段落中的程序元素，如变量或函数名、数据库、数据类型、环境变量、语句和关键字。</p>
</dd>
<dt><strong><code>Constant width bold</code></strong></dt>
<dd>
<p>显示应由用户按字面意思键入的命令或其他文本。</p>
</dd>
<dt><em><code>Constant width italic</code></em></dt>
<dd>
<p>显示应替换为用户提供的值或根据上下文确定的值的文本。</p>
</dd>
</dl>

> ##### 提示 {#section-3}
>
> 该元素表示提示或建议。

> ##### 备注 {#section-4}
>
> 该元素表示一般性说明。

> ##### 警告 {#section-5}
>
> 该要素表示警告或注意事项。

<a id="idm46158850408664"></a>

## 使用代码示例 {#section-6}

PROD: Please reach out to author to find out if they will be uploading code examples to oreilly.com or their own site (e.g., GitHub). If there is no code download, delete this whole section. If there is, when you email digidist with the link, let them know what you filled in for title_title (should be as close to book title as possible, i.e., learning_python_2e). This info will determine where digidist loads the files.

<a id="idm46158843096312"></a>补充材料见<a href="https://g.co/SREBook"><em>https://g.co/SREBook。</em></a>

本书旨在帮助您完成工作。一般来说，如果本书提供了示例代码，您可以在您的程序和文档中使用。除非你要复制代码的重要部分，否则不需要联系我们获得许可。例如，编写一个使用了本书多段代码的程序并不需要获得许可。销售或分发 O'Reilly 书籍中示例的 CD-ROM 需要获得许可。通过引用本书和示例代码回答问题不需要许可。将本书中的大量示例代码纳入您的产品文档需要获得许可。

<a id="idm46158843092984"></a>我们感谢但不要求署名。署名通常包括标题、作者、出版商和 ISBN。例如<em>"网站可靠性工程》</em>，由 Betsy Beyer、Chris Jones、Jennifer Petoff 和 Niall Richard Murphy 编辑（O'Reilly）。Copyright 2016 Google, Inc.，978-1-491-92912-4"。

如果您认为对代码示例的使用超出了合理使用或上述许可范围，请随时通过<a href="mailto:permissions@oreilly.com"><em>permissions@oreilly.com</em></a> 联系我们。

<a id="idm46158843089432"></a>

## Safari® Books Online {#section-7}

> ##### 备注 {#section-8}
>
> <a href="http://oreilly.com/safari"><em>Safari</em></a>（原 Safari Books Online）是一个会员制培训和参考平台，面向企业、政府、教育工作者和个人。

Members have access to thousands of books, training videos, Learning Paths, interactive tutorials, and curated playlists from over 250 publishers, including O’Reilly Media, Harvard Business Review, Prentice Hall Professional, Addison-Wesley Professional, Microsoft Press, Sams, Que, Peachpit Press, Adobe, Focal Press, Cisco Press, John Wiley &amp;Sons、Syngress、Morgan Kaufmann、IBM Redbooks、Packt、Adobe Press、FT Press、Apress、Manning、New Riders、McGraw-Hill、Jones &amp; Bartlett 和 Course Technology 等。

如需了解更多信息，请访问<a href="http://oreilly.com/safari"><em>http://oreilly.com/safari。</em></a>

<a id="idm46158850256552"></a>

## 如何联系我们 {#section-9}

有关本书的意见和问题，请向出版商提出：

<ul>
<li>O'Reilly Media, Inc.</li>
<li>1005 Gravenstein Highway North</li>
<li>加利福尼亚州塞巴斯托波尔 95472</li>
<li>800-998-9938（美国或加拿大）</li>
<li>707-829-0515（国际或本地）</li>
<li>707-829-0104（传真）</li>
</ul>

我们为本书开设了一个网页，列出了勘误、示例和其他信息。您可以访问该网页<a href="http://bit.ly/site-reliability-engineering"><em>：http://bit.ly/site-reliability-engineering。</em></a>

如需对本书发表评论或提出技术问题，请发送电子邮件至<a href="mailto:bookquestions@oreilly.com"><em>bookquestions@oreilly.com。</em></a>

有关我们的书籍、课程、会议和新闻的更多信息，请访问我们的网站<a href="http://www.oreilly.com"><em>http://www.oreilly.com。</em></a>

在 Facebook 上找到我们<a href="http://facebook.com/oreilly"><em>： http://facebook.com/oreilly</em></a>

在 Twitter 上关注我们<a href="http://twitter.com/oreillymedia"><em>： http://twitter.com/oreillymedia</em></a>

在 YouTube 上观看我们的节目<a href="http://www.youtube.com/oreillymedia"><em>： http://www.youtube.com/oreillymedia</em></a>

<a id="idm46158850301512"></a>

## 致谢 {#section-10}

<a id="ack0"></a>如果没有我们的作者和技术撰稿人的不懈努力，本书是不可能完成的。我们还要感谢以下内部审稿人提供了特别宝贵的反馈意见：Alex Matey、Dermot Duffy、JC van Winkel、John T. Reese、Michael O'Reilly、Steve Carstensen 和 Todd Underwood。  Ben Lutch和Ben Treynor Sloss是本书在Google内部的赞助人；他们对这个项目的信任以及分享我们在运行大型服务方面所学到的知识对本书的出版至关重要。

我们要特别感谢《<em>;login:</em>》的编辑 Rik Farrow，感谢他与我们合作，通过 USENIX 预出版了一些稿件。

<a id="cont0"></a>虽然每一章都特别注明了作者，但我们还是想花点时间表彰那些为每一章提供了深思熟虑的意见、讨论和评论的人。

<a href="../embracing-risk/#chapter_risk-management">第 3 章</a>：Abe Rahey、Ben Treynor Sloss、Brian Stoler、Dave O’Connor、David Besbris、Jill Alvidrez、Mike Curtis、Nancy Chang、Tammy Capistrant、Tom Limoncelli

<a href="../eliminating-toil/#chapter_what-is-toil">第 5 章</a>：Cody Smith、George Sadlier、Laurence Berland、Marc Alvidrez、Patrick Stahlberg、Peter Duff、Pim van Pelt、Ryan Anderson、Sabrina Farmer、Seth Hettich

<a href="../monitoring-distributed-systems/#chapter_monitoring">第 6 章</a>：Mike Curtis、Jamie Wilkinson、Seth Hettich

<a href="../release-engineering/#chapter_release-engineering">第 8 章</a>：David Schnur、JT Goldstone、Marc Alvidrez、Marcus Lara-Reinhold、Noah Maxwell、Peter Dinges、Sumitran Raghunathan、Yutong Cho

<a href="../simplicity/#chapter_simplicity">第 9 章</a>：Ryan Anderson

<a href="../practical-alerting/#chapter_borgmon">第 10 章</a>：Jules Anderson、Max Luebbe、Mikel Mcdaniel、Raul Vera、Seth Hettich

<a href="../being-on-call/#chapter_oncall-engineer">第 11 章</a>：Andrew Stribblehill、Richard Woodbury

<a href="../effective-troubleshooting/#chapter_troubleshooting">第 12 章</a>：Charles Stephen Gunn、John Hedditch、Peter Nuttall、Rob Ewaschuk、Sam Greenfield

<a href="../emergency-response/#chapter_emergency-response">第 13 章</a>：Jelena Oertel、Kripa Krishnan、Sergio Salvi、Tim Craig

<a href="../managing-incidents/#chapter_managing-incidents">第 14 章</a>：Amy Zhou、Carla Geisser、Grainne Sheerin、Hildo Biersma、Jelena Oertel、Perry Lorier、Rune Kristian Viken

<a href="../postmortem-culture/#chapter_postmortem-culture">第 15 章</a>：Dan Wu、Heather Sherman、Jared Brick、Mike Louer、Štěpán Davidovič、Tim Craig

<a href="../tracking-outages/#chapter_outalator">第 16 章</a>：Andrew Stribblehill、Richard Woodbury

<a href="../testing-reliability/#chapter_testing">第 17 章</a>：Isaac Clerencia、Marc Alvidrez

<a href="../software-engineering-in-sre/#chapter_auxon">第 18 章</a>：Ulric Longyear

<a href="../load-balancing-frontend/#chapter_load-balance-frontend">第 19 章</a>：Debashish Chatterjee、Perry Lorier

第<a href="../load-balancing-datacenter/#chapter_load-balance-datacenter">20</a>章和<a href="../handling-overload/#chapter_load-balance-overload">第 21</a> 章：Adam Fletcher、Christoph Pfisterer、Lukáš Ježek、Manjot Pahwa、Micha Riser、Noah Fiedel、Pavel Herrmann、Paweł Zuzelski、Perry Lorier、Ralf Wildenhues、Tudor-Ioan Salomie、Witold Baryluk

<a href="../addressing-cascading-failures/#chapter_cascading-failure">第 22 章</a>：Mike Curtis、Ryan Anderson

<a href="../managing-critical-state/#chapter_distributed-consensus">第23章</a>Ananth Shrinivas、Mike Burrows

<a href="../distributed-periodic-scheduling/#chapter_reliable-cron">第 24 章</a>：Ben Fried、Derek Jackson、Gabe Krabbe、Laura Nolan、Seth Hettich

<a href="../data-processing-pipelines/#chapter_continuous-pipelines">第 25 章</a>Abdulrahman Salem、Alex Perry、Arnar Mar Hrafnkelsson、Dieter Pearcey、Dylan Curley、Eivind Eklund、Eric Veach、Graham Poulter、Ingvar Mattsson、John Looney、Ken Grant、Michelle Duffy、Mike Hochberg、Will Robinson

<a href="../data-integrity/#chapter_data-integrity">第26章</a>Corey Vickrey、Dan Ardelean、Disney Luangsisongkham、Gordon Prioreschi、Kristina Bennett、Liang Lin、Michael Kelly、Sergey Ivanyuk

<a href="../reliable-product-launches/#chapter_launches">第27章</a>Vivek Rau

<a href="../accelerating-sre-on-call/#chapter_training">第28章</a>Melissa Binde、Perry Lorier、Preston Yoshioka

<a href="../dealing-with-interrupts/#chapter_interrupt-handling">第 29 章</a>：Ben Lutch、Carla Geisser、Dzevad Trumic、John Turek、Matt Brown

<a href="../operational-overload/#chapter_recovering-from-ops-overload">第 30 章</a>Charles Stephen Gunn、Chris Heiser、Max Luebbe、Sam Greenfield

<a href="../communication-and-collaboration/#chapter_comms-collab">第31章</a>Alex Kehlenbeck、Jeromy Carriere、Joel Becker、Sowmya Vijayaraghavan、Trevor Mattson-Hamilton

<a href="../evolving-sre-engagement-model/#chapter_engagement">第32章</a>Seth Hettich

<a href="../lessons-learned/#chapter_other-reliability-efforts">第 33 章</a>：Adrian Hilton、Brad Kratochvil、Charles Ballowe、Dan Sheridan、Eddie Kennedy、Erik Gross、Gus Hartmann、Jackson Stone、Jeff Stevenson、John Li、Kevin Greer、Matt Toia、Michael Haynie、Mike Doherty、Peter Dahl、Ron Heiby

我们还要感谢以下贡献者，他们或提供了重要材料，或出色地完成了审查工作，或同意接受采访，或提供了重要的专业知识或资源，或在其他方面对这项工作产生了卓越的影响：

Abe Hassan, Adam Rogoyski, Alex Hidalgo, Amaya Booker, Andrew Fikes, Andrew Hurst, Ariel Goh, Ashleigh Rentz, Ayman Hourieh, Barclay Osborn, Ben Appleton, Ben Love, Ben Winslow, Bernhard Beck, Bill Duane, Bill Patry, Blair Zajac, Bob Gruber, Brian Gustafson, Bruce Murphy, Buck Clay, Cedric Cellier, Chiho Saito, Chris Carlon, Christopher Hahn, Chris Kennelly, Chris Taylor, Ciara Kamahele-Sanfratello, Colin Phipps, Colm Buckley, Craig Paterson, Daniel Eisenbud, Daniel V. Klein, Daniel Spoonhower, Dan Watson, Dave Phillips, David Hixson, Dina Betser, Doron Meyer, Dmitry Fedoruk, Eric Grosse, Eric Schrock, Filip Zyzniewski, Francis Tang, Gary Arneson, Georgina Wilcox, Gretta Bartels, Gustavo Franco, Harald Wagener, Healfdene Goguen, Hugo Santos, Hyrum Wright, Ian Gulliver, Jakub Turski, James Chivers, James O’Kane, James Youngman, Jan Monsch, Jason Parker-Burlingham, Jason Petsod, Jeffry McNeil, Jeff Dean, Jeff Peck, Jennifer Mace, Jerry Cen, Jess Frame, John Brady, John Gunderman, John Kochmar, John Tobin, Jordyn Buchanan, Joseph Bironas, Julio Merino, Julius Plenz, Kate Ward, Kathy Polizzi, Katrina Sostek, Kenn Hamm, Kirk Russell, Kripa Krishnan, Larry Greenfield, Lea Oliveira, Luca Cittadini, Lucas Pereira, Magnus Ringman, Mahesh Palekar, Marco Paganini, Mario Bonilla, Mathew Mills, Mathew Monroe, Matt D. Brown, Matt Proud, Max Saltonstall, Michal Jaszczyk, Mihai Bivol, Misha Brukman, Olivier Oansaldi, Patrick Bernier, Pierre Palatin, Rob Shanley, Robert van Gent, Rory Ward, Rui Zhang-Shen, Salim Virji, Sanjay Ghemawat, Sarah Coty, Sean Dorward, Sean Quinlan, Sean Sechrist, Shari Trumbo-McHenry, Shawn Morrissey, Shun-Tak Leung, Stan Jedrus, Stefano Lattarini, Steven Schirripa, Tanya Reilly, Terry Bolt, Tim Chaplin, Toby Weingartner, Tom Black, Udi Meiri, Victor Terron, Vlad Grama, Wes Hertlein, and Zoltan Egyed.

我们非常感谢外部审稿人为我们提供的周到而深入的反馈意见：Andrew Fong、Björn Rabenstein、Charles Border、David Blank-Edelman、Frossie Economou、James Meickle、Josh Ryder、Mark Burgess 和 Russ Allbery。

我们要特别感谢本书团队的最初成员和合作者 Cian Synnott，他在本项目完成之前就离开了谷歌，但对本项目影响深远；还要特别感谢 Margaret Hamilton，她非常慷慨地允许我们在序言中引用她的故事。此外，我们还要特别感谢 Shylaja Nukala，她慷慨地为她的技术撰稿人提供了时间，并全心全意地支持他们必要而有价值的工作。

编者本人还要向以下人员表示感谢：

Betsy Beyer：感谢祖母（我的个人英雄），她为我提供了无穷无尽的电话鼓励和爆米花；感谢 Riba，她为我提供了运动裤，让我能够熬过几个深夜。当然，除了这些，还有 SRE 的全明星阵容，他们的确是令人愉快的合作者。

Chris Jones 致 Michelle，感谢她将我从公海的犯罪生活中拯救出来，感谢她能在意想不到的地方找到曼萨纳，还要感谢多年来教我工程学的人。

Jennifer Petoff 致我的丈夫 Scott，感谢他在两年的写作过程中给予我极大的支持，并在我们的 "甜点岛 "上为编辑们提供了充足的糖分。

Niall Murphy：致 Léan、Oisín 和 Fiachra，多年来，他们对我这个比平常更暴躁的父亲和丈夫的耐心远远超出了我的预期。献给 Dermot，感谢他的调职提议。<a id="idm46158850352264"></a><a id="idm46158850351592"></a>

## 脚注 {#footnotes}

<a id="idm46158850232088"></a>

<sup><a href="#idm46158850232088-marker">1</a></sup>这些估计值存在如此大的差异这一事实本身就说明了软件工程这门学科的一些问题，更多详情请参见<a href="../bibliography/#Gla02">[Gla02]</a>。

<a id="idm46158850219416"></a>

<sup><a href="#idm46158850219416-marker">2</a></sup>就我们的目的而言，可靠性是"<a href="../bibliography/#Oco12">[</a>一个系统]在规定的条件下，在规定的时间内无故障地执行规定功能的概率"，它沿用了<a href="../bibliography/#Oco12">[Oco12]</a>中的定义。

<a id="idm46158850217352"></a>

<sup><a href="#idm46158850217352-marker">3</a></sup>我们关注的软件系统主要是网站和类似服务；我们不讨论核电站、飞机、医疗设备或其他安全关键型系统软件所面临的可靠性问题。  不过，我们会在<a href="../lessons-learned/#chapter_other-reliability-efforts">第 33 章</a>将我们的方法与其他行业使用的方法进行比较。

<a id="idm46158850270184"></a>

<sup><a href="#idm46158850270184-marker">4</a></sup>在这一点上，我们有别于行业术语 DevOps，因为尽管我们肯定会将基础设施视为代码，但我们将<em>可靠性</em>作为我们的主要关注点。此外，我们还致力于消除操作的必要性--详见<a href="../automation-at-google/#chapter_automation">第 7 章</a>。

<a id="idm46158850317960"></a>

<sup><a href="#idm46158850317960-marker">5</a></sup>除了这个伟大的故事，她还在很大程度上推广了 "软件工程 "一词。
