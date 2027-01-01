{
  "title": "导论",
  "heading": "导论",
  "weight": 5,
  "translationKey": "seeking-sre/00-06-introduction",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/preface01.html",
  "previous": "00-05-copyright",
  "following": "01-00-part-i-sre-implementation"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Introduction
-->

<!-- English original
<a id="ref-introduction"></a>
-->

<a id="ref-introduction"></a>

<!-- English original
<em>David N. Blank-Edelman, curator/editor</em>
-->

<em>选编及编辑：David N. Blank-Edelman</em>

<!-- English original
<a id="ref-and_so_it_beginshellip"></a>
-->

<a id="ref-and_so_it_beginshellip"></a>

<!-- English original
## And So It Begins...
-->

## 故事由此开始……

<!-- English original
Conversations. That’s the most important word in the title of this book, so pardon the lack of subtlety I’m demonstrating by making it the first and last word of this book.
-->

对话。它是本书标题里最重要的一个词。请原谅我这么直白，用它来开篇，也用它来收尾。

<!-- English original
Why is it so important? That’s where the “Seeking” part of <em>Seeking SRE</em> comes in. The people I respect in the Site Reliability Engineering (SRE) field all believe that the field itself is still evolving, expanding, changing, and being discovered. We are all in some sense still seeking SRE.
-->

为什么对话这么重要？这就说到了<em>《探寻 SRE》</em>中的“探寻”。在 SRE 领域，我敬重的同行都认为，这门学科还在演进、拓展和变化，仍有不少值得发现的地方。某种意义上，我们都还在探寻 SRE。

<!-- English original
In my experience, fields like ours grow best when the people in that field—the actual practitioners—talk to one another. Bring people together, let them talk, argue, laugh, share their experiences (success and failures) and their unsolved problems. A smart, kind, diverse, inclusive, and respectful community in conversation can catalyze a field like nothing else.
-->

根据我的经验，当那个领域的人——真正的从业者——互相交谈时，像我们这样的领域会成长得最好。将人们聚集在一起，让他们交谈、争论、欢笑、分享他们的经历（成功和失败）和他们未解决的问题。一个聪明、善良、多样化、包容和尊重的对话社区可以像其他任何事情一样催化一个领域。

<!-- English original
<a id="ref-origin_story"></a>
-->

<a id="ref-origin_story"></a>

<!-- English original
## Origin Story
-->

## 本书的来由

<!-- English original
It was at SREcon16 Europe, one of the gatherings of the SRE community, that this book was born. (Full disclosure: I’m one of the cofounders of SREcon.) <a id="ref-idm45637755964984"></a>Brian Anderson, the original O’Reilly editor for this book, was on the hunt. The splendid book by Google called [<em>Site Reliability Engineering</em>](https://landing.google.com/sre/book.html) had recently met with much-deserved commercial success and the publisher was on the lookout for more SRE content to publish. He and I were talking about the possibilities during a break when I realized what didn’t exist for SRE. There was no volume I knew of that could bring people into some of the more interesting conversations that were happening in the field (like those that were happening at SREcon). I was seeing people discuss subjects like these:
-->

这本书是在 SRE 社区的聚会之一的 Srecon16 欧洲诞生的。（全面披露：我是 Srecon 的联合创始人之一。） <a id="ref-idm45637755964984"></a>这本书的 O'Reilly 的原始编辑Brian Anderson 正在寻找。Google 的这本名为 [<em>SRE</em>](https://landing.google.com/sre/book.html) 的出色书籍最近取得了当之无愧的商业成功，出版商正在寻找更多的 SRE 内容可以发布。当我意识到 SRE 不存在的东西时，他和我正在谈论休息期间的可能性。我所知道的任何一卷都无法将人们带入该领域发生的一些更有趣的对话（例如在 SRECON 上发生的那些）。我看到人们讨论这样的话题：

<!-- English original
- New implementations of SRE that didn’t have a book yet. SRE has blossomed in new and exciting ways as it has taken root in different (sometimes brownfield) contexts.
- Innovative ways to learn how to practice SRE.
- What gets in the way of adopting SRE.
- The best practices people had discovered as they adopted, adapted, and lived it.
- Where the field was going next, including the subjects that are new now in the field but will be commonplace in short order.
- Finally—and maybe most important—what about the humans in the picture? What is SRE doing for them? What is SRE doing to them? Are humans really the problem in operations (that need to be automated away) or is that short sighted? Can SRE improve more than just operations?
-->

- SRE 的新实现还没有一本书。SRE 以新的和令人兴奋的方式开花，因为它已经在不同的（有时是棕地）的环境中扎根。
- 学习如何练习 SRE 的创新方法。
- 是什么阻碍了采用 SRE。
- 人们在采用、调整和生活时发现了最佳实践。
- 该领域的下一步将走向，包括那些现在在该领域是新的但很快就会司空见惯的主题。
- 最后，也可能是最重要的一点，这些实践中的人呢？SRE 为他们做了什么，又带来了什么影响？运维中的问题真的需要靠自动化把人排除出去吗？这样的想法会不会过于短视？除了改进运维，SRE 还能改善什么？

<!-- English original
And, so, the idea for <em>Seeking SRE</em> was born. Much to my surprise and delight, close to 40 authors from all over the field and all over the world liked the idea and decided to join me on this little project. I can’t thank them enough.
-->

就这样，<em>《探寻 SRE》</em>的构想诞生了。令我又惊又喜的是，来自世界各地、从事不同方向的近 40 位作者喜欢这个点子，愿意加入这个小项目。我的感激之情难以言表。

<!-- English original
<a id="ref-voices"></a>
-->

<a id="ref-voices"></a>

<!-- English original
## Voices
-->

## 不同的声音

<!-- English original
Besides a wee bit of meta matter like what you are reading now, I’ve tried to keep my voice soft in the book so that we could stand together and hear what its amazing contributors have to say. You’ll likely notice that this book doesn’t have a single consistent textual voice (mine or any other editor’s). There’s no attempt made to put the material into a blender and homogenize the chapters into a beige “technical book register.” I intentionally wanted you to hear the different voices from the different contributors just the way they talk. The only instruction they were given on tone was this:
-->

除了一些像你现在正在阅读的内容这样的一些元问题之外，我还试图在书中保持我的声音，以便我们可以站在一起，听听它令人惊叹的贡献者所说的话。您可能会注意到这本书没有单一一致的文本声音（我的或任何其他编辑的）。没有尝试将材料放入搅拌机并将章节均匀化为米色“技术书籍登记册”。我故意希望你听到来自不同贡献者的不同声音，就像他们说话的方式一样。他们得到的唯一指示是这样的：

<!-- English original
> Pretend you are at lunch at a conference like SREcon. You are sitting with a bunch of smart SREs at lunch you don’t know, and one of them says to you, “So, what are you working on? What’s interesting to you these days?”
>
> You begin to answer the question…
>
> Now write that down.
-->

> 假装你在像 Srecon 这样的会议上吃午饭。你在午餐时和一群聪明的 SRE 坐在一起，其中一个对你说：“那么，你在做什么？这些天你有什么有趣的事情？”
>
> 你开始回答这个问题……
>
> 现在把它写下来。

<!-- English original
Even further in this direction is the crowdsourced chapter on the relationship between DevOps and SRE ([Chapter 12](12-devops-and-sre-voices-from-the-community.md#ref-devops_and_sre_voices_from_the_community)). When I realized that there are likely many answers to this question and that no one I knew had the only right answer, I put the question out to my social networks (and people were kind enough to broadcast it even further). I’m very grateful for everyone who answered the call. And just for fun, there are also little “You Know You’re an SRE” tidbits scattered throughout the book from anonymous contributors (I promised anonymity when I asked the internet for them, but thanks to everyone who provided one or several!)
-->

更进一步的是关于 DevOps 和 SRE 之间关系的众包章节（[第 12](12-devops-and-sre-voices-from-the-community.md#ref-devops_and_sre_voices_from_the_community) 章）。当我意识到这个问题可能有很多答案并且我认识的没有人有唯一正确的答案时，我将问题提出给我的社交网络（人们很友善地将其进一步广播）。我非常感谢所有接听电话的人。只是为了好玩，匿名贡献者散布在整本书中的“你知道你是一个 SRE”的花絮很少（当我向互联网索要他们时，我承诺匿名，但是感谢所有提供一或几种的人！）

<!-- English original
In addition to a variety of voices, there’s also a variety of opinions and viewpoints. Are you going to agree with everything you read in this volume? Gosh, I hope not. I don’t agree with everything, so I don’t see why you should. That would make for a really boring set of conversations, no? I strongly recommend that you remember that there are one or more humans behind every chapter who were brave enough to put their opinions out there, so we all could have a good confab. The SRE community’s capacity to engage with respect is something I’ve come to appreciate over the years, and I know you’ll follow in that tradition.
-->

除了各种各样的声音，还有各种各样的意见和观点。你会同意你在本卷中读到的所有内容吗？天哪，我希望不会。我不同意一切，所以我不明白你为什么要这样做。这将使一组非常无聊的对话，不是吗？我强烈建议您记住，每一章背后都有一个或多个人，他们勇敢地发表他们的意见，这样我们就可以有一个好的 Confab。SRE 社区与尊重互动的能力是我多年来欣赏的东西，我知道你会遵循这一传统。

<!-- English original
As the editor/curator of this book, which I’m very proud of, I do want to mention one regret up front. Our field has a real problem with diversity and inclusion of underrepresented minorities. We can’t have all of the important conversations if not everyone is in the room. Despite my attempts to address this lack of representation, this book doesn’t go far enough to work against this situation. I take full responsibility for that failure.
-->

作为这本书的编辑/策展人，我感到非常自豪，我确实想提前提到一个遗憾。我们的领域在多样性和包容性不足的少数群体方面存在真正的问题。如果不是每个人都在房间里，我们就无法进行所有重要的对话。尽管我试图解决这种缺乏代表性的问题，但这本书并没有足够远，无法应对这种情况。我对这次失败负全部责任。

<!-- English original
<a id="ref-forward_in_all_directionsexclamation_mark"></a>
-->

<a id="ref-forward_in_all_directionsexclamation_mark"></a>

<!-- English original
## Forward in All Directions!<sup><a id="ref-introfn1-marker"></a>[1](#ref-introfn1)</sup>
-->

## 沿不同方向继续探索！<sup><a id="ref-introfn1-marker"></a>[1](#ref-introfn1)</sup>

<!-- English original
Are these the only interesting conversations to be had in SRE? Not by a long shot. These are just the ones that could be assembled into a book in finite time. By the time you are done reading, I am sure you will have your own list of omissions (don’t hesitate to send them to me). There are definitely subjects that didn’t make it into the book for a whole host of reasons (time, author availability, no one thought of it in time, etc.). I’m keenly interested in hearing what you think should be in a book like this that isn’t already. If this book is a hit and there are future editions/volumes, your suggestions will be a great start for future conversations.
-->

这些是 SRE 中唯一有趣的对话吗？不是远射。这些只是可以在有限时间内组装成一本书的。当您完成阅读时，我相信您会有自己的遗漏清单（不要犹豫，将它们发送给我）。肯定有一些主题没有因为很多原因（时间、作者的可用性、没有人及时想到它等）而出现在书中。我非常想在这样的书中听到你认为应该的内容。如果这本书很受欢迎并且有未来的版本/卷，您的建议将是未来对话的良好开端。

<!-- English original
And finally, if this book is just a good passive read for you, dear reader, it is either a partial success or a partial failure depending on your disposition. At the very best, it hasn’t met its Service-Level Objective. If you take it as the invitation it is meant to be and join the conversation—and by doing so you help us push the field forward—it will have met its objective.
-->

最后，如果这本书对你来说只是一本很好的被动读物，亲爱的读者，它要么是部分成功，要么是部分失败，这取决于你的性情。在最好的情况下，它还没有达到其服务水平的目标。如果您将其视为邀请并加入对话——通过这样做，您可以帮助我们推动该领域向前发展——它将达到其目标。

<!-- English original
Welcome.
-->

欢迎。

<!-- English original
<a id="ref-acknowledgments"></a>
-->

<a id="ref-acknowledgments"></a>

<!-- English original
## Acknowledgments
-->

## 致谢

<!-- English original
Drop a stone into a pond and you get these lovely ripples undulating out and back into the center. Drop a book idea into the world and the same thing happens.
-->

把一块石头扔进池塘里，你会得到这些可爱的涟漪，起伏并回到中心。把书的想法放到世界上，同样的事情就会发生。

<!-- English original
This means there are these concentric circles of people I need to thank. In the middle are all of the contributors who were willing to bring their time, energy and brilliance to the project. Thank you authors, one and all.
-->

这意味着我需要感谢这些同心圆的人。中间是所有愿意为项目带来时间、精力和光彩的贡献者。感谢作者之一，所有。

<!-- English original
The authors created fabulous content, and then the tech reviewers told us all how to make it even better. Thank you to Patrick Cable, Susan J. Fowler, Thomas A. Limoncelli, James Meickle, Niall Richard Murphy, Amy Nguyen, Grace Petegorsky, and Yonatan Zunger.
-->

作者创造了精彩的内容，然后技术评论者告诉我们如何让它变得更好。感谢 Patrick Cable、Susan J. Fowler、Thomas A. Limoncelli、James Meickle、Niall Richard Murphy、Amy Nguyen、Grace Petegorsky 和 Yonatan Zunger。

<!-- English original
The next ring are the O’Reilly editors, past and present who were willing to take this book in, tolerate the chaotic deadline-defying maelstrom inherent in a contributed volume of brilliant people, and refine its contents into the splendid shape you see now. Thank you Brian Anderson, Virginia Wilson, Kristen Brown, Melanie Yarbrough, Nick Adams, and Nikki McDonald. Thanks to the proofreaders Bob Russell and Rachel Monaghan. Also, thank you to Karen Montgomery and the O’Reilly design department for providing the cuddly animal for the cover. Now the sea otter on my bookshelf has a friend.
-->

下一个环是 O'Reilly 的编辑，他们愿意接受这本书的过去和现在，容忍一大群杰出人物所固有的混乱的最后期限期限，并将其内容精炼成你现在看到的华丽形状。感谢 Brian Anderson、Virginia Wilson、Kristen Brown、Melanie Yarbrough、Nick Adams 和 Nikki McDonald。感谢校对员 Bob Russell 和 Rachel Monaghan。此外，感谢 Karen Montgomery 和 O'Reilly 设计部门为封面提供可爱的动物。现在我书架上的海獭有一个朋友。

<!-- English original
And finally, thank you to Cindy and Elijah, my family, and all my friends who were willing to tolerate yet another book project with good cheer. They are the people that provided the support I needed to drop the stone into the pond in the first place.
-->

最后，感谢 Cindy 和 Elijah，我的家人，以及我所有愿意容忍另一个书籍项目的朋友们，欢呼雀跃。他们是那些为我首先将石头放入池塘所需的支持的人。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-introfn1"></a><sup>[1](#ref-introfn1-marker)</sup> Apologies to 3 Mustaphas 3.
-->

<a id="ref-introfn1"></a><sup>[1](#ref-introfn1-marker)</sup> 向 3 个 Mustaphas 道歉。
