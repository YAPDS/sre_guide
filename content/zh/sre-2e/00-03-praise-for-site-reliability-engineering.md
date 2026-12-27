{
  "title": "各界对《站点可靠性工程》第二版的评价",
  "heading": "各界对《站点可靠性工程》第二版的评价",
  "weight": 2,
  "translationKey": "sre-2e/00-03-praise-for-site-reliability-engineering",
  "original": false,
  "math": false,
  "previous": "00-02-cover",
  "following": "00-04-title-page"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/2)

<!-- English original
# Praise for *Site Reliability Engineering*, 2nd ed.
-->

<!-- English original

> How do you edit a timeless classic in the field of SRE, or maybe more importantly, why? And how do you do it during a moment of profound change in our world where it feels like anything we write might as well be written using disappearing ink? The short answer is Google, along with the rest of the SRE world, continued to learn after the first edition was published. The SRE Book, 2nd ed., brings us those lessons, including where it works to focus for success with SRE, what we got wrong, and how the past can inform us as we navigate the unevenly distributed future we find ourselves in.
>
> David N. Blank-Edelman, author of *Becoming SRE*; editor/curator of *Seeking SRE*; and cofounder of SREcon

> It’s been ten years since the first edition of the SRE Book and I have to admit that my copy has drifted to the bookshelf on the far side of my office: useful, certainly, but not one I need to reach from my desk every day. So when I got this new edition, I expected to skim past familiar topics to find some new techniques (presumably about AI). Instead, I found myself reading for hours: there are smart ideas about AI reliability for sure, but new ideas everywhere else as well. The state of the art has come a long way in ten years and it’s all in here.
>
> This is a deep, thorough, practical guide from authors who have spent their careers getting really good at building and running reliable systems. One for the bookshelf right beside the desk.
>
> Tanya Reilly, principal engineer; author of *The Staff Engineer’s Path*

> I’m particularly excited by the way this updated text addresses AI in SRE. This topic usually brings so much hype and exaggeration on one hand and negativity and denial on the other. This book walks through detailed examples of the use of AI in incident management, observability, capacity planning, and obviously software engineering. But most importantly, it directly tackles the twin questions of what SRE needs to do to manage AI systems and what AI can do to transform our work in SRE. This is a must-get second edition of a must-have work.
>
> Todd Underwood, founder of AI/ML SRE at Google; former head of reliability at Anthropic; author of *Reliable Machine Learning*

> In the era of agentic coding, the hard question is no longer “Can we build it?” but “Does it work?”—and there is no better guide to answering that at scale. Worth its weight in gold for any team putting AI-generated systems into production.
>
> Noah Gift, founder of Pragmatic AI Labs

> An exceptionally comprehensive and forward-looking guide to SRE, this book combines foundational principles with practical, technically rigorous guidance for modern production environments. The authors do an outstanding job of connecting reliability engineering with organizational culture, resilience, automation, and the rapidly evolving role of AI, making this a valuable resource for both practitioners and leaders.
>
> Lipi Deepaakshi Patnaik, software development engineer at Uber

> *Site Reliability Engineering*, 2nd ed., is the definitive book in the SRE industry, building on Google’s original work that helped establish SRE as a discipline. The authors—Betsy Beyer, Chris Jones, Christof Leng, David Huska, Jennifer Petoff, and Niall Richard Murphy—bring exceptional real-world Google SRE experience, making this particularly valuable for anyone working at a senior or leadership level in reliability engineering.
>
> John O’Connor, senior SRE, Observability, at Citi Bank

> A comprehensive and essential guide to modern Site Reliability Engineering in an era of rapid changes to how engineering teams work and manage systems in production.
>
> Liz Fong-Jones, technical fellow at Honeycomb; coauthor of *Observability Engineering*

> *Site Reliability Engineering*, 2nd ed., is an indispensable guide to building resilient systems in an era of accelerating complexity and AI. Its authors unite hard-won operational wisdom with a deeply human understanding of culture, risk, and learning—essential reading for anyone entrusted with systems that must earn and retain users’ trust.
>
> AI engineer working in automotive industry

> A must read for anyone running large scale services … or any scale, really. The new AI material provides a great introduction on how your SRE team can use it to support your organization.
>
> Jesus Climent, SRE at Mercadona Tech

> Software is transitioning from deterministic to AI-driven systems where traditional reliability playbooks no longer apply. This book provides the actionable framework engineering leaders need to build and maintain reliability in the AI era.
>
> Sylvain Kalache, head of AI Labs, Rootly

> A decade ago, *Site Reliability Engineering* quickly became the definitive guide for teams tasked with building and maintaining reliable services at global scale. This edition updates that guidance for the AI era, where some aspects of the work are easier, and some are much more challenging. I expect it to be just as essential to practitioners in the years ahead.
>
> Chris Devers, software toolsmith

> Having contributed to the original *Site Reliability Engineering* book and spent the years since applying these ideas in industry, I’m delighted to see a second edition that engages seriously with how SRE has evolved in practice. It tackles challenges that matter enormously outside Google—from different models of SRE engagement to the cultural and organizational foundations needed to make reliability engineering work. I’m particularly excited to see Google spearheading the application of STPA to software and operational reliability, bringing systems-safety thinking to a much wider engineering audience. This is not simply an update to a foundational text; it reflects a field that has matured, diversified, and learned from a decade of real-world experience.
>
> Laura Nolan, senior staff software engineer

> This is the clearest and most complete account of how the SRE discipline is evolving in response to the many changes of the past decade, from infrastructure trends to how AI shapes and is shaped by all factors that influence reliability. I recommend it to engineers who build and operate reliable systems, and to the leaders who need to understand what that work actually involves.
>
> Andrea Spadaccini, principal software engineer, SRE at Microsoft
-->


> 如何修订一本 SRE 领域的经典著作？或许更重要的是，为什么要修订？当世界发生深刻变化，仿佛我们写下的任何文字都会像隐形墨水一样转眼消失时，又该怎么做？答案很简单。第一版出版后，Google 和整个 SRE 界都在继续学习。第二版把这些经验带给了我们，包括要想做好 SRE，应该把精力放在哪里，我们过去做错了什么，以及当未来以不同的速度在各处展开时，过去的经验能给我们什么启发。
>
> David N. Blank-Edelman，*《成为 SRE》* 作者、*《探寻 SRE》* 主编及策划人、SREcon 联合创始人

> 距离 SRE 一书第一版问世已有十年。不得不承认，我的那本书已经移到了办公室另一头的书架上。它当然有用，只是我不再需要每天坐在桌前就能伸手取到它。拿到新版时，我原以为自己会快速翻过熟悉的主题，找几项新技术看看（大概与 AI 有关）。结果我一读就是几个小时。书中确实有关于 AI 可靠性的真知灼见，其他部分也处处都有新意。十年来，前沿实践已经取得长足进展，而这些进展都在这本书里。
>
> 这是一本深入、全面而实用的指南。作者们在整个职业生涯中潜心磨炼构建和运行可靠系统的本领。这本书值得放在办公桌旁的书架上。
>
> Tanya Reilly，首席工程师、*《资深工程师之路》* 作者

> 我尤其喜欢新版讨论 AI 在 SRE 中的作用的方式。谈起这个话题，人们往往要么大肆炒作、夸大其词，要么消极对待、全盘否定。本书用详尽的实例展示了如何在事件管理、可观测性、容量规划，当然还有软件工程中应用 AI。更重要的是，它直面两个相互关联的问题：SRE 需要做什么才能管理好 AI 系统？AI 又如何改变我们的 SRE 工作？这是一本必备之作，第二版同样不容错过。
>
> Todd Underwood，Google AI/ML SRE 创始人、Anthropic 前可靠性负责人、*《可靠的机器学习》* 作者

> 在智能体编程时代，难题已经从“我们能把它做出来吗？”变成了“它能正常工作吗？”要在大规模环境下回答这个问题，没有比这本书更好的指南了。对任何将 AI 生成的系统投入生产的团队而言，这本书都弥足珍贵。
>
> Noah Gift，Pragmatic AI Labs 创始人

> 这是一本非常全面、富有前瞻性的 SRE 指南。它把基本原理与面向现代生产环境、实用且技术严谨的指导结合起来。作者出色地阐明了可靠性工程与组织文化、韧性、自动化以及 AI 快速演变的角色之间的联系。无论是一线实践者还是管理者，都能从中获益。
>
> Lipi Deepaakshi Patnaik，Uber 软件开发工程师

> Google 的开创性工作帮助 SRE 成为一门独立学科。*《站点可靠性工程》* 第二版在此基础上，成为 SRE 行业的权威著作。Betsy Beyer、Chris Jones、Christof Leng、David Huska、Jennifer Petoff 和 Niall Richard Murphy 带来了在 Google 从事 SRE 积累的出色实战经验。这本书尤其适合可靠性工程领域的资深从业者和管理者。
>
> John O’Connor，花旗银行可观测性团队高级 SRE

> 工程团队的工作方式和管理生产系统的方法都在迅速变化。在这个时代，这是一本全面且不可或缺的现代站点可靠性工程指南。
>
> Liz Fong-Jones，Honeycomb 技术院士、*《可观测性工程》* 合著者

> 面对日益复杂的系统和快速发展的 AI，*《站点可靠性工程》* 第二版是构建韧性系统不可或缺的指南。作者把来之不易的运维经验与对文化、风险和学习中人的因素的深刻理解结合起来。凡是肩负系统重任、需要赢得并维持用户信任的人，都值得一读。
>
> 一位汽车行业的 AI 工程师

> 运行大规模服务的人必读……其实，运行任何规模服务的人都该读。新增的 AI 内容很好地介绍了 SRE 团队如何利用 AI 为组织提供支持。
>
> Jesus Climent，Mercadona Tech 的 SRE

> 软件正在从确定性系统转向 AI 驱动的系统，传统的可靠性操作手册已不再适用。这本书为工程管理者提供了切实可行的框架，帮助他们在 AI 时代构建并保持系统的可靠性。
>
> Sylvain Kalache，Rootly AI 实验室负责人

> 十年前，对于负责在全球范围内构建和维护可靠服务的团队，*《站点可靠性工程》* 很快就成为权威指南。在 AI 时代，有些工作变得更容易了，另一些则更具挑战性。新版针对这些变化更新了指导内容。我相信，在未来几年里，它对实践者依然不可或缺。
>
> Chris Devers，软件工具开发者

> 我参与了*《站点可靠性工程》* 第一版的写作，此后多年一直在业界实践这些理念。看到第二版认真探讨 SRE 在实践中的演变，我深感欣喜。它讨论了 Google 以外的组织极为关心的挑战，从不同的 SRE 协作模式，到让可靠性工程取得成效所需的文化与组织基础。我尤其高兴看到 Google 率先将 STPA 应用于软件和运维可靠性，让更多工程师接触到系统安全思维。在更新奠基之作的同时，这本书也展现了一个领域如何从十年实践中汲取经验，逐渐走向成熟与多元。
>
> Laura Nolan，高级资深软件工程师

> 从基础设施的发展趋势，到 AI 如何影响可靠性的各种决定因素并反过来受它们影响，过去十年发生了许多变化。关于 SRE 如何应对这些变化并不断演进，这是我读过最清晰、最完整的论述。我向构建和运行可靠系统的工程师推荐这本书，也向需要了解这项工作究竟涉及什么的管理者推荐它。
>
> Andrea Spadaccini，微软 SRE 首席软件工程师

<!-- English original
---

[← Previous](00-02-Cover.md) · [Contents](00-00-Contents.md) · [Next →](00-04-Title-Page.md)
-->
