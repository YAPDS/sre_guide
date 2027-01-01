{
  "title": "第 14 章　最初，一切皆混沌",
  "heading": "第 14 章　最初，一切皆混沌",
  "weight": 21,
  "translationKey": "seeking-sre/14-in-the-beginning-there-was-chaos",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch14.html",
  "previous": "14-00-part-ii-near-edge-sre",
  "following": "15-the-intersection-of-reliability-and-privacy"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 14. In the Beginning, There Was Chaos
-->

<!-- English original
<a id="ref-in_the_beginningcomma_there_was_chaos"></a>
-->

<a id="ref-in_the_beginningcomma_there_was_chaos"></a>

<!-- English original
<em>Casey Rosenthal, Backplane.io (formerly Netflix)</em>
-->

<em>Casey Rosenthal，backplane.io（前身为 Netflix）</em>

<!-- English original
<a id="ref-ch14.html0"></a><a id="ref-ch14.html1"></a><a id="ref-ch14.html2"></a>Services go down and people have a bad time. Customers who rely on the service become frustrated, other systems that rely on the service stop working, and the people responsible for the system are paged. History suggests<sup><a id="ref-ch14fn1-marker"></a>[1](#ref-ch14fn1)</sup> that even the most celebrated online services are vulnerable to outages, even with hundreds and sometimes thousands of people dedicated to their operation and uptime. As software inexorably increases in complexity,<sup><a id="ref-ch14fn2-marker"></a>[2](#ref-ch14fn2)</sup> old methods of preventing errors and outages prove insufficient.
-->

<a id="ref-ch14.html0"></a><a id="ref-ch14.html1"></a><a id="ref-ch14.html2"></a>服务下降，人们的时间很糟糕。依赖该服务的客户会感到沮丧，其他依赖服务的系统停止工作，并且负责系统的人员将被寻呼。历史表明<sup><a id="ref-ch14fn1-marker"></a>[1](#ref-ch14fn1)</sup> 即使是最著名的在线服务也容易出现中断，即使有数百甚至数千人致力于其运营和正常运行时间。随着软件的复杂性无情地增加，<sup><a id="ref-ch14fn2-marker"></a>[2](#ref-ch14fn2)</sup> 防止错误和中断的旧方法被证明是不够的。

<!-- English original
In the not-so-distant past, best practices around testing, code style, and process gave us confidence that the code that we wrote and deployed would do what we expected it to do. We believe that practices like rigorous testing, Test-Driven Development (TDD), Agile feedback loops, pair programming, and many others can help reduce bugs in the long run. Practices like these are still very important, but they are not sufficient for engineering modern complex systems.
-->

在不远的过去，围绕测试、代码样式和过程的最佳实践让我们相信我们编写和部署的代码将完成我们期望的工作。我们相信严格的测试、测试驱动开发 (TDD)、敏捷反馈循环、配对编程等实践可以帮助减少长期的错误。像这样的实践仍然非常重要，但对于设计现代复杂系统来说还不够。

<!-- English original
New best practices are needed to give us confidence again in the systems that we build. Best practices are emerging to meet this need, and <em>chaos engineering</em> is among them. Chaos engineering is a new discipline pioneered at Netflix specifically designed to optimize for <em>availability</em> in complex, distributed systems. We can have our confidence, and engineer it, too.
-->

需要新的最佳实践来让我们再次对我们构建的系统充满信心。出现了满足这一需求的最佳实践，<em>混沌工程</em>就是其中之一。Chaos Engineering 是 Netflix 开创的一门新学科，专为复杂的分布式系统中的 <em>Availability</em> 而设计。我们可以拥有我们的信心，也可以对其进行设计。

<!-- English original
I ran the Chaos Team at Netflix for three years, during the period when we formalized chaos engineering, built a community around it, and brought that definition to the industry at large. This chapter introduces the class of problems that threaten availability in complex distributed systems. Then, we review the evolution of chaos engineering to illustrate how it evolved to meet that class of problems. We list five more advanced concepts in chaos engineering and close the chapter with a FAQ curated from audiences of many presentations and workshops on the topic.
-->

我在 Netflix 经营了 CHAOS 团队三年，当时我们正式化了 Chaos Engineering，围绕它建立了一个社区，并将这个定义带给了整个行业。本章介绍了威胁复杂分布式系统中可用性的问题类别。然后，我们回顾了混沌工程的演变，以说明它是如何演变以满足这类问题的。我们在混沌工程中列出了五个更高级的概念，并通过从许多关于该主题的演讲和研讨会的受众中策划的常见问题解答来结束本章。

<!-- English original
<a id="ref-problem_with_systems"></a>
-->

<a id="ref-problem_with_systems"></a>

<!-- English original
## The Problem with Systems
-->

## 系统问题

<!-- English original
<a id="ref-ch14.html3"></a><a id="ref-ch14.html4"></a>You can think of the engineering organization at Netflix as about a hundred small engineering teams, of around five to seven people each. The service—that product that the customers use—is architected as many hundreds of microservices working together. Every microservice is owned by just one team, and that team is responsible for everything: features, roadmap, operations, and uptime for that microservice.
-->

<a id="ref-ch14.html3"></a><a id="ref-ch14.html4"></a>您可以将 Netflix 的工程组织视为大约一百个小型工程团队，每个团队大约有 5 到 7 人。服务（客户使用的产品）的服务架构与数百个微服务一起工作。每个微服务仅由一个团队所有，该团队负责所有微服务的功能、路线图、操作和正常运行时间。

<!-- English original
An example of a microservice might be a customer microservice, which for a given customer ID serves up the metadata stored with that person. Another might be a personalization service that stores information about preferences related to a customer so that when a customer looks for something to watch on Netflix, we decorate their experience with context based on what they previously watched, and so on. And, of course, proxies and an API layer and specific datastores could all be microservices.
-->

微服务的一个示例可能是客户微服务，它为给定的客户 ID 提供与该人一起存储的元数据。另一个可能是一种个性化服务，它存储与客户相关的偏好信息，以便当客户在 Netflix 上寻找要观看的内容时，我们会根据他们之前观看的内容用上下文来装饰他们的体验，等等。当然，代理和 API 层和特定数据存储都可以是微服务。

<!-- English original
Imagine that one day a customer is watching <em>Stranger Things</em> on a train late at night. Let’s call this customer CLR. At a particular point in the show, a frightening scene surprises CLR, causing him to drop his laptop. He retrieves his laptop, and the show is no longer streaming, so he does what any reasonable customer would do and furiously refreshes his browser. It doesn’t load instantaneously, so he refreshes again…about 100 times.
-->

想象一下，有一天，一位顾客在深夜的火车上观看 <em>陌生人事物</em>。让我们称之为客户 CLR。在节目的某个特定点，一个可怕的场景让 CLR 感到惊讶，导致他掉下了笔记本电脑。他取回他的笔记本电脑，节目不再流式传输，所以他做了任何合理的客户都会做的事情，并疯狂地刷新他的浏览器。它不会瞬间加载，所以他再次刷新……大约 100 次。

<!-- English original
Now CLR is on a train and happens to be between cell towers, so he is currently partitioned from the internet. Those requests are actually being queued up in the web browser and the operating system. When internet connectivity returns, all 100 requests go through at once.
-->

现在 CLR 在火车上，恰好位于手机信号塔之间，因此他目前与互联网分区。这些请求实际上正在 Web 浏览器和操作系统中排队。当互联网连接返回时，所有 100 个请求同时完成。

<!-- English original
What happens on the Netflix side? The requests come in to a proxy, advance to an API layer, and fan out to multiple services like a personalization service, which extracts a user ID and requests that user from the customer service.
-->

Netflix 方面会发生什么？请求进入代理，前进到 API 层，并扇出多个服务，例如个性化服务，该服务提取用户 ID 并从客户服务中请求该用户。

<!-- English original
The customer service is large, so it spans a cluster of many nodes. It doesn’t make sense to store every customer’s data on every node, so instead a consistent hash of the ID directs requests for any particular customer to one particular primary node. Because teams are responsible for the operations of their microservices, they also ensure that the clusters autoscale to responsibly use resources, and hand off data in the case that a node goes down. They also have fallbacks in place to protect from degraded performance or errors; for example, the customer service can serve data from an in-memory cache if it can’t get data from disk, and the personalization service can serve a default user experience if it can’t get a response from the customer service.
-->

客户服务很大，因此它跨越多个节点的集群。在每个节点上存储每个客户的数据是没有意义的，因此 ID 的一致哈希将对任何特定客户的请求定向到一个特定的主节点。由于团队负责其微服务的操作，他们还确保集群自动缩放以负责任地使用资源，并在节点发生故障时交出数据。它们还具有备用功能，以防止性能下降或错误；例如，如果客户服务无法从磁盘获取数据，则客户服务可以提供来自内存缓存的数据，而个性化服务则可以提供默认用户体验，如果无法从客户服务处获得响应。

<!-- English original
Getting back to CLR’s case, 100 requests suddenly arrive simultaneously to the personalization service, which issues a corresponding 100 requests to the customer service. All 100 are consistently hashed and forwarded to one node in the cluster. This node can’t fetch the data from disk in time, so it does the sensible thing and returns results from the in-memory cache. These results might be somewhat stale, but that should be acceptable.
-->

回到 CLR 的案例中，100 个请求突然同时到达个性化服务，向客户服务发出相应的 100 个请求。所有 100 个都被一致地散列并转发到集群中的一个节点。该节点无法及时从磁盘中获取数据，因此它可以执行明智的操作并从内存缓存中返回结果。这些结果可能有些陈旧，但这应该是可以接受的。

<!-- English original
The autoscaling rules look at I/O and CPU load and scale up the cluster if the average work climbs too high. Conversely, they scale down the cluster if the average work falls too low. In this case, serving from in-memory cache is much less work than fetching from disk, so the average I/O and CPU load for the customer service drops. The autoscaling rules do the responsible thing and scale down the cluster, terminating the node that was doing the least amount of work, and shifting its data to other members of the cluster.
-->

如果平均工作量过高，自动缩放规则会查看 I/O 和 CPU 负载并扩展集群。相反，如果平均工作量太低，它们会缩小集群。在这种情况下，从内存缓存中提供服务比从磁盘获取要少得多，因此客户服务的平均 I/O 和 CPU 负载会下降。自动缩放规则执行负责任的事情并缩小集群，终止完成工作量最少的节点，并将其数据转移到集群的其他成员。

<!-- English original
The personalization service sees that the last request that it sent to the customer service did not complete in time (because that node was being shut down), and so it does the sensible thing and returns a fallback default user experience.
-->

个性化服务看到最后发送给客户服务的请求没有及时完成（因为该节点正在关闭），因此它执行了明智的事情并返回了回退默认用户体验。

<!-- English original
This last request is returned to CLR, the responses from the previous 99 having been thrown out. CLR looks at the default experience and can’t understand why it looks so different from the personalized experience that he’s used to. It doesn’t even have the bookmark to the point in the show before he dropped his laptop. CLR does what any reasonable customer would do: he refreshes the browser another 100 times.
-->

最后一个请求返回到 CLR，前 99 的响应已被丢弃。CLR 着眼于默认体验，无法理解为什么它看起来与他习惯的个性化体验如此不同。在他掉下笔记本电脑之前，它甚至没有到节目中的书签。CLR 做了任何合理的客户都会做的事情：他将浏览器再刷新 100 次。

<!-- English original
The cycle repeats: the customer service receives 100 requests, flips to serving data from in-memory cache, triggers the autoscaling policy, scales down, and the personalization service again returns a default fallback experience. Now, other customers who are assigned to those two terminated nodes are also seeing the fallback experience, so they too begin refreshing their browsers. We now have a user-induced retry storm. The additional traffic puts more pressure on the customer service, flipping the entire thing into serving from in-memory cache, dramatically reducing the average load, autoscaling the cluster down dramatically, until the remaining nodes can’t serve their function with stale data, the personalization service stalls, and the entire service collapses, bringing streaming video screeching to a halt.
-->

循环重复：客户服务接收 100 个请求，翻转到内存缓存中的数据，触发自动缩放策略，缩小，个性化服务再次返回默认的回退体验。现在，分配到这两个终止节点的其他客户也看到了后备体验，因此他们也开始刷新浏览器。我们现在有一个用户引发的重试风暴。额外的流量给客户服务带来了更大的压力，将整个东西从内存缓存中翻转到服务中，显着降低了平均负载，使集群自动缩小，直到剩余的节点无法通过陈旧的数据、个性化服务停滞和整个服务来服务他们的功能。崩溃，使流媒体视频停止。

<!-- English original
The above is entirely hypothetical and did not happen. But something like this <em>could</em> happen. So what went wrong?
-->

以上完全是假设性的，没有发生。但是类似的事情 <em>可能</em> 会发生。那么出了什么问题呢？

<!-- English original
The important lesson to learn from an example such as this one is that no human made an incorrect decision. The engineers were smart, and they followed reasonable industry best practices. They didn’t make a mistake, and yet the holistic behavior of the system produced an undesirable result.
-->

从这样的例子中吸取的重要教训是，没有人做出错误的决定。工程师很聪明，他们遵循了合理的行业最佳实践。他们没有犯错，但系统的整体行为产生了不良结果。

<!-- English original
<a id="ref-idm45637752956248"></a>By definition, a complex system is one in which no part can understand the whole. A complex system is unreasonable: you cannot reason about it. This is one of the reasons why Netflix doesn’t have a chief architect or similar role: no human (a component in the system) can hold a model of all of the moving parts in their head simultaneously and thus have any predictive power over the behavior of the system.
-->

<a id="ref-idm45637752956248"></a>根据定义，复杂的系统是任何部分都无法理解整体的系统。一个复杂的系统是不合理的：你无法推理它。这就是为什么 Netflix 没有首席架构师或类似角色的原因之一：没有人（系统中的一个组件）可以同时保存他们头部中的所有活动部件的模型，因此对系统的行为具有任何预测能力。

<!-- English original
How, then, do we prevent or minimize the undesirable behaviors of the system? There are two logical options: reduce the complexity so as to make it not a complex system, or find another way to steer the system even without understanding how it works in intricate detail. We call this latter option <em>navigating complexity</em>.
-->

那么，我们如何防止或最小化系统的不良行为呢？有两个逻辑选项：降低复杂性以使它不是一个复杂的系统，或者找到另一种方法来引导系统，即使不了解它是如何在复杂的细节中工作的。我们将后一种选项称为 <em>导航复杂性</em>。

<!-- English original
I don’t know of any practical, generalized theory for making a complex system not complex. Because many of the features we want in a system—feature velocity, performance, availability, and so on—necessarily introduce complexity, it isn’t clear to me that it’s even possible to make a system <em>uncomplex</em> without necessarily also making it worse.
-->

我不知道有什么实用的、广义的理论来使一个复杂的系统不复杂。因为我们在系统中想要的许多功能——特征速度、性能、可用性等——必然会引入复杂性，所以我不清楚是否有可能使系统 <em>uncomplex</em> 不一定也使它变得更糟。

<!-- English original
Instead of trying to reduce the complexity, we can then focus on the other avenue: learning to navigate the complexity.<a id="ref-idm45637752949112"></a><a id="ref-idm45637752959368"></a>
-->

然后，我们可以专注于另一个途径，而不是试图降低复杂性：学习驾驭复杂性。<a id="ref-idm45637752949112"></a><a id="ref-idm45637752959368"></a>

<!-- English original
<a id="ref-economic_pillars_of_complexity"></a>
-->

<a id="ref-economic_pillars_of_complexity"></a>

<!-- English original
## Economic Pillars of Complexity
-->

## 复杂性的经济基础

<!-- English original
<a id="ref-idm45637752965192"></a><a id="ref-idm45637752954680"></a><a id="ref-idm45637752953432"></a><a id="ref-idm45637752952184"></a>Kent Beck, the creator of Extreme Programming and proponent of TDD, introduced me to [a model](https://www.facebook.com/notes/kent-beck/taming-complexity-with-reversibility/1000330413333156/) that I call the Economic Pillars of Complexity (EPC). The model identifies four pillars of complexity that can confound progress when you’re making a product or delivering a service. We can think of the product or service as a system. Here are the four pillars:
-->

<a id="ref-idm45637752965192"></a><a id="ref-idm45637752954680"></a><a id="ref-idm45637752953432"></a><a id="ref-idm45637752952184"></a>Kent Beck 是 TDD 的极限编程的创建者和支持者，他向我介绍了 [一个模型](https://www.facebook.com/notes/kent-beck/taming-complexity-with-reversibility/1000330413333156/)，我称之为复杂性经济支柱 (EPC)。该模型确定了在您制作产品或提供服务时可能会混淆进度的四大支柱。我们可以将产品或服务视为一个系统。以下是四大支柱：

<!-- English original
**States**
-->

**状态**

<!-- English original
The number and nature of configurations that the system can be in.
-->

系统可以使用的配置的数量和性质。

<!-- English original
**Relationships**
-->

**关系**

<!-- English original
The number and nature of the ways in which parts of the system, including human operators, can interact.
-->

系统的各个部分（包括人工操作者）可以互动的方式的数量和性质。

<!-- English original
**Environment**
-->

**环境**

<!-- English original
Uncertainty introduced by the environment external to the system.
-->

系统外部环境引入的不确定性。

<!-- English original
**Irreversibility**
-->

**不可逆转**

<!-- English original
The degree to which a change to the system can be easily undone.
-->

对系统的更改可以很容易地消除的程度。

<!-- English original
All or none of these forms of complexity can exist in your system, but if you find that business goals are being overwhelmed by rampant complexity, it might be possible to cap one of the pillars and focus on the others where it might be more manageable. Ford is the classic example of tackling complexity in this way, limiting the states of the system by offering the Model T in only one color (black) for some years, and limiting relationships through assembly-line manufacturing.
-->

这些复杂形式的所有或不存在于您的系统中，但是如果您发现业务目标被猖獗的复杂性所压倒，则有可能限制其中一项支柱并专注于其他可能更易于管理的方面。福特是以这种方式解决复杂性的经典例子，通过仅提供一种颜色（黑色）的几年来限制系统的状态，并通过流水线制造来限制关系。

<!-- English original
In software systems, we can seldom limit the states. In modern systems like microservice architectures, we also don’t have much control over the nature of relationships between microservices. Irreversibility is an interesting pillar to think about, though. If we can make decisions, try things, and roll them back quickly enough, we can respond to the unreasonable nature of a complex system before unwanted systemic effects take hold or cause too much damage.
-->

在软件系统中，我们很少可以限制状态。在像微服务架构这样的现代系统中，我们对微服务之间关系的性质也没有太多控制权。不过，不可逆性是一个值得思考的有趣支柱。如果我们能够做出决定、尝试并足够快地回滚它们，我们就可以在不必要的系统性影响出现或造成太大损害之前对复杂系统的不合理性质做出反应。

<!-- English original
Microservices help with this by decoupling deployments and allowing small parts to change and roll back asynchronously. Some development practices like XP and Agile also optimize for reversibility, putting regular checkpoints into the development process so that ideas can be tested and rolled back quickly and easily. Immutable architectures, Continuous Delivery, and, arguably, cloud deployment in general all cap this pillar of complexity, allowing us to focus on navigating the other three pillars.
-->

微服务通过将部署解耦并允许小部件异步进行更改和回滚来帮助解决此问题。XP 和 Agile 等一些开发实践也针对可逆性进行了优化，将定期检查点放入开发过程中，以便可以快速轻松地测试想法并回滚。不可变的架构、持续交付，以及可以说，云部署通常都限制了这一复杂性的支柱，使我们能够专注于导航其他三个支柱。

<!-- English original
For the majority of software teams, capping one of the pillars isn’t an option. The decisions that could possibly constrain states, relationships, environment, or irreversibility have already been made or are thwarted by business goals and objectives. Other methods are required to confront the complexity.
-->

对于大多数软件团队来说，封顶其中一支柱子不是一种选择。可能限制国家、关系、环境或不可逆性的决定已经被商业目标和目标所阻碍。需要其他方法来面对复杂性。

<!-- English original
<a id="ref-beginning_chaos"></a>
-->

<a id="ref-beginning_chaos"></a>

<!-- English original
## Beginning Chaos
-->

## 混沌工程的起步

<!-- English original
<a id="ref-idm45637752937112"></a>When I arrived at Netflix in early 2015, Chaos Monkey had already been around for almost five years. When Netflix moved from data centers to the cloud in 2010 and 2011, the scaling profile changed from vertical to horizontal. On the cloud, services ran on many more but smaller instances. As a result of the higher number of instances, it became much more likely that in any given hour an instance would catastrophically fail or blink out of existence.
-->

<a id="ref-idm45637752937112"></a>当我在 2015 年初到达 Netflix 时，Chaos Monkey 已经存在了将近五年。当 Netflix 在 2010 年和 2011 年从数据中心转移到云端时，缩放配置文件从垂直变为水平。在云上，服务在更多但较小的实例上运行。由于实例数量的增加，在任何给定的时间，一个实例会发生灾难性的失败或眨眼，变得更有可能发生。

<!-- English original
<a id="ref-idm45637752935752"></a>Disappearing instances impact availability if they are Single Points of Failure (SPOFs), or if the sudden change in traffic profile causes a cascading failure. There are many easily accessible best practices that we can implement to prevent this. At Netflix, there is no CTO or, as I mentioned earlier, chief architect to pick best practices and issue an edict that all microservices must conform. The best practice solutions were at hand, but there was no efficient mechanism of delivery.
-->

<a id="ref-idm45637752935752"></a>消失的实例会影响可用性，如果它们是单点故障 (SPOF)，或者流量配置文件的突然变化导致级联故障。我们可以实施许多易于访问的最佳实践来防止这种情况发生。在 Netflix，没有 CTO 或我之前提到的首席架构师来选择最佳实践并发布所有微服务必须符合的法令。最佳实践解决方案就在眼前，但没有有效的交付机制。

<!-- English original
Instead of dictating best practices, the engineers at Netflix decided to take the pain that they wanted to solve—instances disappearing—and bring it to the forefront. Chaos Monkey is the result. Chaos Monkey pseudo-randomly selects about one instance of each service per day, and rudely turns it off, but only during business hours.
-->

Netflix 的工程师没有口述最佳实践，而是决定将他们想要解决的痛苦——实例消失——带到最前沿。Chaos Monkey 就是结果。Chaos Monkey 伪随机选择每天每项服务的一个实例，并粗鲁地将其关闭，但仅限于工作时间。

<!-- English original
Suddenly many engineers couldn’t work on what they had planned in their roadmap. Chaos Monkey had created a problem for them and put it right in front of their queue. Fortunately, engineers are great at solving problems right in front of them. All of those separate, small engineering teams were now all aligned to make their services resilient to instances disappearing.
-->

突然间，许多工程师无法按照他们在路线图中的计划进行工作。Chaos Monkey 给他们制造了一个问题，把它放在了他们的队列前面。幸运的是，工程师擅长解决他们面前的问题。所有这些独立的小型工程团队现在都齐心协力，使他们的服务对消失的实例具有弹性。

<!-- English original
And it worked: in four years, Netflix has had many, many instances disappear, but only one outage related to a SPOF. The vast majority of microservices are now resilient to that event.
-->

它奏效了：在四年中，Netflix 的情况很多很多，但只有一次与 SPOF 相关的中断。绝大多数微服务现在对该事件具有弹性。

<!-- English original
In that one case where we did have an outage, it was Chaos Monkey that terminated the instance. Fortunately, the service had just been deployed and the engineers responsible were still at the office, so context was readily at hand to resolve the outage quickly. Compare that to the situation if we didn’t have Chaos Monkey; that instance could become unstable months or years after deployment and none of the context would be at hand to identify and fix the issue in a timely fashion.
-->

在我们确实中断的那种情况下，是 Chaos Monkey 终止了实例。幸运的是，该服务刚刚部署，负责的工程师仍在办公室，因此上下文随时可以快速解决中断问题。将其与我们没有 Chaos Monkey 的情况进行比较；该实例可能在部署后数月或数年变得不稳定，并且不会有任何上下文及时识别和解决问题。

<!-- English original
<a id="ref-navigating_complexity_for_safety"></a>
-->

<a id="ref-navigating_complexity_for_safety"></a>

<!-- English original
## Navigating Complexity for Safety
-->

## 在复杂系统中保障安全

<!-- English original
<a id="ref-idm45637752924728"></a><a id="ref-idm45637752921944"></a>The human factors expert Jens Rasmussen proposed a model that describes how systems evolve over time away from boundaries that are visible to the people doing the work. The three boundaries are Economics, Workload, and Safety. These boundaries are crossed in failure. If something becomes too expensive, for example, it crosses the Economics boundary and then maybe the company goes out of business. If something becomes too much work, the Workload boundary is crossed and nothing else gets done and everyone has a bad time, and so on.
-->

<a id="ref-idm45637752924728"></a><a id="ref-idm45637752921944"></a>人为因素专家 Jens Rasmussen 提出了一个模型，该模型描述了系统如何随着时间的推移远离工作人员可见的边界。这三个边界是经济、工作量和安全性。这些界限在失败中跨越。例如，如果某些东西变得太昂贵，它就会跨越经济学界限，然后公司可能会倒闭。如果某事变得太多工作，工作负荷边界就会跨越，没有其他事情完成，每个人的时间都很糟糕，等等。

<!-- English original
In most software engineering situations, it’s not difficult to model the team’s budget or get an idea of how expensive the resources are to run an application—the overall cost captured in Economics. Likewise, with Workload, in most cases engineers will have a good intuition about how many people work on developing and maintaining the project that they work on, how many hours they put in, and how difficult it is to make progress—these are all signals. Cost overruns, coworkers complaining about how many hours they put in, expectations around urgency—these are also signals. These signals provide an awareness of the boundary.
-->

在大多数软件工程情况下，对团队的预算进行建模或了解运行应用程序的资源的成本——经济学中捕获的总体成本并不难。同样，对于工作量，工程师在大多数情况下会对有多少人致力于开发和维护他们工作的项目、投入多少小时以及取得进展的难度有一个很好的直觉——这些都是信号。成本超支，同事抱怨他们投入了多少小时，对紧迫性的期望——这些也是信号。这些信号提供了对边界的认识。

<!-- English original
One of the roles of management is to reinforce this and provide a strong signal to a team or organization if it drifts too close to one of the boundaries. “Hey, we are running out of money and have only two months left of runway to get this feature built,” is a great example of a strong signal for the Economics boundary. Most software projects have strong signals for Economics and Workload boundaries.
-->

管理的作用之一是加强这一点，并在团队或组织的漂移太接近边界之一时向团队或组织提供强烈的信号。“嘿，我们的钱用完了，只剩下两个月的跑道来建造这个功能，”这是经济边界的一个很好的信号的很好的例子。大多数软件项目对经济和工作负载边界都有很强的信号。

<!-- English original
The same cannot be said about Safety. Software engineers don’t know how fragile their system is, right up until the moment that it unexpectedly breaks. In most cases, there is no signal for Safety. As a result, software projects are naturally motivated to make their system less expensive and easier to operate. They drift away from the Economics and Workload boundary, toward the Safety boundary. Over time, a system in this situation drifts to being cheaper and doing more work and, unbeknownst to the operators, less safe.
-->

安全性也不能这样说。软件工程师不知道他们的系统有多脆弱，直到它出乎意料地坏了。在大多数情况下，没有安全信号。因此，软件项目自然会被动机，使他们的系统更便宜且更易于操作。它们从经济和工作负荷边界向安全边界漂移。随着时间的推移，在这种情况下的系统会变得更便宜，做更多的工作，操作员不知道，不太安全。

<!-- English original
The beauty of Chaos Monkey is that it creates that signal of Safety. If the boundary for safety is crossed when an instance disappears, you will quickly discover that when it drops an instance during business hours. The repercussions of being vulnerable to an instance disappearing—whatever those repercussions may be—are exposed when that condition is forced. This is a strong signal to the service owners of just how safe they really are. As a result, the microservices at Netflix stay resilient to this type of safety issue, preventing the system from gradually drifting into a less safe arrangement.
-->

Chaos Monkey 的美妙之处在于它创造了安全的信号。如果实例消失时跨越了安全边界，您将在工作时间内快速发现该实例丢弃时。当这种情况被迫时，对一个实例的易受攻击的影响——无论这些影响是什么——都会暴露出来。这对服务所有者来说是一个强烈的信号，他们的安全性。因此，Netflix 的微服务能够应对此类安全问题，从而防止系统逐渐漂移到不太安全的布置中。

<!-- English original
<a id="ref-chaos_goes_big"></a>
-->

<a id="ref-chaos_goes_big"></a>

<!-- English original
## Chaos Goes Big
-->

## 大规模开展混沌工程

<!-- English original
<a id="ref-idm45637752918056"></a><a id="ref-idm45637752932840"></a><a id="ref-idm45637752913656"></a>Building on the success of Chaos Monkey, Netflix decided to go big. Instead of just terminating instances, we turn off an entire region. They call this <em>Chaos Kong</em>.
-->

<a id="ref-idm45637752918056"></a><a id="ref-idm45637752932840"></a><a id="ref-idm45637752913656"></a>在 Chaos Monkey 的成功基础上，Netflix 决定大放异彩。我们不仅仅终止实例，而是关闭整个区域。他们称之为 <em>Chaos Kong</em>。

<!-- English original
In case you are unfamiliar with cloud terminology, a region can be thought of as a major data center. The control plane for Netflix is deployed in three geographically distributed regions. This handles traffic for all of the devices that interact with the streaming service. The Traffic team at Netflix has built orchestration that allows us to detect a severe outage in one region and move all of those customers over to the other two regions. Because control plane traffic alone accounts for more than 3% of the bits on the internet in North America, this is quite a large shift.
-->

如果您不熟悉 Cloud 术语，则可以将区域视为主要数据中心。Netflix 的控制平面部署在三个地理分布的区域。这将处理与流服务交互的所有设备的流量。Netflix 的交通团队建立了编排，使我们能够检测到一个地区的严重中断，并将所有这些客户转移到其他两个地区。因为仅控制平面交通量就占北美互联网上比特币的 3% 以上，这是一个相当大的转变。

<!-- English original
Chaos Kong is exercised regularly to verify the orchestration that the Traffic team has built. More important, it verifies that all of the microservices can survive a regional outage. It generates a Safety signal for the microservice owners, to prevent the system from drifting into a less safe configuration.
-->

Chaos Kong 会定期进行，以验证交通团队建立的编排。更重要的是，它验证了所有微服务都可以在区域中断中幸存下来。它为微服务所有者生成安全信号，以防止系统漂移到不太安全的配置中。

<!-- English original
<a id="ref-formalization"></a>
-->

<a id="ref-formalization"></a>

<!-- English original
## Formalization
-->

## 形式化

<!-- English original
By the end of 2015, Chaos Monkey and Chaos Kong were well-understood fixtures at Netflix. These two programs generated pretty solid Safety signals for small-scale disruptions (instances disappearing) and very-large-scale disruptions (regions disappearing). Not much existed to generate a Safety signal for the systemic effects: all of the interesting interactions between microservices that lead to unforeseeable effects, both good and bad.
-->

到 2015 年底，Chaos Monkey 和 Chaos Kong 成为 Netflix 的众所周知的固定装置。这两个程序为小规模干扰（实例消失）和非常大规模的中断（区域消失）产生了相当可靠的安全信号。生成系统效应的安全信号并不多：微服务之间的所有有趣交互会导致不可预见的影响，无论好坏。

<!-- English original
What would such a system look like? I was given a small budget (two headcount) to build a Chaos team. I went around the company and asked, “What is chaos engineering?” The most common answer was some form of, “That’s when we break things in production.” I asked around the industry and got the same reply. The problem with that answer is that it’s not a definition. Many things can break in production and provide no value to business. In fact, breaking things in production from within a system is easy to do, but I suspect the Chaos team would get no appreciation within the company if that was their only goal.
-->

这样的系统会是什么样子？我得到了少量的预算（两个人）来建立一个混乱的团队。我走到公司周围问：“什么是混沌工程？” 最常见的答案是某种形式的“那是我们在生产中破坏东西的时候”。我问了整个行业，得到了同样的答复。这个答案的问题在于它不是一个定义。许多事情可能会在生产中破裂，对业务没有任何价值。事实上，从系统中分解生产中的东西很容易，但我怀疑如果这是他们唯一的目标，混沌团队在公司内部不会得到赞赏。

<!-- English original
I sat down with the nascent Chaos team to formalize the practice. The result is a manifesto of sorts available at [PrinciplesofChaos.org](http://principlesofchaos.org/). We defined an empirical practice that has clear goals, boundaries, and best practices. This allows us to generate buy-in, plan, and evaluate. We now know whether we are doing chaos engineering or not, how well, and to what end.
-->

我与新生的混乱团队坐下来正式确定这种做法。结果是 [principlesofchaos.org](http://principlesofchaos.org/) 上提供的各种宣言。我们定义了一种具有明确目标、边界和最佳实践的实证实践。这使我们能够产生支持、计划和评估。我们现在知道我们是否在进行混沌工程、多好以及达到什么目的。

<!-- English original
Western science is predicated on an empirical process of falsifiability. We build confidence in an explanation for some observed phenomena by proving that alternative explanations are incorrect. Chaos engineering borrows heavily from this. A definition from the manifesto captures the essence: “The facilitation of experiments to uncover systemic weaknesses.” The four steps of building an experiment are as follows:
-->

西方科学基于可证伪的实证过程。我们通过证明替代解释是不正确的来建立对一些观察到的现象的解释的信心。Chaos Engineering 大量借鉴了这一点。宣言的定义抓住了本质：“促进实验以发现系统性弱点。” 构建实验的四个步骤如下：

<!-- English original
> 1. Start by defining “steady state” as some measurable output of a system that indicates normal behavior.
> 2. Hypothesize that this steady state will continue in both the control group and the experimental group.
> 3. Introduce variables that reflect real-world events like servers that crash, hard drives that malfunction, network connections that are severed, and so on.
> 4. Try to disprove the hypothesis by looking for a difference in steady state between the control group and the experimental group.<sup><a id="ref-ch14fn3-marker"></a>[3](#ref-ch14fn3)</sup>
-->

> 1. 首先将“稳定状态”定义为表示正常行为的系统的一些可测量输出。
> 2. 假设这种稳态将在对照组和实验组中继续进行。
> 3. 引入反映现实世界事件的变量，例如崩溃的服务器、故障的硬盘驱动器、被切断的网络连接等。
> 4. 尝试通过寻找对照组和实验组之间的稳态差异来反驳该假设。<sup><a id="ref-ch14fn3-marker"></a>[3](#ref-ch14fn3)</sup>

<!-- English original
This template for building experiments can be applied to any instantiation of chaos engineering in practice. For Chaos Monkey and Chaos Kong, Netflix looks at the number of videos streaming as the steady state given that this number is fairly well defined and well understood. Deviations in that number between a control group and an experimental group are easy to spot.
-->

这个用于建筑实验的模板可以应用于实践中的任何混沌工程的实例化。对于 Chaos Monkey 和 Chaos Kong 来说，Netflix 将视频流媒体的数量视为稳定状态，因为这个数字的定义相当明确且被很好地理解。对照组和实验组之间该数字的偏差很容易被发现。

<!-- English original
Exploring the solution space of things that could disrupt the system’s steady state will never be exhaustive. There are an infinite number of things that could go wrong. Because certainty isn’t possible, we settle for confidence. A successful program of experimentation increases confidence. The more experiments that run without disproving our hypothesis, the more confidence we have in our system’s stability.
-->

探索可能扰乱系统稳定状态的事物的解决方案空间永远不会是详尽的。有无数的事情可能会出错。因为确定性是不可能的，我们满足于信心。一个成功的实验计划增加了信心。在不证实我们的假设的情况下进行的实验越多，我们对系统稳定性的信心就越大。

<!-- English original
There are many technical considerations to address when you are implementing a chaos engineering program, but most of those are going to be specific to the system of interest. The template of experimentation should be universal.
-->

当您实施混沌工程计划时，有许多技术考虑需要解决，但其中大多数将特定于感兴趣的系统。实验模板应该是通用的。

<!-- English original
<a id="ref-advanced_principles"></a>
-->

<a id="ref-advanced_principles"></a>

<!-- English original
## Advanced Principles
-->

## 高级原则

<!-- English original
<a id="ref-idm45637752919560"></a>We can use the template of experimentation to know whether we are performing chaos engineering. We also defined some advanced principles to know whether we are doing it well. Here are those advanced principles:
-->

<a id="ref-idm45637752919560"></a>我们可以使用实验模板来了解我们是否正在进行混沌工程。我们还定义了一些高级原则，以了解我们是否做得很好。以下是这些高级原则：

<!-- English original
**Build a hypothesis around steady-state behavior**
-->

**围绕稳态行为建立假设**

<!-- English original
As engineers, we often have a proclivity to dig into a problem. We want to figure out how something works. But chaos engineering isn’t about how something works. That’s model <em>validation</em>. We want model <em>verification</em>. We already know that a complex system can’t fit inside any individual’s head. So instead of figuring out <em>how</em> something works, we want to keep the focus on <em>whether</em> it works. Focusing on steady-state behavior helps keep us closer to “whether,” which helps us get the most value out of chaos engineering.
-->

作为工程师，我们经常倾向于深入研究一个问题。我们想弄清楚某事是如何运作的。但混沌工程不是关于某事的运作方式。那是模型<em>验证</em>。我们想要模型<em>验证</em>。我们已经知道，一个复杂的系统无法容纳任何人的头脑。所以而不是弄清楚<em>如何</em>一些有效的东西，我们希望专注于<em>是否</em>它有效。专注于稳态行为有助于使我们更接近“是否”，这有助于我们从混沌工程中获得最大的价值。

<!-- English original
**Vary real-world events**
-->

**改变现实世界的事件**

<!-- English original
The variables in the experiments should reflect the plausible range of conditions as accurately as can be conceived. There is an art to this, because it does rely on some historical knowledge and hence expertise. This principle provides the opportunity to reflect on the risks to stability and prioritize accordingly.
-->

实验中的变量应尽可能准确地反映条件的合理范围。这有一种艺术，因为它确实依赖于一些历史知识，因此依赖于一些专业知识。这一原则提供了反思稳定风险的机会，并相应地优先考虑。

<!-- English original
**Run experiments in production**
-->

**在生产中运行实验**

<!-- English original
Keep in mind that the point of chaos engineering is to generate new knowledge. If you know (or suspect) that running an experiment will disprove the hypothesis, don’t run it. Fix the problem first. Make your system resilient to the variable you want to verify. After you think you have a sound hypothesis, run the experiment to build confidence. Staged environments can never be identical to production environments. Run experiments in production for the best, most accurate results.
-->

请记住，混沌工程的意义在于产生新的知识。如果您知道（或怀疑）进行实验会反驳假设，请不要运行它。先解决问题。使您的系统对要验证的变量具有弹性。在你认为你有一个合理的假设之后，运行实验来建立信心。分阶段的环境永远不能与生产环境相同。在生产中进行实验以获得最佳、最准确的结果。

<!-- English original
**Automate experiments to run continuously**
-->

**自动化实验以连续运行**

<!-- English original
Complex systems are dynamic. The confidence that you should have in a system decays with the time since the last experiment was run. To create the safety signal that you desire, you need to run experiments continuously, not just on occasion or during game-day events.
-->

复杂的系统是动态的。自上次实验运行以来，您在系统中应该拥有的信心会随着时间的推移而衰减。要创建您想要的安全信号，您需要连续进行实验，而不仅仅是偶尔或在比赛日活动期间。

<!-- English original
**Minimize blast radius**
-->

**最小化影响范围**

<!-- English original
As the sophistication of chaos engineering tools increases, it opens the possibility of making experiments more precise. Precision becomes a cyclical positive reinforcement for more experiments, covering more of the search space. Especially when you’re running experiments in a production environment, that doesn’t mean you necessarily have to expose all of production to the same variable. Scoping segments of production traffic to specific variables allows you to run more experiments concurrently and makes the discovery of a hazard safer.
-->

随着混沌工程工具的复杂性增加，它开启了使实验更加精确的可能性。精度成为更多实验的循环正强化，覆盖更多的搜索空间。尤其是在生产环境中运行实验时，这并不意味着您必须将所有生产都暴露给同一个变量。将生产流量的段限定为特定变量允许您同时运行更多的实验，并使发现危害更安全。

<!-- English original
<a id="ref-frequently_asked_questions"></a>
-->

<a id="ref-frequently_asked_questions"></a>

<!-- English original
## Frequently Asked Questions
-->

## 经常问的问题

<!-- English original
<a id="ref-idm45637752880952"></a>Outside of technical considerations, there are often many techno-social questions around chaos engineering. Here are the most common questions I have received in Q&amp;A sessions and online forums, with general answers.
-->

<a id="ref-idm45637752880952"></a>除了技术考虑之外，通常还有许多围绕混沌工程的技术社会问题。以下是我在问答环节和在线论坛中收到的最常见问题，并提供一般答案。

<!-- English original
<strong>Q:</strong> How do I get buy-in from management to implement a chaos program?
-->

<strong>问：</strong> 如何获得管理层的支持以实施 CHAOS 计划？

<!-- English original
<strong>A:</strong> The best way to get management to buy in to the value of chaos engineering is, as <a id="ref-idm45637752879208"></a>Churchill said, “Never let a good crisis go to waste.” The safety signal is missing in most software organizations. In a complex system, you can’t know how close you are to a failure until just after you experience it. This can cause buy-in issues because the ROI of an investment in chaos engineering isn’t obvious until after the system drifts so far into an unsafe condition that it crosses the line into a failure. This was the case even at Netflix. Take advantage of the insight gained from an incident and use that to make a case for chaos engineering, which can prevent future failures by revealing the safety signal early.
-->

<strong>答：</strong> 让管理层接受混沌工程价值的最佳方式是，正如 <a id="ref-idm45637752879208"></a> Churchill 所说，“永远不要让一场好的危机白白浪费。” 大多数软件组织都缺少安全信号。在一个复杂的系统中，直到你体验到失败，你才知道你离失败有多近。这可能会导致买入问题，因为直到系统进入到一个不安全的状态，以至于它越过线路进入故障后，混沌工程投资的投资回报率才是显而易见的。即使在 Netflix 也是如此。利用从事件中获得的洞察力，并利用它来为混沌工程提供理由，通过及早揭示安全信号来防止未来的故障。

<!-- English original
<strong>Q:</strong> How do I get Chaos Engineering started at my organization?
-->

<strong>问：</strong> 如何在我的组织中开始混沌工程？

<!-- English original
<strong>A:</strong> This is highly dependent on the technical maturity of the system and the organizational support that chaos engineering has. [Nora Jones](https://www.linkedin.com/in/norajones1/) has [spoken at length](https://www.infoq.com/podcasts/nora-jones-chaos-engineering) on some of the options available to people seeking to introduce chaos engineering into their organization.
-->

<strong>A：</strong>这高度依赖于系统的技术成熟度和混沌工程的组织支持。[Nora Jones](https://www.linkedin.com/in/norajones1/)有[长篇大论](https://www.infoq.com/podcasts/nora-jones-chaos-engineering)关于寻求将混沌工程引入他们的组织的人们可用的一些选项。

<!-- English original
<strong>Q:</strong> Does chaos engineering apply in my industry?
-->

<strong>问：</strong> 混沌工程是否适用于我的行业？

<!-- English original
<strong>A:</strong> Early on, we would hear comments from the fintech industry along the lines of, “Sure, chaos engineering is fine at Netflix, but I have actually money on the line. We can’t experiment in production in fintech.” This statement hides a supposition that the likelihood and scope of a failure in the future is known. If the software in question is a complex system, that supposition cannot be true. To put it another way: Would you rather discover chaos in your system in a controlled manner or do you instead want to wait until a failure surprises you? Chaos engineering is now a common practice at many fintech companies as well as large banks and financial asset institutions. More recently, we would hear comments from the medical industry along the lines of, “Sure, chaos engineering is fine at Netflix or banks, but I have actual lives on the line. We can’t experiment in production in medicine.” The clinical trial is often held up as the pinnacle of Western science. We remind people working in medicine that clinical trials are basically chaos experiments running in production—with human lives on the line. The type of experimentation that inspires chaos engineering was in fact pioneered in medicine. That doesn’t suggest that we can be careless when lives are on the line; rather, it should stand as a testament to the approach.
-->

<strong>答：</strong> 早期，我们会听到来自金融科技行业的评论，“当然，Netflix 的混沌工程很好，但我实际上有钱。我们不能在金融科技领域进行生产实验。” 该声明隐藏了一个假设，即未来失败的可能性和范围是已知的。如果有问题的软件是一个复杂的系统，这个假设不可能是真的。换句话说：你宁愿以受控的方式在系统中发现混乱，还是想等到失败让你感到惊讶？混沌工程现在是许多金融科技公司以及大型银行和金融资产机构的常用做法。最近，我们会听到来自医疗行业的评论，“当然，Netflix 或银行的混沌工程很好，但我有实际生活。我们不能在医学中进行生产实验。” 临床试验经常被认为是西方科学的巅峰之作。我们提醒从事医学工作的人，临床试验基本上是在生产中进行的混沌实验——人类的生命即将发生。激发混沌工程的实验类型实际上是医学上的先驱。这并不意味着我们在生命危险时可以粗心大意。相反，它应该作为方法的证明。

<!-- English original
<strong>Q:</strong> Do I really have to run experiments in production?
-->

<strong>问：</strong> 我真的必须在生产中进行实验吗？

<!-- English original
<strong>A:</strong> If you aren’t, you are building confidence in a system that isn’t yours. The boundary that we draw around a system is arbitrary. If you experiment in a staged environment rather than a production environment, you might still learn useful things; however, by definition you can’t know all of the components that go into a complex system that could lead to undesirable behavior. This means that the boundary you draw around the staged environment cannot be an exact replica of production, no matter how much time you spend certifying the similarities. There is always the possibility that the production environment will exhibit a behavior not seen in the staged environment. Running experiments in production is more accurate, and accuracy is crucial when you’re building confidence.
-->

<strong>A:</strong> 如果你不是，你就是在建立一个不属于你的系统的信心。我们围绕系统绘制的边界是任意的。如果您在分阶段的环境而不是生产环境中进行实验，您可能仍然会学习有用的东西；但是，根据定义，您无法了解进入复杂系统的所有组件，这些组件可能会导致不良行为。这意味着无论您花多少时间证明相似性，您在分阶段环境中绘制的边界都不能是生产的精确复制品。生产环境总是有可能表现出在分阶段环境中看不到的行为。在生产中进行实验更准确，当您建立信心时，准确性至关重要。

<!-- English original
<a id="ref-conclusion-id00006"></a>
-->

<a id="ref-conclusion-id00006"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
Reliability is created by people: the engineers who write the functionality, those who operate and maintain the system, and even the management that allocates resources toward it. SREs have a special role in creating that reliability, bringing to bear best practices and focused attention to this property of the system. Tools can help. Chaos engineering is another tool that SREs and dedicated chaos engineering practitioners can use to create reliability.
-->

可靠性是由人创造的：编写功能的工程师，操作和维护系统的工程师，甚至为其分配资源的管理人员。SRE 在创造这种可靠性、发挥最佳实践并关注系统这一特性方面发挥着特殊作用。工具可以提供帮助。混沌工程是 SRE 和专业的 CHAOS 工程从业人员可以用来创造可靠性的另一个工具。

<!-- English original
Chaos engineering is not about creating chaos; rather, it is about exposing chaos inherent in the system. With a thoughtful discipline structured in basic principles of Western empiricism, chaos engineering can teach us about the complex systems that we build and manage. This discipline becomes increasingly relevant as more of software engineering moves into the realm of complex systems. As practitioners in this industry, our success relies not on removing the complexity from our systems, but on learning to live with it, navigate it, and optimize for other business-critical properties despite the underlying complexity.<a id="ref-idm45637752859768"></a><a id="ref-idm45637752869096"></a><a id="ref-idm45637752867880"></a>
-->

混沌工程不是制造混乱；相反，它是关于暴露系统固有的混乱。凭借以西方经验主义的基本原理为结构的深思熟虑的学科，混沌工程可以教我们构建和管理的复杂系统。随着越来越多的软件工程进入复杂系统领域，这一学科变得越来越重要。作为这个行业的从业者，我们的成功不依赖于从我们的系统中消除复杂性，而是学习与它一起生活、导航和优化其他业务关键属性，尽管存在潜在的复杂性。<a id="ref-idm45637752859768"></a><a id="ref-idm45637752869096"></a><a id="ref-idm45637752867880"></a>

<!-- English original
<a id="ref-idm45637752854072"></a>
-->

<a id="ref-idm45637752854072"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Casey Rosenthal is the CTO of Backplane.io, providing availability and security in the form of a cloud-hosted traffic management service. Prior to Backplane.io, he managed both the Chaos Engineering team and the Traffic Engineering team simultaneously at Netflix. Casey Rosenthal co-wrote the [book on chaos engineering](http://www.oreilly.com/webops-perf/free/chaos-engineering.csp).
-->

Casey Rosenthal 是 Backplane.io 的 CTO，以云托管的流量管理服务的形式提供可用性和安全性。在 Backplane.io 之前，他同时在 Netflix 管理 Chaos 工程团队和交通工程团队。Casey Rosenthal 共同撰写了 [混沌工程书](http://www.oreilly.com/webops-perf/free/chaos-engineering.csp)。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch14fn1"></a><sup>[1](#ref-ch14fn1-marker)</sup> [Amazon AWS outage on 2/28/17](https://techcrunch.com/2017/02/28/amazon-aws-s3-outage-is-breaking-things-for-a-lot-of-websites-and-apps/); [Google Gdoc outage on 11/15/17](https://www.washingtonpost.com/news/the-switch/wp/2017/11/15/google-docs-is-back-after-a-major-outage/); [Facebook outage on 10/11/17](https://mashable.com/2017/10/11/facebook-is-down-oct-11/); [Apple iCloud outage on 1/26/18](http://www.businessinsider.com/apples-icloud-service-is-having-technical-issues-2018-1)
-->

<a id="ref-ch14fn1"></a><sup>[1](#ref-ch14fn1-marker)</sup> [2/28/17](https://techcrunch.com/2017/02/28/amazon-aws-s3-outage-is-breaking-things-for-a-lot-of-websites-and-apps/) 的亚马逊 AWS 中断；[Google GDOC 2017 年 11 月 15 日中断](https://www.washingtonpost.com/news/the-switch/wp/2017/11/15/google-docs-is-back-after-a-major-outage/)；[2017 年 10 月 11 日 Facebook 中断](https://mashable.com/2017/10/11/facebook-is-down-oct-11/)；[2018 年 1 月 26 日 Apple iCloud 中断](http://www.businessinsider.com/apples-icloud-service-is-having-technical-issues-2018-1)

<!-- English original
<a id="ref-ch14fn2"></a><sup>[2](#ref-ch14fn2-marker)</sup> The second Law of Software Evolution ([<em>https://ieeexplore.ieee.org/document/1456074/</em>](https://ieeexplore.ieee.org/document/1456074/)) states that net complexity will increase in a manner similar to entropy, and combined with the Law of Requisite Variety ([<em>http://requisitevariety.co.uk/what-is-requisite-variety/</em>](http://requisitevariety.co.uk/what-is-requisite-variety/)), we can safely assume that complexity in software will increase as long as more software is written.
-->

<a id="ref-ch14fn2"></a><sup>[2](#ref-ch14fn2-marker)</sup> 软件进化的第二定律（[<em>https://ieeexplore.ieee.org/document/1456074/</em>](https://ieeexplore.ieee.org/document/1456074/)) 指出净复杂度将以类似于熵的方式增加，并结合必要的多样性定律（[<em>http://requisitevariety.co.uk/what-is-requisite-variety/</em>](http://requisitevariety.co.uk/what-is-requisite-variety/))，我们可以放心地假设，只要编写更多的软件，软件的复杂性就会增加。

<!-- English original
<a id="ref-ch14fn3"></a><sup>[3](#ref-ch14fn3-marker)</sup> Quote from [principlesofchaos.org](http://principlesofchaos.org).
-->

<a id="ref-ch14fn3"></a><sup>[3](#ref-ch14fn3-marker)</sup> 引用 [PrinciplesofChaos.org](http://principlesofchaos.org)。
