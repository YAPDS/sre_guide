{
  "title": "第 25 章　可编写脚本的负载均衡器",
  "heading": "第 25 章　可编写脚本的负载均衡器",
  "weight": 33,
  "translationKey": "seeking-sre/25-scriptable-load-balancers",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch25.html",
  "previous": "24-immutable-infrastructure-and-sre",
  "following": "26-the-service-mesh-wrangler-of-your-microservices"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 25. Scriptable Load Balancers
-->

<!-- English original
<a id="ref-scriptable_load_balancers"></a>
-->

<a id="ref-scriptable_load_balancers"></a>

<!-- English original
<em>Emil Stolarsky, DigitalOcean (formerly Shopify)</em>
-->

<em>Emil Stolarsky，DigitalOcean（以前称为 Shopify）</em>

<!-- English original
<a id="ref-ch25.html0"></a><a id="ref-ch25.html1"></a>When scalability problems occur, there’s no time to go back and rearchitect or refactor an entire web service. Inevitably the service you’re responsible for will go down as a result of being overloaded. Sometimes, you’re hoping for a miracle in the form of an easily fixable, bad database query. Or maybe you’re able to simply scale up the number of workers. But what about when you don’t have the time, money, or people needed for solving the problem at hand? Luckily, there’s a new suite of tools that are making a name for themselves in small corners of our industry that can forever change the way we approach scalability and our roles as SREs: <em>scriptable load balancers</em>.
-->

<a id="ref-ch25.html0"></a><a id="ref-ch25.html1"></a>当发生可伸缩性问题时，没有时间返回并重构或重构整个 Web 服务。不可避免地，您负责的服务将因超载而下降。有时，您希望以易于修复、糟糕的数据库查询的形式出现奇迹。或者，也许您可以简单地扩大工人的数量。但是，当您没有时间、金钱或解决手头问题所需的人时呢？幸运的是，有一套新的工具正在我们行业的小角落中声名鹊起，它可以永远改变我们作为 SRE 的可扩展性和我们的角色的方式：<em>可脚本负载均衡器</em>。

<!-- English original
<a id="ref-idm45637750386808"></a>Scriptable load balancers are proxies that can have their request/response processing flow modified through a scripting language such as Lua. This opens new ways for infrastructure teams to shard applications, mitigate Distributed Denial of Service (DDoS) attacks, and handle high load. Small teams can now solve difficult or seemingly impossible problems in novel and elegant ways. The ability to add high-performance, custom logic to a load balancing tier isn’t new; however, the ability to do that at an organization of any size is. And that’s why scriptable load balancers could be game changing.
-->

<a id="ref-idm45637750386808"></a>可脚本化的负载均衡器是可以通过诸如 Lua 等脚本语言修改其请求/响应处理流的代理。这为基础架构团队开辟了分片应用程序、缓解分布式拒绝服务 (DDoS) 攻击和处理高负载的新方法。小团队现在可以以新颖而优雅的方式解决困难或看似不可能的问题。将高性能的自定义逻辑添加到负载均衡层的能力并不新鲜。然而，在任何规模的组织中做到这一点的能力是。这就是为什么可编写脚本的负载均衡器可以改变游戏规则的原因。

<!-- English original
<a id="ref-scriptable_load_balancers_the_new_kid_on"></a>
-->

<a id="ref-scriptable_load_balancers_the_new_kid_on"></a>

<!-- English original
## Scriptable Load Balancers: The New Kid on the Block
-->

## 可编写脚本的负载均衡器：新兴工具

<!-- English original
<a id="ref-ch25.html2"></a>Look at almost any web service, and often you’ll find a load balancer being the first thing a request hits, as [Figure 25-1](#ref-architecture_of_a_typical_web_application) depicts.<sup><a id="ref-ch28ftnref1-marker"></a>[1](#ref-ch28ftnref1)</sup> These servers act as proxies, receiving requests (HTTP or otherwise) and forwarding them to a specified pool of upstream servers. They have become ubiquitous for their value in improving resiliency and performance. Today, they’re often used for not much more than Secure Sockets Layer (SSL) offloading, simple caching, and distributing load across multiple upstreams.
-->

<a id="ref-ch25.html2"></a>查看几乎所有 Web 服务，通常您会发现负载均衡器是请求最先被击中的内容，如 [图 25-1](#ref-architecture_of_a_typical_web_application) 所描绘的。<sup><a id="ref-ch28ftnref1-marker"></a>[1](#ref-ch28ftnref1)</sup> 这些服务器充当代理，接收请求（HTTP 或其他）并将它们转发到指定的上游服务器池。它们在提高弹性和性能方面的价值无处不在。如今，它们通常仅用于安全套接字层 (SSL) 卸载、简单缓存和在多个上游分发负载。

<!-- English original
<a id="ref-architecture_of_a_typical_web_application"></a>
-->

<a id="ref-architecture_of_a_typical_web_application"></a>

<!-- English original
![Architecture of a typical web application with a user request hitting a load balancer before being routed to an application server.](assets/ssre_2501.png)
-->

![典型的 Web 应用程序的架构，用户请求在路由到应用程序服务器之前按下负载均衡器。](assets/ssre_2501.png)

<!-- English original
<em>Figure 25-1. Architecture of a typical web application with a user request hitting a load balancer before being routed to an application server.</em>
-->

<em>图 25-1　典型的 Web 应用程序的架构，用户请求在路由到应用程序服务器之前按下负载均衡器。</em>

<!-- English original
Load balancers are highly capable, specialized components in our architecture. Their ability to process requests quickly and serve orders of magnitude more traffic than their upstreams is a powerful trait. Unfortunately, any attempt at adding complex application logic is quickly shut down by the restrictive configuration languages shipped with load balancers. There are application-aware load balancers (e.g., Facebook’s Proxygen<sup><a id="ref-ch28ftnref2-marker"></a>[2](#ref-ch28ftnref2)</sup>) that are able to peer into the content of a request (e.g., read headers) and act on it, but you need to custom-build these. The goliaths of the industry (Facebook, Google, etc.) recognize the value that application-aware load balancers can bring and have taken to writing their own. For the rest of the industry that can’t spare a team of people, we’re left without them entirely.
-->

负载均衡器是我们架构中功能强大的专用组件。他们快速处理请求并提供比上游更多流量数量级的能力是一个强大的特性。不幸的是，任何添加复杂应用程序逻辑的尝试都会被负载均衡器附带的限制性配置语言快速关闭。有应用程序感知负载均衡器（例如，Facebook 的 ProxyGen<sup><a id="ref-ch28ftnref2-marker"></a>[2](#ref-ch28ftnref2)</sup>）能够查看请求的内容（例如，读取标头）并对其进行操作，但您需要自定义构建这些内容。业界的巨人（Facebook、Google 等）认识到应用程序感知负载均衡器可以为自己编写和使用的价值。对于不能放过一群人的行业的其他人，我们完全没有他们。

<!-- English original
A few companies in the industry have begun to realize that there doesn’t need to be this dichotomy between traditional load balancers or application-aware, custom-built load balancers that take a team to support. This middle ground can be filled by <em>scriptable load balancers</em>. With scriptable load balancers you can modify the request/response processing flow (e.g., by modifying outgoing headers) through a scripting language such as Lua. You can write extensions in a high-level language to add application-aware functionality on top of the load balancer’s existing features.
-->

业内的一些公司已经开始意识到，传统的负载均衡器或应用程序感知的定制负载均衡器之间不需要这种二分法，这需要团队来支持。这个中间点可以由 <em>可脚本负载均衡器填充</em>。使用可编写脚本的负载均衡器，您可以通过诸如 Lua 之类的脚本语言修改请求/响应处理流程（例如，通过修改传出标头）。您可以使用高级语言编写扩展，以在负载均衡器的现有功能之上添加应用程序感知功能。

<!-- English original
The market for scriptable load balancers is still young. There are currently two main scriptable load balancer projects: <a id="ref-idm45637750377576"></a><a id="ref-idm45637750377112"></a><a id="ref-idm45637750376392"></a>OpenResty and nginScript. OpenResty is an Nginx C module with an embedded LuaJIT, created by <a id="ref-idm45637750366920"></a>Yichun “agentzh” Zhang. A steady community<sup><a id="ref-ch28ftnref3-marker"></a>[3](#ref-ch28ftnref3)</sup> has grown around it, producing multiple libraries/modules; it’s been adopted by companies such as Cloudflare, Tumblr, and Shopify. Of the two, OpenResty has the largest community and powers upward of 10% of internet traffic.<sup><a id="ref-ch28ftnref4-marker"></a>[4](#ref-ch28ftnref4)</sup> Closely following is nginScript, Nginx Inc.’s implementation of a JavaScript scripting engine in Nginx.
-->

可编写脚本的负载均衡器的市场还很年轻。目前有两个主要的可脚本化负载均衡项目：<a id="ref-idm45637750377576"></a><a id="ref-idm45637750377112"></a><a id="ref-idm45637750376392"></a>OpenResty 和 NginScript。OpenResty 是一个嵌入式 Luajit 的 Nginx C 模块，由<a id="ref-idm45637750366920"></a>益春“agentzh” Zhang 创建。一个稳定的社区<sup><a id="ref-ch28ftnref3-marker"></a>[3](#ref-ch28ftnref3)</sup> 围绕它发展起来，产生了多个库/模块；它已被 Cloudflare、Tumblr 和 Shopify 等公司采用。在这两者中，OpenResty 拥有最大的社区，并拥有超过 10% 的互联网流量的权力。<sup><a id="ref-ch28ftnref4-marker"></a>[4](#ref-ch28ftnref4)</sup> 紧随其后的是 Nginx Inc.在 Nginx 中实现 JavaScript 脚本引擎的实现。

<!-- English original
<a id="ref-why_scriptable_load_balancersquestion_mar"></a>
-->

<a id="ref-why_scriptable_load_balancersquestion_mar"></a>

<!-- English original
### Why Scriptable Load Balancers?
-->

### 为什么是可编写脚本的负载均衡器？

<!-- English original
<a id="ref-idm45637750361656"></a>Scriptable load balancers have numerous advantages over custom-built and conventional load balancers.
-->

<a id="ref-idm45637750361656"></a>与定制和传统的负载均衡器相比，可编写脚本的负载均衡器具有许多优势。

<!-- English original
For starters, only a select number of organizations can spare the time and people necessary to build their own production-ready load balancer. More practically, few engineers have experience building a load balancer from scratch. Rather than spending time improving resiliency or performance, engineers will spend their time reinventing the wheel, building routing and request processing engines.
-->

对于初学者来说，只有部分组织可以节省时间和人员来构建自己的生产就绪负载均衡器。更实际的是，很少有工程师从头开始构建负载均衡器。工程师将花时间重新发明轮子、构建路线和请求处理引擎，而不是花时间提高弹性或性能。

<!-- English original
At the end of the day, the custom logic you add to the edge only makes up a fraction of what load balancers can do. Rebuilding that functionality is in no one’s best interest. Especially, when current capabilities are a moving target with constant improvements from the open source community.
-->

归根结底，您添加到边缘的自定义逻辑仅占负载均衡器可以执行的功能的一小部分。重建该功能不符合任何人的最大利益。特别是，当当前的能力是一个不断改进的目标，开源社区不断改进。

<!-- English original
Traditional load balancers don’t offer the same capabilities as scriptable load balancers. One drawback is that traditional load balancers ship with declarative configuration languages that make it difficult to express application logic. Sometimes, it’s even impossible to specify the desired behavior. Additionally, logic expressed through configuration is difficult to fully validate for correctness with tests. To compensate, many load balancers ship with a C-based plug-in system that allows developers to augment existing functionality through modules. These plug-in systems address many concerns, but they come with substantial, unnecessary downsides when compared to using an embedded scripting language. Without built-in memory safety, C is prone to memory faults (e.g., buffer overflow and segmentation faults), making it inherently unsafe. In contrast, a scripting language, such as Lua, can be sandboxed with strict runtime and memory guarantees. When writing a C module, developers can’t ignore lower-level details that aren’t immediately relevant to the logic at hand, a problem scripting languages don’t have.<a id="ref-idm45637750352312"></a>
-->

传统的负载均衡器不提供与可编写脚本的负载均衡器相同的功能。一个缺点是传统的负载均衡器配备了声明式配置语言，这使得难以表达应用逻辑。有时，甚至无法指定所需的行为。此外，通过配置表达的逻辑很难通过测试完全验证正确性。为了补偿，许多负载均衡器配备了一个基于 C 的插件系统，允许开发人员通过模块增强现有功能。这些插件系统解决了许多问题，但与使用嵌入式脚本语言相比，它们会带来大量不必要的缺点。如果没有内置的内存安全性，C 容易出现内存故障（例如，缓冲区溢出和分段故障），使其本质上不安全。相比之下，像 Lua 这样的脚本语言可以用严格的运行时和内存保证进行沙盒化。在编写 C 模块时，开发人员不能忽略与手头逻辑不直接相关的低级细节，这是一个问题脚本语言所没有的。<a id="ref-idm45637750352312"></a>

<!-- English original
<a id="ref-making_the_difficult_easy"></a>
-->

<a id="ref-making_the_difficult_easy"></a>

<!-- English original
## Making the Difficult Easy
-->

## 让困难变得容易

<!-- English original
<a id="ref-ch25.html3"></a>Load balancers act as gatekeepers to services, with every request passing through them. Their position in our web architecture enables powerful abstractions. This allows for solutions that aren’t typically available to SREs or infrastructure developers. For example, the ability to pause requests during deploys to avoid returning errors to customers or proxying requests to the correct data center is powerful for an SRE team, but difficult to achieve with existing frameworks and applications. Typical web frameworks such as Rails or Django are designed for serving traditional CRUD/REST requests. Although they can perform nontraditional operations, it comes at the cost of resiliency. The rest of this section will show how you can use scriptable load balancers to solve common infrastructure problems to great effect.
-->

<a id="ref-ch25.html3"></a>负载均衡器充当服务的守门人，每个请求都通过它们。它们在我们的 Web 架构中的位置支持强大的抽象。这允许 SRE 或基础设施开发人员通常无法使用的解决方案。例如，在部署期间暂停请求以避免向客户返回错误或将请求代理到正确的数据中心的能力对于 SRE 团队来说是强大的，但在现有框架和应用程序中很难实现。Rails 或 Django 等典型的 Web 框架是为传统的 CRUD/REST 请求而设计的。尽管他们可以执行非传统操作，但这是以弹性为代价的。本节的其余部分将展示如何使用可编写脚本的负载均衡器来解决常见的基础设施问题，从而产生很大的影响。

<!-- English original
<a id="ref-shard-aware_routing"></a>
-->

<a id="ref-shard-aware_routing"></a>

<!-- English original
### Shard-Aware Routing
-->

### 感知分片的路由

<!-- English original
<a id="ref-ch25.html4"></a>When applications grow sufficiently large, their data becomes too big to be stored on a single node. The solution is to break the data into manageable chunks, referred to as <em>shards</em>, and spread it out among multiple nodes and/or databases. Sometimes, this is done internally by the database, and all that’s required to scale is adding more nodes to the database cluster. For the majority of applications, the data has to be logically partitioned depending on data models and access patterns.<sup><a id="ref-ch28ftnref5-marker"></a>[5](#ref-ch28ftnref5)</sup>
-->

<a id="ref-ch25.html4"></a>当应用程序变得足够大时，它们的数据变得太大而无法存储在单个节点上。解决方案是将数据分解为可管理的块，称为<em>碎片</em>，并将其分散在多个节点和/或数据库中。有时，这是由数据库在内部完成的，扩展所需的只是向数据库集群添加更多节点。对于大多数应用程序，数据必须根据数据模型和访问模式进行逻辑分区。<sup><a id="ref-ch28ftnref5-marker"></a>[5](#ref-ch28ftnref5)</sup>

<!-- English original
After an application is sharded, there’s no guarantee that processes can access every shard. To render a response, therefore, you need to ensure that a request is routed to a process that can access the required data. How a particular request is routed becomes an important problem to solve. Let’s now look at some common ways that you can route requests to the correct shard and how you can use scriptable load balancers to solve this tricky problem.
-->

应用程序分片后，无法保证进程可以访问每个分片。因此，要发出响应，您需要确保将请求路由到可以访问所需数据的进程。如何路由特定请求成为一个需要解决的重要问题。现在让我们看看一些常见的方法，你可以将请求路由到正确的分片，以及如何使用可脚本化的负载均衡器来解决这个棘手的问题。

<!-- English original
<a id="ref-routing_requests_with_dns"></a>
-->

<a id="ref-routing_requests_with_dns"></a>

<!-- English original
#### Routing requests with DNS
-->

#### 使用 DNS 路由请求

<!-- English original
<a id="ref-idm45637750336776"></a><a id="ref-idm45637750344968"></a>For data models that can be sharded by domain name (e.g., multitenant applications), you can use DNS to route to the correct shard. Every shard is given a unique domain that resolves to a process which can serve requests for the shard, as shown in [Figure 25-2](#ref-right_parenthesis_client_requests_dns_add).
-->

<a id="ref-idm45637750336776"></a><a id="ref-idm45637750344968"></a>对于可以按域名分片的数据模型（例如，多租户应用程序），您可以使用 DNS 路由到正确的分片。每个分片都有一个唯一的域，可以解析为一个可以处理分片请求的进程，如[图 25-2](#ref-right_parenthesis_client_requests_dns_add) 所示。

<!-- English original
<a id="ref-right_parenthesis_client_requests_dns_add"></a>
-->

<a id="ref-right_parenthesis_client_requests_dns_add"></a>

<!-- English original
![1) Client requests DNS address of domain on a shard. 2) Client directs request to the IP returned by the DNS server to the location of the first shard. 3) Client requests DNS address of domain on a separate shard. 4) Client sends request to the corresponding DC.](assets/ssre_2502.png)
-->

![1) 客户端在分片上请求域的 DNS 地址。2) 客户端向 DNS 服务器返回的 IP 发送请求到第一个分片的位置。3) 客户端在单独的分片上请求域的 DNS 地址。4) 客户端向相应的 DC 发送请求。](assets/ssre_2502.png)

<!-- English original
<em>Figure 25-2. 1) Client requests DNS address of domain on a shard. 2) Client directs request to the IP returned by the DNS server to the location of the first shard. 3) Client requests DNS address of domain on a separate shard. 4) Client sends request to the corresponding DC.</em>
-->

<em>图 25-2　1) 客户端在分片上请求域的 DNS 地址。2) 客户端向 DNS 服务器返回的 IP 发送请求到第一个分片的位置。3) 客户端在单独的分片上请求域的 DNS 地址。4) 客户端向相应的 DC 发送请求。</em>

<!-- English original
The clear benefit of this method is its simplicity. Any application on the web is already using DNS. But, as we’re all too familiar, DNS comes with a whole host of problems. Convergence in changes to routing information can take unpredictably long times. Using DNS also limits what can be used to distinguish between shards (i.e., only a domain name).
-->

这种方法的明显好处是它的简单性。Web 上的任何应用程序都已在使用 DNS。但是，由于我们都太熟悉了，DNS 会带来一系列问题。对路由信息的变化的收敛可能需要不可预测的长时间。使用 DNS 还限制了可用于区分分片的内容（即仅域名）。

<!-- English original
<a id="ref-routing_queries_in_the_application"></a>
-->

<a id="ref-routing_queries_in_the_application"></a>

<!-- English original
#### Routing queries in the application
-->

#### 应用程序中的路由查询

<!-- English original
<a id="ref-idm45637750330936"></a>You can avoid the problem of ensuring that a request is routed to the correct process if every process can access all shards. As [Figure 25-3](#ref-for_every_requestcomma_the_app_server_con) shows us, the logic of connecting and communicating with the correct database then becomes a responsibility of the application.
-->

<a id="ref-idm45637750330936"></a>如果每个进程都可以访问所有分片，则可以避免确保请求路由到正确进程的问题。正如 [图 25-3](#ref-for_every_requestcomma_the_app_server_con) 所示，连接和与正确数据库通信的逻辑将成为应用程序的责任。

<!-- English original
<a id="ref-for_every_requestcomma_the_app_server_con"></a>
-->

<a id="ref-for_every_requestcomma_the_app_server_con"></a>

<!-- English original
![For every request, the app server connects to the necessary shard on the fly.](assets/ssre_2503.png)
-->

![对于每个请求，应用程序服务器会即时连接到必要的分片。](assets/ssre_2503.png)

<!-- English original
<em>Figure 25-3. For every request, the app server connects to the necessary shard on the fly.</em>
-->

<em>图 25-3　对于每个请求，应用程序服务器会即时连接到必要的分片。</em>

<!-- English original
This adds nontrivial amounts of complexity and compromises the scalability of an application. When an application outgrows a single data center, the latency entailed in connecting across data centers makes connecting to every shard an expensive decision in terms of performance. Even when the added latency isn’t a problem, the number of connections each database and application process must manage leads to its own sets of problems (e.g., max connection limits).
-->

这增加了非平凡的复杂性，并损害了应用程序的可扩展性。当应用程序超越单个数据中心时，跨数据中心连接所带来的延迟使得连接到每个分片在性能方面都是昂贵的决定。即使增加的延迟不是问题，每个数据库和应用程序必须管理的连接数量也会导致其自身的一系列问题（例如，最大连接限制）。

<!-- English original
<a id="ref-routing_requests_in_the_application"></a>
-->

<a id="ref-routing_requests_in_the_application"></a>

<!-- English original
#### Routing requests in the application
-->

#### 应用程序中的路由请求

<!-- English original
<a id="ref-idm45637750319736"></a>At the cost of added complexity, you can place shard routing logic in the application, as illustrated in [Figure 25-4](#ref-aright_parenthesis_client_sends_a_reques). <a id="ref-idm45637750324520"></a>When a request cannot be handled, the application proxies it to the correct shard. This is known as <em>backhauling a request</em>. Applications are now required to be able to backhaul traffic—potentially high volumes of it—to the correct process. Traditional web frameworks aren’t designed for proxying requests. To top it off, this sort of functionality isn’t easy to add.
-->

<a id="ref-idm45637750319736"></a>以增加复杂性为代价，您可以在应用程序中放置分片路由逻辑，如[图 25-4](#ref-aright_parenthesis_client_sends_a_reques) 所示。<a id="ref-idm45637750324520"></a>当请求无法处理时，应用程序将其代理到正确的分片。这被称为<em>回程请求</em>。现在需要应用程序能够将流量（可能是大量流量）回传到正确的过程。传统的 Web 框架不是为代理请求而设计的。最重要的是，这种功能并不容易添加。

<!-- English original
<a id="ref-aright_parenthesis_client_sends_a_reques"></a>
-->

<a id="ref-aright_parenthesis_client_sends_a_reques"></a>

<!-- English original
![Client sends a request for shard 1 to the closest data center. 2a) The app server connects to the local shard. 1b) Client sends a request for shard 2 to the closest data center. 2b) The app server in DC1 proxies the request to DC2, where step 1b is repeated locally.](assets/ssre_2504.png)
-->

![客户端向最近的数据中心发送对分片 1 的请求。2a) 应用服务器连接到本地分片。1b) 客户端向最近的数据中心发送对分片 2 的请求。2b) DC1 中的应用程序服务器将请求代理到 DC2，其中步骤 1b 在本地重复。](assets/ssre_2504.png)

<!-- English original
<em>Figure 25-4. 1a) Client sends a request for shard 1 to the closest data center. 1b) The app server connects to the local shard. 2a) Client sends a request for shard 2 to the closest data center. 2b) The app server in DC<sub>1</sub> proxies the request to DC<sub>2</sub>, where step 1b is repeated locally.</em>
-->

<em>图 25-4　1a) 客户端向最近的数据中心发送对分片 1 的请求。1b) 应用服务器连接到本地分片。2a) 客户端向最近的数据中心发送对分片 2 的请求。2b) DC<sub>1</sub> 中的应用程序服务器将请求代理到 DC<sub>2</sub>，其中本地重复步骤 1b。</em>

<!-- English original
<a id="ref-routing_requests_with_a_scriptable_load_b"></a>
-->

<a id="ref-routing_requests_with_a_scriptable_load_b"></a>

<!-- English original
#### Routing requests with a scriptable load balancer
-->

#### 使用可编写脚本的负载均衡器路由请求

<!-- English original
<a id="ref-idm45637750318104"></a><a id="ref-idm45637750314248"></a>Scriptable load balancers allow you to move all shard routing logic into the load balancing tier, enabling new routing possibilities and giving you the ability to completely abstract away the idea of sharding from applications. Processes are never made aware of requests they can’t serve, as depicted in [Figure 25-5](#ref-right_parenthesis_client_sends_a_request).
-->

<a id="ref-idm45637750318104"></a><a id="ref-idm45637750314248"></a>可编写脚本的负载均衡器允许您将所有分片路由逻辑移到负载均衡层中，从而实现新的路由可能性，并使您能够完全抽象出应用程序中的分片。如[图 25-5](#ref-right_parenthesis_client_sends_a_request) 中所述，流程永远不会被告知他们无法服务的请求。

<!-- English original
With full control of the request routing logic, you’re able to extract the desired shard from any combination of attributes or properties (e.g., Host, URI, and client IP). It’s even possible to query a database that gives insight about the shard to which a request belongs. With the other approaches to routing, the process directly affects how data models can be partitioned. For example, if you use DNS routing, data models without their own domain can’t be partitioned. Infrastructure concerns shouldn’t dictate the design of an application. Embedding routing logic in load balancers removes the leakiness of that abstraction.
-->

通过完全控制请求路由逻辑，您可以从属性或属性的任意组合（例如，主机、URI 和客户端 IP）中提取所需的分片。甚至可以查询数据库，以了解请求所属的分片。使用其他路由方法，该过程直接影响数据模型的分区方式。例如，如果您使用 DNS 路由，则无法对没有自己域的数据模型进行分区。基础设施问题不应决定应用程序的设计。在负载均衡器中嵌入路由逻辑消除了该抽象的泄漏。

<!-- English original
<a id="ref-right_parenthesis_client_sends_a_request"></a>
-->

<a id="ref-right_parenthesis_client_sends_a_request"></a>

<!-- English original
![Client sends a request for shard 1 to the closest data center. 2) The load balancer in DC1 proxies the request to the local shard. 3) Client sends a request for shard 2 to the closest data center. 4) The load balancer in DC1 proxies the request to DC2 where step 2 is repeated locally.](assets/ssre_2505.png)
-->

![客户端向最近的数据中心发送对分片 1 的请求。2) DC1 中的负载均衡器将请求代理到本地分片。3) 客户端向最近的数据中心发送对分片 2 的请求。4) DC1 中的负载均衡器将请求代理到 DC2，其中步骤 2 在本地重复。](assets/ssre_2505.png)

<!-- English original
<em>Figure 25-5. 1a) Client sends a request for shard 1 to the closest data center. 1b) The load balancer in DC<sub>1</sub> proxies the request to the local shard. 2a) Client sends a request for shard 2 to the closest data center. 2b) The load balancer in DC<sub>1</sub> proxies the request to DC<sub>2</sub> where step 2 is repeated locally.</em>
-->

<em>图 25-5　1a) 客户端向最近的数据中心发送对分片 1 的请求。1b) DC<sub>1</sub> 中的负载均衡器将请求代理到本地分片。2a) 客户端向最近的数据中心发送对分片 2 的请求。2b) DC<sub>1</sub> 中的负载均衡器将请求代理到 DC<sub>2</sub>，其中本地重复步骤 2。</em>

<!-- English original
Ideally, applications are minimally aware of their own sharding. With routing in the load balancer, an application is able to hold little to no awareness of its own sharding. By separating these concerns, you can reuse sharding logic among multiple applications. <a id="ref-idm45637750299688"></a>Google’s Slicer<sup><a id="ref-ch28ftnref6-marker"></a>[6](#ref-ch28ftnref6)</sup> is a prime example of this approach. Slicer is an autosharding service for applications. A core component is the transparency to upstream applications in how requests are routed to a particular shard through Google’s frontend load balancers and RPC proxy. The service is in production today, routing 7 million requests per second.<a id="ref-idm45637750303816"></a>
-->

理想情况下，应用程序很少意识到自己的分片。通过在负载均衡器中的路由，应用程序能够几乎不知道自己的分片。通过分离这些问题，您可以在多个应用程序之间重用分片逻辑。<a id="ref-idm45637750299688"></a>Google 的 Slicer<sup><a id="ref-ch28ftnref6-marker"></a>[6](#ref-ch28ftnref6)</sup> 是这种方法的主要例子。切片器是应用程序的自动分片服务。一个核心组件是上游应用程序的透明度，即通过 Google 的前端负载均衡器和 RPC 代理将请求路由到特定分片。该服务今天正在生产中，每秒路由 700 万个请求。<a id="ref-idm45637750303816"></a>

<!-- English original
<a id="ref-harnessing_potential"></a>
-->

<a id="ref-harnessing_potential"></a>

<!-- English original
### Harnessing Potential
-->

### 利用潜力

<!-- English original
<a id="ref-idm45637750305464"></a>The power in scriptable load balancers comes from the reuse of existing functionality. You don’t need to rewrite Transport Layer Security (TLS) negotiation or health checking when your load balancers already excel at these tasks. Oftentimes, internet specifications will even make room for modifications. HTTP caching is a good example of this. The RFC allows for custom Cache-Control header extensions that modify how and when a request is cached.<sup><a id="ref-ch28ftnref7-marker"></a>[7](#ref-ch28ftnref7)</sup> Instead of writing a new caching proxy for fine-grained cache key control (e.g., including specific cookies in the cache key), a simpler script running in the load balancer can reproduce the exact same functionality.
-->

<a id="ref-idm45637750305464"></a>可脚本化负载均衡器的强大功能来自于对现有功能的重用。当负载均衡器已经擅长这些任务时，您不需要重写传输层安全性 (TLS) 协商或健康检查。通常，互联网规范甚至会为修改腾出空间。HTTP 缓存就是一个很好的例子。RFC 允许自定义 Cache-Control 标头扩展来修改请求的缓存方式和时间。<sup><a id="ref-ch28ftnref7-marker"></a>[7](#ref-ch28ftnref7)</sup> 而不是为细粒度缓存键控（例如，在缓存键中包含特定的 cookie）编写新的缓存代理，在负载均衡器中运行的更简单的脚本可以重现完全相同的功能。

<!-- English original
Furthermore, load balancers specialize at routing and serving requests. An enormous amount of effort is invested in ensuring that they’re able to do this quickly, at high volume. With little effort, these same properties can be inherited by the modules added to scriptable load balancers. You can see this in Cloudflare’s Web Application Firewall (WAF)<sup><a id="ref-ch28ftnref8-marker"></a>[8](#ref-ch28ftnref8)</sup> and Shopify’s Sorting Hat (L7 routing layer),<sup><a id="ref-ch28ftnref9-marker"></a>[9](#ref-ch28ftnref9)</sup> which both measure performance in microseconds.
-->

此外，负载均衡器专门处理路由和服务请求。投入大量精力来确保他们能够以大批量的速度快速做到这一点。不费吹灰之力，这些相同的属性可以通过添加到可编写脚本的负载均衡器的模块继承。您可以在 Cloudflare 的 Web 应用程序防火墙 (WAF)<sup><a id="ref-ch28ftnref8-marker"></a>[8](#ref-ch28ftnref8)</sup> 和 Shopify 的排序帽 (L7 路由层)<sup><a id="ref-ch28ftnref9-marker"></a>[9](#ref-ch28ftnref9)</sup> 中看到这一点，它们都以微秒为单位测量性能。

<!-- English original
<a id="ref-case_study_intermission"></a>
-->

<a id="ref-case_study_intermission"></a>

<!-- English original
### Case Study: Intermission
-->

### 案例：Intermission

<!-- English original
<a id="ref-ch25.html5"></a><a id="ref-ch25.html6"></a>For most services, the ability to ship code into production quickly and easily is important. One component of being able to do that is zero-downtime deploys. As much as automation can lower the time it takes to perform disruptive maintenance, you can’t eliminate the downtime it takes entirely.
-->

<a id="ref-ch25.html5"></a><a id="ref-ch25.html6"></a>对于大多数服务，快速轻松地将代码运送到生产中的能力非常重要。能够做到这一点的一个组件是零停机时间部署。尽管自动化可以降低执行颠覆性维护所需的时间，但您无法完全消除所需的停机时间。

<!-- English original
You can use scriptable load balancers to solve zero-downtime deploys or maintenance by adding the ability to enable/disable <em>request pausing</em>. Take, for example, an application that errors on any request during maintenance, as demonstrated in [Figure 25-6](#ref-client_request_fails_because_the_upstream).
-->

您可以通过添加启用/禁用 <em>请求暂停</em> 的功能来使用可脚本化的负载均衡器来解决零停机部署或维护问题。例如，在维护期间对任何请求进行错误的应用程序，如 [图 25-6](#ref-client_request_fails_because_the_upstream) 中所说明的。

<!-- English original
<a id="ref-client_request_fails_because_the_upstream"></a>
-->

<a id="ref-client_request_fails_because_the_upstream"></a>

<!-- English original
![The client request fails because the upstream service was unavailable during the maintenance window.](assets/ssre_2506.png)
-->

![客户端请求失败，因为上游服务在维护窗口期间不可用。](assets/ssre_2506.png)

<!-- English original
<em>Figure 25-6. The client request fails because the upstream service was unavailable during the maintenance window.</em>
-->

<em>图 25-6　客户端请求失败，因为上游服务在维护窗口期间不可用。</em>

<!-- English original
Request pausing is when a proxy waits before forwarding the request to the desired upstream. A request can be paused for a specified amount of time or toggled by a flag stored in a datastore. When the proxy resumes, requests are forwarded to their original target, as shown in [Figure 25-7](#ref-when_the_client_request_hits_the_load_bal).
-->

请求暂停是指代理在将请求转发到所需的上游之前等待。一个请求可以暂停指定的时间量或被存储在数据存储中的标志切换。当代理恢复时，请求被转发到其原始目标，如 [图 25-7](#ref-when_the_client_request_hits_the_load_bal) 所示。

<!-- English original
<a id="ref-when_the_client_request_hits_the_load_bal"></a>
-->

<a id="ref-when_the_client_request_hits_the_load_bal"></a>

<!-- English original
![When the client request hits the load balancer, the load balancer waits until request pausing is disabled to forward it to the application.](assets/ssre_2507.png)
-->

![当客户端请求到达负载均衡器时，负载均衡器将等待，直到请求暂停被禁用以将其转发到应用程序。](assets/ssre_2507.png)

<!-- English original
<em>Figure 25-7. When the client request hits the load balancer, the load balancer waits until request pausing is disabled to forward it to the application.</em>
-->

<em>图 25-7　当客户端请求到达负载均衡器时，负载均衡器将等待，直到请求暂停被禁用以将其转发到应用程序。</em>

<!-- English original
Rather than failing a request, clients receive a slower response. Depending on the Service-Level Objectives (SLO), this can be the difference between staying within this month’s error budget or bursting through it. Scriptable load balancers can be programmatically instructed to start pausing requests for a service, track whether clients have disconnected, and slowly forward requests as the service comes online to avoid overloading upstream services<a id="ref-idm45637750275704"></a><a id="ref-idm45637750276792"></a>.<a id="ref-idm45637750273736"></a>
-->

客户端收到的响应速度较慢，而不是请求失败。根据服务等级目标 (SLO)，这可能是保持在本月错误预算内或突破它之间的区别。可编写脚本的负载均衡器可编程方式指示开始暂停服务请求，跟踪客户端是否已断开连接，并在服务联机时缓慢转发请求，以避免上游服务的超载<a id="ref-idm45637750275704"></a><a id="ref-idm45637750276792"></a>。<a id="ref-idm45637750273736"></a>

<!-- English original
<a id="ref-service-level_middleware"></a>
-->

<a id="ref-service-level_middleware"></a>

<!-- English original
## Service-Level Middleware
-->

## 服务级中间件

<!-- English original
<a id="ref-ch25.html7"></a><a id="ref-ch25.html8"></a>Eliminating toil is one of the core principles in SRE.<sup><a id="ref-ch28ftnref10-marker"></a>[10](#ref-ch28ftnref10)</sup> As organizations continue to adopt SRE best practices, more teams are moving to a product or service model to kick the ticket/ops cycle.
-->

<a id="ref-ch25.html7"></a><a id="ref-ch25.html8"></a>消除琐碎事务是 SRE 的核心原则之一。<sup><a id="ref-ch28ftnref10-marker"></a>[10](#ref-ch28ftnref10)</sup> 随着组织继续采用 SRE 最佳实践，越来越多的团队正在转向产品或服务模式来启动票证/操作周期。

<!-- English original
In the traditional ops model, engineers deploy and operate dependencies for each application. A traditional example of this would be a database. The ops teams would set up, and babysit, SQL servers for the applications they’re operating. With the product or service model, a dedicated team builds out an application-agnostic database as a service. This service is then exposed by an API/UI (e.g., what’s offered by cloud providers).
-->

在传统的 OPS 模型中，工程师为每个应用程序部署和操作依赖项。一个传统的例子是数据库。运营团队将为他们正在运行的应用程序设置和保姆 SQL 服务器。借助产品或服务模型，一个专门的团队构建了一个应用程序无关的数据库作为服务。然后，该服务由 API/UI 公开（例如，云提供商提供的内容）。

<!-- English original
Although a product–service model is substantially better than toil and “operating snowflakes,” it still pushes the burden of interoperating with a provisioning service to applications. In some cases, this can quickly lead to high overhead. Calling out to a service requires that an application be aware of its existence. Picture an identity service that every application uses in order to authenticate requests. Each application is forced to hold awareness of the identity service, which leads to an increased maintenance burden and the overhead of calling to an outside service. With scriptable load balancers, product/service models aren’t the only way SRE teams can eliminate toil.
-->

尽管产品服务模型比琐碎事务和“运行雪花”要好得多，但它仍然推动了与供应服务的交互操作的负担。在某些情况下，这会迅速导致高开销。呼叫服务需要应用程序知道其存在。描绘每个应用程序用于验证请求的身份服务。每个应用程序都被迫保持对身份服务的认识，这会导致维护负担的增加和呼叫外部服务的开销。使用可编写脚本的负载均衡器，产品/服务模型并不是 SRE 团队消除琐碎事务的唯一途径。

<!-- English original
<a id="ref-middleware_to_the_rescue"></a>
-->

<a id="ref-middleware_to_the_rescue"></a>

<!-- English original
### Middleware to the Rescue
-->

### 中间件救援

<!-- English original
Scriptable load balancers are typically the first component that touches a request. This makes them an ideal location for logic that affects multiple services. Rather than making RPC calls to outside services, applications can read headers added to the request before it was proxied. You can think of this model as middleware similar to those found in most web frameworks. A service-level middleware transparently operates on requests before they hit the upstream application. Product developers can free themselves of the overhead and complexity of calling to an outside service.
-->

可编写脚本的负载均衡器通常是触及请求的第一个组件。这使得它们成为影响多个服务的逻辑的理想位置。应用程序可以在代理之前读取添加到请求中的标头，而不是对外部服务进行 RPC 调用。您可以将此模型视为类似于大多数 Web 框架中的中间件。服务级中间件在请求到达上游应用程序之前透明地操作它们。产品开发人员可以摆脱调用外部服务的开销和复杂性。

<!-- English original
For certain problems, a middleware is a more natural solution.<sup><a id="ref-ch28ftnref11-marker"></a>[11](#ref-ch28ftnref11)</sup> Take, for example, the identity service mentioned earlier. Rather than calling out directly to the identity service, an application can assume any request that has a certain header that has already been authenticated. The header could contain the scope and access the client has. The identity middleware removes the latency and complexity overhead of calling to outside services from within upstream services.
-->

对于某些问题，中间件是更自然的解决方案。<sup><a id="ref-ch28ftnref11-marker"></a>[11](#ref-ch28ftnref11)</sup> 以前面提到的身份服务为例。应用程序可以假设任何具有已通过身份验证的标头的请求，而不是直接调用身份服务。标头可以包含客户端的范围和访问权限。身份中间件消除了从上游服务中调用外部服务的延迟和复杂性开销。

<!-- English original
<a id="ref-apis_of_service-level_middleware"></a>
-->

<a id="ref-apis_of_service-level_middleware"></a>

<!-- English original
### APIs of Service-Level Middleware
-->

### 服务级中间件的 API

<!-- English original
<a id="ref-idm45637750263864"></a><a id="ref-idm45637750258728"></a>All but the most trivial of middlewares require some application-specific configuration (e.g., specifying a different cache key on a particular page). The immediate go-to solution might be to hardcode this configuration in the middleware code base. But, over time, the hardcoded configuration will likely diverge from reality and lead to easily avoidable outages.
-->

<a id="ref-idm45637750263864"></a><a id="ref-idm45637750258728"></a>除了最简单的中间件之外，所有的中间件都需要一些特定于应用程序的配置（例如，在特定页面上指定不同的缓存键）。直接的解决方案可能是在中间件代码库中对此配置进行硬编码。但是，随着时间的推移，硬编码的配置可能会与现实背道而驰，并导致容易避免的中断。

<!-- English original
To prevent divergence, it’s important to establish clear APIs through which applications can constantly communicate to downstream middleware. You can use custom HTTP request and response headers as the communication bus over which configuration is communicated. For data that doesn’t fit into the request/response flow, you can use an out-of-band message bus to propagate state to all load balancers.
-->

为了防止分歧，重要的是建立清晰的 API，应用程序可以通过这些 API 不断与下游中间件进行通信。您可以使用自定义 HTTP 请求和响应头作为通信总线进行通信。对于不适合请求/响应流的数据，可以使用带外消息总线将状态传播到所有负载均衡器。

<!-- English original
<a id="ref-case_study_wafsolidusbot_mitigation"></a>
-->

<a id="ref-case_study_wafsolidusbot_mitigation"></a>

<!-- English original
### Case Study: WAF/Bot Mitigation
-->

### 案例：Web 应用防火墙与机器人流量防护

<!-- English original
<a id="ref-idm45637750248184"></a><a id="ref-idm45637750246600"></a><a id="ref-idm45637750254712"></a>It’s only a matter of time before a web service is targeted by a Distributed Denial-of-Service (DDoS) attack or exploited through automated bots.<sup><a id="ref-ch28ftnref12-marker"></a>[12](#ref-ch28ftnref12)</sup> DDoS attacks can cause nasty outages, with serious downtime. Automated bots beating out human customers often leads to unhappy customers. Rather than developing the same antibot or DDoS mitigation tooling in each application, you can use scriptable load balancers to build a layer of protection against these threats and use them on all web-exposed services.<sup><a id="ref-ch28ftnref13-marker"></a>[13](#ref-ch28ftnref13)</sup>
-->

<a id="ref-idm45637750248184"></a><a id="ref-idm45637750246600"></a><a id="ref-idm45637750254712"></a>Web 服务成为分布式拒绝服务 (DDoS) 攻击或通过自动化机器人利用的目标只是时间问题。<sup><a id="ref-ch28ftnref12-marker"></a>[12](#ref-ch28ftnref12)</sup> DDoS 攻击可能会导致严重的停机，并导致严重的停机时间。自动机器人击败人类客户通常会导致不满意的客户。您可以使用可编写脚本的负载均衡器来构建一层防护，并在所有 Web 公开服务上使用它们，而不是在每个应用程序中开发相同的 Antibot 或 DDoS 缓解工具。<sup><a id="ref-ch28ftnref13-marker"></a>[13](#ref-ch28ftnref13)</sup>

<!-- English original
Cloudflare has built a business providing such a layer with its web application firewall functionality. Any service behind its middleware gains the same benefits of protection against Open Web Application Security Project (OWASP) vulnerabilities, common DoS vectors, and zero-day exploits. When the danger or authenticity of a request is ambiguous, the middleware is able to redirect to a challenge-response test to validate that the request comes from a legitimate source.
-->

Cloudflare 已经建立了一个业务，为其提供了具有 Web 应用程序防火墙功能的层。其中间件背后的任何服务都可以获得针对开放式 Web 应用安全项目（OWASP）漏洞、常见 DOS 向量和零日漏洞利用的保护。当请求的危险或真实性不明确时，中间件能够重定向到挑战响应测试以验证该请求是否来自合法来源。

<!-- English original
Whereas previously protection against attacks below the application layer would require making a decision based on the scope of a single packet, scriptable load balancers allow you to make decisions after analyzing the entire transaction. Now you can optimize for user experience while keeping your services secure. The most important takeaway is that a WAF middleware, such as that offered by Cloudflare, allows for the concentration of work into a single service, from which benefits are reaped across multiple applications.<a id="ref-idm45637750241720"></a><a id="ref-idm45637750231560"></a>
-->

以前在应用层下防御攻击需要根据单个数据包的范围做出决定，而可编写脚本的负载均衡器允许您在分析整个交易后做出决策。现在，您可以在确保服务安全的同时优化用户体验。最重要的收获是 WAF 中间件（例如 Cloudflare 提供的中间件）允许将工作集中到单个服务中，从而在多个应用程序中获得优势。<a id="ref-idm45637750241720"></a><a id="ref-idm45637750231560"></a>

<!-- English original
<a id="ref-avoiding_disaster"></a>
-->

<a id="ref-avoiding_disaster"></a>

<!-- English original
## Avoiding Disaster
-->

## 避免灾难

<!-- English original
<a id="ref-ch25.html9"></a>When SLOs are defined, they’re often focused on the internal failures of a service. <a id="ref-idm45637750238296"></a>SLA inversion is the idea that in order to get an accurate SLO of a service, you must take into account all direct (e.g., database) and indirect (e.g., internet routing) components on which the service depends.<sup><a id="ref-ch28ftnref14-marker"></a>[14](#ref-ch28ftnref14)</sup> In many architectures, the load balancing tier is shared by multiple applications and services. Any resiliency compromises made in the load balancers affects the SLOs of <em>all</em> upstream applications. Given this reality, it’s paramount to focus on maintaining a high level of resiliency in scriptable load balancers.
-->

<a id="ref-ch25.html9"></a>定义 SLO 时，它们通常会关注服务的内部故障。<a id="ref-idm45637750238296"></a>SLA 反演的想法是，为了获得准确的服务 SLO，您必须考虑服务所依赖的所有直接（例如，数据库）和间接（例如，互联网路由）组件。<sup><a id="ref-ch28ftnref14-marker"></a>[14](#ref-ch28ftnref14)</sup> 在许多架构中，负载均衡层由多个应用程序和服务共享。在负载均衡器中做出的任何弹性妥协都会影响 <em>All</em> 上游应用程序的 SLO。鉴于这一现实，最重要的是专注于在可编写脚本的负载均衡器中保持高水平的弹性。

<!-- English original
With the numerous benefits offered by scriptable load balancers, it’s easy to overload load balancers with logic. The load balancers go from being a powerful solution for difficult problems to a hammer that’s looking for nails. As in all architectures, it’s important that logic placed into scriptable load balancers doesn’t add single points of failure or negatively affect availability. A particularly dangerous pitfall when you are using scriptable load balancers is mismanaging state. The rest of this chapter discusses how to best handle state on the edge.
-->

借助可脚本化的负载均衡器提供的众多优势，可以轻松地使用逻辑过载负载均衡器。负载均衡器从一个强大的解决方案到寻找钉子的锤子。与所有体系结构一样，放置在可编写脚本的负载均衡器中的逻辑不会增加单点故障或对可用性产生负面影响，这一点很重要。当您使用可编写脚本的负载均衡器时，一个特别危险的陷阱是管理不善的状态。本章的其余部分讨论如何最好地处理边缘状态。

<!-- English original
<a id="ref-getting_clever_with_state"></a>
-->

<a id="ref-getting_clever_with_state"></a>

<!-- English original
### Getting Clever with State
-->

### 巧用状态信息

<!-- English original
<a id="ref-idm45637750227832"></a>Through the previous examples, we’ve seen how powerful scriptable load balancers can be. Although past examples have focused on individual requests, in reality, when clients interact with our services, it’s typically through a series of requests that we often refer to as a session (e.g., a customer browses a shop, adds items to their cart, and then goes to checkout).
-->

<a id="ref-idm45637750227832"></a>通过前面的示例，我们已经看到了可脚本化的负载均衡器的强大功能。尽管过去的示例集中在单个请求上，实际上，当客户与我们的服务交互时，通常是通过我们经常称为会话的一系列请求（例如，客户浏览商店，将商品添加到他们的购物车中，然后去结帐）。

<!-- English original
To be able to properly reason about a request, it’s important to know the context in which it’s being made. A single request to a slow-loading page can be business as usual, while a hundred in quick succession is a DoS attack. Storing state allows you to distinguish between these two events. If the way state is stored and accessed isn’t cautiously reasoned about, it can quickly lead to compromising the availability of our edge tier by adding a single point of failure or drastically increasing complexity.
-->

为了能够正确推理一个请求，重要的是要知道发出它的上下文。对缓慢加载页面的单个请求可以像往常一样正常工作，而一百个快速连续的请求是 DoS 攻击。存储状态允许您区分这两个事件。如果没有谨慎地说明存储和访问状态的方式，它可能会通过添加单个故障点或急剧增加的复杂性来快速降低我们的边缘层的可用性。

<!-- English original
Depending on which load balancers share the same database, the state stored represents a different snapshot of the world. If each load balancer were to talk to the same database on every request and the database offered consistent guarantees, we’d have a perfect understanding of the world. Depending on the number of processes, nodes, and data centers, such a setup would have impractical overhead and latency costs. Instead, it’s important to modify how you approach certain problems that require consistent, global views of the world.
-->

根据哪些负载均衡器共享相同的数据库，存储的状态代表了世界的不同快照。如果每个负载均衡器在每个请求上都与相同的数据库交谈，并且数据库提供了一致的保证，我们将对世界有一个完美的了解。根据流程、节点和数据中心的数量，这样的设置将具有不切实际的开销和延迟成本。相反，重要的是要修改您处理某些需要一致的全球观点的问题的方式。

<!-- English original
<a id="ref-idm45637750225224"></a>Let’s take a throttling mechanism as an example. As [Figure 25-8](#ref-each_request_is_registered_in_a_database) illustrates, the throttle passes requests up to a certain limit for a given amount of time and blocks all subsequent requests until the next block of time. This sort of throttle typically requires having a single, consistent source of truth shared between all potential throttling points.
-->

<a id="ref-idm45637750225224"></a>让我们以节流机制为例。如[图 25-8](#ref-each_request_is_registered_in_a_database)所示，在给定的时间量内，节流将请求传递到一定限制，并阻止所有后续请求直到下一个时间块。这种油门通常需要在所有潜在的节流点之间共享一个单一的、一致的真相来源。

<!-- English original
<a id="ref-each_request_is_registered_in_a_database"></a>
-->

<a id="ref-each_request_is_registered_in_a_database"></a>

<!-- English original
![Each request is registered in a database shared by both load balancers.](assets/ssre_2508.png)
-->

![每个请求都在两个负载均衡器共享的数据库中注册。](assets/ssre_2508.png)

<!-- English original
<em>Figure 25-8. Each request is registered in a database shared by both load balancers.</em>
-->

<em>图 25-8　每个请求都在两个负载均衡器共享的数据库中注册。</em>

<!-- English original
An alternative to storing a counter in a shared data store would be to store the counter on each load balancer, as depicted in [Figure 25-9](#ref-requests_are_only_registered_on_the_load), but divide the maximum throttle size by the number of load balancers receiving requests. If a single load balancer reaches the limit, all other load balancers are likely to have reached the same limit as well. What we lose in precision, we gain in resiliency.
-->

将计数器存储在共享数据存储中的替代方法是将计数器存储在每个负载均衡器上，如 [图 25-9](#ref-requests_are_only_registered_on_the_load) 所示，但将最大油门大小除以接收请求的负载均衡器数量。如果单个负载均衡器达到极限，所有其他负载均衡器也可能达到相同的限制。我们失去的精度，我们获得了弹性。

<!-- English original
<a id="ref-requests_are_only_registered_on_the_load"></a>
-->

<a id="ref-requests_are_only_registered_on_the_load"></a>

<!-- English original
![Requests are only registered on the load balancer accepting the request.](assets/ssre_2509.png)
-->

![请求仅在负载均衡器上注册，以接受请求。](assets/ssre_2509.png)

<!-- English original
<em>Figure 25-9. Requests are only registered on the load balancer accepting the request.</em>
-->

<em>图 25-9　请求仅在负载均衡器上注册，以接受请求。</em>

<!-- English original
<a id="ref-case_study_checkout_queue"></a>
-->

<a id="ref-case_study_checkout_queue"></a>

<!-- English original
### Case Study: Checkout Queue
-->

### 案例研究：结账队列

<!-- English original
<a id="ref-ch25.html10"></a><a id="ref-ch25.html11"></a><a id="ref-ch25.html12"></a><a id="ref-ch25.html13"></a>Online shopping websites will have checkout queues, similar to a brick-and-mortar store, as a form of back pressure to ensure the service doesn’t fail during high-write traffic events (e.g., a sale). Shopify has had to implement such a checkout queue to handle large flash sales brought on by high-profile merchants. The instinctive approach is to store a queue in a database that can be accessed by all load balancers. The queue would store the order of customers attempting to check out with a cart. Unfortunately, this queue database adds another potential source of failure and increases complexity.
-->

<a id="ref-ch25.html10"></a><a id="ref-ch25.html11"></a><a id="ref-ch25.html12"></a><a id="ref-ch25.html13"></a>在线购物网站将有类似于实体店的结账队列，作为一种背压，以确保服务在高写流量事件（例如，销售）期间不会失败。Shopify 不得不实施这样的结账队列来处理知名商家带来的大型闪购。本能的方法是将队列存储在所有负载均衡器可以访问的数据库中。队列将存储尝试使用购物车退房的客户的订单。不幸的是，这个队列数据库增加了另一个潜在的故障来源并增加了复杂性。

<!-- English original
Instead of storing the queue of customers in a database shared between multiple load balancing nodes, Shopify implemented a prioritized throttle that behaved similarly to a queue. This was done without any shared database, only a checkout queue entry timestamp, paired with some session state, stored in each customer’s browser through signed cookies.
-->

Shopify 没有将客户队列存储在多个负载均衡节点之间共享的数据库中，而是实现了与队列相似的优先级节流。这是在没有任何共享数据库的情况下完成的，只有一个结账队列条目时间戳，与某个会话状态配对，通过签名的 cookies 存储在每个客户的浏览器中。

<!-- English original
Each load balancer has a throttle, similar to what we described earlier, deciding whether there’s enough capacity for a customer to check out. Customers are assigned a checkout entry timestamp when they first attempt to proceed to checkout. If the service is overloaded, customers poll in the background on a queue page. [Figure 25-10](#ref-request_flow_of_a_customer_attempting_to) illustrates the flow of a customer going through a throttled checkout process.
-->

每个负载均衡器都有一个油门，类似于我们之前描述的，决定是否有足够的容量供客户检查。当客户首次尝试进行结帐时，会为客户分配一个结帐条目时间戳。如果服务超载，客户会在队列页面的后台轮询。[图 25-10](#ref-request_flow_of_a_customer_attempting_to) 说明了客户通过节流检查流程的流程。

<!-- English original
<a id="ref-request_flow_of_a_customer_attempting_to"></a>
-->

<a id="ref-request_flow_of_a_customer_attempting_to"></a>

<!-- English original
![Request flow of a customer attempting to check out, being throttled, and then eventually making it through the queue.](assets/ssre_2510.png)
-->

![请求客户流，试图退房，被限制，然后最终通过队列。](assets/ssre_2510.png)

<!-- English original
<em>Figure 25-10. Request flow of a customer attempting to checkout, being throttled, and then eventually making it through the queue.</em>
-->

<em>图 25-10　请求客户流，尝试结帐，被限制，然后最终通过队列。</em>

<!-- English original
With each poll, individual load balancers modify their view of how long the queue is. They do this by updating the internal node timestamp that decides whether a customer is allowed to attempt to pass the throttle to checkout. The node timestamps are modified with a Proportional-Integral-Derivative (PID) controller that aims to maximize the number of requests passed to the throttle without exceeding its limit. With slight shifts in thinking of how and which state to store, suitable solutions for scriptable load balancers with better resiliency present themselves<a id="ref-idm45637750204600"></a><a id="ref-idm45637750195464"></a><a id="ref-idm45637750193384"></a><a id="ref-idm45637750192024"></a>.<a id="ref-idm45637750190600"></a>
-->

每次轮询时，单独的负载均衡器都会修改队列的长度。他们通过更新内部节点时间戳来实现此目的，该时间戳决定是否允许客户尝试将油门传递给结帐。节点时间戳使用比例积分衍生 (PID) 控制器进行修改，该控制器旨在最大限度地最大限度地传递给节流门的请求数量，而不会超过其限制。随着对如何以及如何存储状态的思考发生了轻微的变化，适合具有更好弹性的可脚本化负载均衡器的解决方案出现了<a id="ref-idm45637750204600"></a><a id="ref-idm45637750195464"></a><a id="ref-idm45637750193384"></a><a id="ref-idm45637750192024"></a>。<a id="ref-idm45637750190600"></a>

<!-- English original
<a id="ref-looking_to_the_future_and_further_reading"></a>
-->

<a id="ref-looking_to_the_future_and_further_reading"></a>

<!-- English original
## Looking to the Future and Further Reading
-->

## 展望未来和进一步阅读

<!-- English original
<a id="ref-idm45637750200200"></a>As with all new technology, scriptable load balancers aren’t perfect. Adding logic to the load balancing tier is a double-edged sword. Without effort and focus on resiliency, the consequences could be disastrous, lowering the availability of the applications we support. A byproduct of being new is that there isn’t a clear consensus on best practices.
-->

<a id="ref-idm45637750200200"></a>与所有新技术一样，可编写脚本的负载均衡器并不完美。将逻辑添加到负载均衡层是一把双刃剑。没有努力和专注于弹性，后果可能是灾难性的，降低了我们支持的应用程序的可用性。新的副产品是对最佳实践没有明确的共识。

<!-- English original
Despite speed bumps, the ability for scriptable load balancers to improve resiliency and performance can’t be argued. There’s a real opportunity for scriptable load balancers to be a watershed moment and become a common tool in every SRE’s toolbelt. I hope this chapter convinces you to give them a try.<a id="ref-idm45637750183544"></a><a id="ref-idm45637750189032"></a>
-->

尽管存在减速带，但可脚本化负载均衡器提高弹性和性能的能力是无可争辩的。可编写脚本的负载均衡器有一个真正的机会，可以成为每个 SRE 工具带中的常用工具。我希望这一章能说服你试一试。<a id="ref-idm45637750183544"></a><a id="ref-idm45637750189032"></a>

<!-- English original
If you enjoyed the examples in this chapter, I encourage you to learn more about them. Scott Francis’s talk at NginxConf, “Building an HTTP request router with NGINX and Lua,” goes into detail about building a shard routing layer in Nginx with OpenResty. John Graham-Cumming as well as Marek Majkowski have spoken numerous times on how Cloudflare implements its WAF systems with scriptable load balancers.<sup><a id="ref-ch28ftnref15-marker"></a>[15](#ref-ch28ftnref15)</sup><sup>,</sup><sup><a id="ref-ch28ftnref16-marker"></a>[16](#ref-ch28ftnref16)</sup> Intermission, the request pauser example, was inspired by a project by the same name built by Basecamp.<sup><a id="ref-ch28ftnref17-marker"></a>[17](#ref-ch28ftnref17)</sup> Finally, I’ve written more in-depth about how the checkout queue throttling mechanism works in “Surviving Flashes of High-Write Traffic Using Scriptable Load Balancers.”<sup><a id="ref-ch28ftnref18-marker"></a>[18](#ref-ch28ftnref18)</sup>
-->

如果您喜欢本章中的示例，我鼓励您更多地了解它们。Scott Francis 在 NginxConf 上的演讲，“使用 Nginx 和 Lua 构建 HTTP 请求路由器”，详细介绍了在 Nginx 中使用 OpenResty 构建分片路由层。John Graham-Cumming 和 Marek Majkowski 多次谈到 Cloudflare 如何使用可编写脚本的负载均衡器实现其 WAF 系统。<sup><a id="ref-ch28ftnref15-marker"></a>[15](#ref-ch28ftnref15)</sup><sup>,</sup><sup><a id="ref-ch28ftnref16-marker"></a>[16](#ref-ch28ftnref16)</sup> 中场休息，请求暂停器示例，灵感来自 Basecamp 构建的同名项目。<sup><a id="ref-ch28ftnref17-marker"></a>[17](#ref-ch28ftnref17)</sup> 最后，我更深入地写了关于结账队列限制机制如何在“使用可编写脚本的负载均衡器的高写入流量的生存闪存”中的工作方式。<sup><a id="ref-ch28ftnref18-marker"></a>[18](#ref-ch28ftnref18)</sup>

<!-- English original
For more general resources on load balancers, you can’t go wrong with Vivek Panyam’s “Scaling a Web Service: Load Balancing,”<sup><a id="ref-ch28ftnref19-marker"></a>[19](#ref-ch28ftnref19)</sup> Matt Klein’s “Introduction to Modern Network Load Balancing and Proxying,”<sup><a id="ref-ch28ftnref20-marker"></a>[20](#ref-ch28ftnref20)</sup> and the “Application Architectures” chapter in <em>Practice of Cloud System Administration: DevOps and SRE Practices for Web Services</em>.<sup><a id="ref-ch28ftnref21-marker"></a>[21](#ref-ch28ftnref21)</sup>
-->

有关负载均衡器的更多一般资源，Vivek Panyam 的“扩展 Web 服务：负载均衡”不会出错，<sup><a id="ref-ch28ftnref19-marker"></a>[19](#ref-ch28ftnref19)</sup> Matt Klein 的“现代网络负载均衡和代理介绍”<sup><a id="ref-ch28ftnref20-marker"></a>[20](#ref-ch28ftnref20)</sup> 和“应用程序” 架构”<em>云系统管理实践一章：Web 服务的 DevOps 和 SRE 实践</em>。<sup><a id="ref-ch28ftnref21-marker"></a>[21](#ref-ch28ftnref21)</sup>

<!-- English original
<a id="ref-idm45637750202664"></a>
-->

<a id="ref-idm45637750202664"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Emil Stolarsky is an infrastructure engineer with a passion for load balancers, performance, and DNS tooling. When he’s not analyzing flame graphs, you can find him listening to Flume and fighting his fear of heights in a nearby rock climbing gym.
-->

Emil Stolarsky 是一位对负载均衡器、性能和 DNS 工具充满热情的基础设施工程师。当他不分析火焰图表时，您会发现他在附近的攀岩健身房听 Flume 并与他的恐高症作斗争。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch28ftnref1"></a><sup>[1](#ref-ch28ftnref1-marker)</sup> Limoncelli, Thomas A., Strata R. Chalup, and Christina J. Hogan. (2014). “Application Architectures.” In <em>Practice of Cloud System Administration: DevOps and SRE Practices for Web Services</em>. Boston: Addison-Wesley Professional.
-->

<a id="ref-ch28ftnref1"></a><sup>[1](#ref-ch28ftnref1-marker)</sup> Limoncelli、Thomas A.、Strata R. Chalup 和 Christina J. Hogan。（2014）。“应用架构”。在 <em>云系统管理实践：Web 服务的 DevOps 和 SRE 实践中</em>。波士顿：艾迪生-韦斯利专业人士。

<!-- English original
<a id="ref-ch28ftnref2"></a><sup>[2](#ref-ch28ftnref2-marker)</sup> Shuff, Patrick. (2015). [“Building a Billion User Load Balancer.”](https://www.usenix.org/conference/srecon15europe/program/presentation/shuff) Talk at SREcon15 EU.
-->

<a id="ref-ch28ftnref2"></a><sup>[2](#ref-ch28ftnref2-marker)</sup> 舒夫，Patrick。（2015）。[“构建十亿用户负载均衡器。”](https://www.usenix.org/conference/srecon15europe/program/presentation/shuff) SRECON15 EU 的谈话。

<!-- English original
<a id="ref-ch28ftnref3"></a><sup>[3](#ref-ch28ftnref3-marker)</sup> Netcraft. (2016). “September 2016 Web Server Survey.”
-->

<a id="ref-ch28ftnref3"></a><sup>[3](#ref-ch28ftnref3-marker)</sup> 网络。（2016）。“2016 年 9 月 Web 服务器调查。”

<!-- English original
<a id="ref-ch28ftnref4"></a><sup>[4](#ref-ch28ftnref4-marker)</sup> Roberts, John. (2016). “Control Your Traffic at the Edge with Cloudflare.” <em>https://blog.cloudflare.com/cloudflare-traffic/</em>.
-->

<a id="ref-ch28ftnref4"></a><sup>[4](#ref-ch28ftnref4-marker)</sup> 罗伯茨，John。（2016）。“使用 Cloudflare 控制您的边缘流量。” <em>https://blog.cloudflare.com/cloudflare-traffic/</em>。

<!-- English original
<a id="ref-ch28ftnref5"></a><sup>[5](#ref-ch28ftnref5-marker)</sup> Matsudaira, Kate. (2012). “Scalable Web Architecture and Distributed Systems.” In <em>The Architecture of Open Source Applications Volume II: Structure, Scale, and a Few More Fearless Hacks</em>. Ed. Amy Brown and Greg Wilson. (CC BY 3.0.)
-->

<a id="ref-ch28ftnref5"></a><sup>[5](#ref-ch28ftnref5-marker)</sup> 松平，凯特。（2012）。“可扩展的 Web 架构和分布式系统。” 在<em>开源应用程序第二卷的体系结构：结构、规模和其他一些无所畏惧的黑客</em>。埃德。Amy Brown 和 Greg Wilson。（CC 3.0。）

<!-- English original
<a id="ref-ch28ftnref6"></a><sup>[6](#ref-ch28ftnref6-marker)</sup> Adya, Atul, et al. (2016). “Slicer: Auto-sharding for Datacenter Applications.” In <em>Proceedings of the USENIX Conference on Operating Systems Design and Implementation</em>. <em>https://www.usenix.org/system/files/conference/osdi16/osdi16-adya.pdf</em>.
-->

<a id="ref-ch28ftnref6"></a><sup>[6](#ref-ch28ftnref6-marker)</sup> Adya、Atul 等人。（2016）。“切割器：数据中心应用程序的自动分片”。在 <em>USENIX 操作系统设计和实施会议的论文集</em>。<em>https://www.usenix.org/system/files/conference/osdi16/osdi16-adya.pdf</em>。

<!-- English original
<a id="ref-ch28ftnref7"></a><sup>[7](#ref-ch28ftnref7-marker)</sup> Fielding, R., M. Nottingham, et al. (2014). [“Hypertext Transfer Protocol (HTTP/1.1): Caching”](https://tools.ietf.org/html/rfc7234). IETF Standards Track RFC.
-->

<a id="ref-ch28ftnref7"></a><sup>[7](#ref-ch28ftnref7-marker)</sup> 菲尔丁，R.，M.诺丁汉等人。（2014）。[“超文本传输协议（HTTP/1.1）：缓存”](https://tools.ietf.org/html/rfc7234)。IETF 标准跟踪 RFC。

<!-- English original
<a id="ref-ch28ftnref8"></a><sup>[8](#ref-ch28ftnref8-marker)</sup> Graham, John. (2014). [“Building a Low-Latency WAF Inside NGINX Using Lua.”](https://www.youtube.com/watch?v=nlt4XKhucS4) Talk at NginxConf.
-->

<a id="ref-ch28ftnref8"></a><sup>[8](#ref-ch28ftnref8-marker)</sup> 格雷厄姆，John。（2014）。[“使用 Lua 在 Nginx 中构建低延迟 WAF。”](https://www.youtube.com/watch?v=nlt4XKhucS4) 在 nginxconf 上进行对话。

<!-- English original
<a id="ref-ch28ftnref9"></a><sup>[9](#ref-ch28ftnref9-marker)</sup> Francis, Scott. (2015). [“Building an HTTP Request Router with NGINX and Lua.”](https://www.youtube.com/watch?v=Cw6Ci9AF23k) Talk at NginxConf.
-->

<a id="ref-ch28ftnref9"></a><sup>[9](#ref-ch28ftnref9-marker)</sup> 弗朗西斯，Scott。（2015）。[“使用 Nginx 和 Lua 构建 HTTP 请求路由器。”](https://www.youtube.com/watch?v=Cw6Ci9AF23k) 在 nginxconf 上进行对话。

<!-- English original
<a id="ref-ch28ftnref10"></a><sup>[10](#ref-ch28ftnref10-marker)</sup> Beyer, Betsy, et al., eds. (2016). [“Part II. Principles.”](https://landing.google.com/sre/book/chapters/part2.html) In <em>Site Reliability Engineering</em> (O’Reilly).
-->

<a id="ref-ch28ftnref10"></a><sup>[10](#ref-ch28ftnref10-marker)</sup> Beyer、Betsy 等人，编辑。（2016）。[“第二部分。原则。”](https://landing.google.com/sre/book/chapters/part2.html) 在 <em>SRE</em> (O'Reilly) 中。

<!-- English original
<a id="ref-ch28ftnref11"></a><sup>[11](#ref-ch28ftnref11-marker)</sup> Agababov, Victor, et al. (2015). [“Flywheel: Google’s Data Compression Proxy for the Mobile Web”](https://www.usenix.org/system/files/conference/nsdi15/nsdi15-paper-agababov.pdf). In <em>Proceedings of the USENIX Symposium on Networked Systems Design and Implementation</em>.
-->

<a id="ref-ch28ftnref11"></a><sup>[11](#ref-ch28ftnref11-marker)</sup> 阿加巴博夫、维克多等人。（2015）。[“飞轮：Google 的移动网络数据压缩代理”](https://www.usenix.org/system/files/conference/nsdi15/nsdi15-paper-agababov.pdf)。在 <em>USENIX 网络系统设计和实施研讨会论文集</em> 中。

<!-- English original
<a id="ref-ch28ftnref12"></a><sup>[12](#ref-ch28ftnref12-marker)</sup> Kandula, Srikanth, et al. (2005). [“Botz-4-Sale: Surviving Organized DDoS Attacks That Mimic Flash Crowds”](https://www.usenix.org/legacy/publications/library/proceedings/nsdi05/tech/kandula/kandula.pdf). In <em>Proceedings of the USENIX Symposium on Networked Systems Design and Implementation</em>.
-->

<a id="ref-ch28ftnref12"></a><sup>[12](#ref-ch28ftnref12-marker)</sup> 坎杜拉、斯里坎特等。（2005）。[“Botz-4-Sale：幸存的有组织的 DDoS 攻击模仿闪光人群”](https://www.usenix.org/legacy/publications/library/proceedings/nsdi05/tech/kandula/kandula.pdf)。在 <em>USENIX 网络系统设计和实施研讨会论文集</em> 中。

<!-- English original
<a id="ref-ch28ftnref13"></a><sup>[13](#ref-ch28ftnref13-marker)</sup> Majkowski, Marek. (2016). “Building a DDoS Mitigation Pipeline.” Talk at Enigma.
-->

<a id="ref-ch28ftnref13"></a><sup>[13](#ref-ch28ftnref13-marker)</sup> 马杰科夫斯基，马雷克。（2016）。“构建 DDoS 缓解管道。” 在谜语中交谈。

<!-- English original
<a id="ref-ch28ftnref14"></a><sup>[14](#ref-ch28ftnref14-marker)</sup> Nygard, Michael T. (2007). “SLA Inversion.” In <em>Release It! Design and Deploy Production-Ready Software</em> (O’Reilly).
-->

<a id="ref-ch28ftnref14"></a><sup>[14](#ref-ch28ftnref14-marker)</sup> 尼加德，迈克尔 T. (2007)。“SLA 反转。” 在 <em>中发布它！设计和部署生产就绪软件</em>（O'Reilly）。

<!-- English original
<a id="ref-ch28ftnref15"></a><sup>[15](#ref-ch28ftnref15-marker)</sup> Graham, John. (2014). [“Building a low-latency WAF inside NGINX using Lua”](https://www.youtube.com/watch?v=nlt4XKhucS4). Talk at NginxConf.
-->

<a id="ref-ch28ftnref15"></a><sup>[15](#ref-ch28ftnref15-marker)</sup> 格雷厄姆，John。（2014）。[“使用 Lua 在 Nginx 中构建低延迟 WAF”](https://www.youtube.com/watch?v=nlt4XKhucS4)。在 nginxconf 上谈话。

<!-- English original
<a id="ref-ch28ftnref16"></a><sup>[16](#ref-ch28ftnref16-marker)</sup> Majkowski, Marek. (2016). [“Building a DDoS Mitigation Pipeline”](https://www.usenix.org/node/193951). Talk at Enigma.
-->

<a id="ref-ch28ftnref16"></a><sup>[16](#ref-ch28ftnref16-marker)</sup> 马杰科夫斯基，马雷克。（2016）。[“构建 DDoS 缓解管道”](https://www.usenix.org/node/193951)。在谜语中交谈。

<!-- English original
<a id="ref-ch28ftnref17"></a><sup>[17](#ref-ch28ftnref17-marker)</sup> Intermission.
-->

<a id="ref-ch28ftnref17"></a><sup>[17](#ref-ch28ftnref17-marker)</sup> 中场休息。

<!-- English original
<a id="ref-ch28ftnref18"></a><sup>[18](#ref-ch28ftnref18-marker)</sup> Stolarsky, Emil. (2017). [“Surviving Flashes of High-Write Traffic Using Scriptable Load Balancers Part II”](https://shopifyengineering.myshopify.com/blogs/engineering/surviving-flashes-of-high-write-traffic-using-scriptable-load-balancers-part-ii). Blog post.
-->

<a id="ref-ch28ftnref18"></a><sup>[18](#ref-ch28ftnref18-marker)</sup> 斯托拉斯基，埃米尔。（2017）。[“使用可脚本化负载均衡器第二部分的高写入流量的闪存”](https://shopifyengineering.myshopify.com/blogs/engineering/surviving-flashes-of-high-write-traffic-using-scriptable-load-balancers-part-ii)。博文。

<!-- English original
<a id="ref-ch28ftnref19"></a><sup>[19](#ref-ch28ftnref19-marker)</sup> Panyam, Vivek. (2017). [“Scaling a Web Service: Load Balancing”](https://blog.vivekpanyam.com/scaling-a-web-service-load-balancing/).
-->

<a id="ref-ch28ftnref19"></a><sup>[19](#ref-ch28ftnref19-marker)</sup> 帕亚姆，维维克。（2017）。[“扩展 Web 服务：负载均衡”](https://blog.vivekpanyam.com/scaling-a-web-service-load-balancing/)。

<!-- English original
<a id="ref-ch28ftnref20"></a><sup>[20](#ref-ch28ftnref20-marker)</sup> Klein, Matt. (2017). [“Introduction to Modern Network Load Balancing and Proxying.”](https://blog.envoyproxy.io/introduction-to-modern-network-load-balancing-and-proxying-a57f6ff80236)
-->

<a id="ref-ch28ftnref20"></a><sup>[20](#ref-ch28ftnref20-marker)</sup> 克莱因，马特。（2017）。[“现代网络负载均衡和代理的简介”。](https://blog.envoyproxy.io/introduction-to-modern-network-load-balancing-and-proxying-a57f6ff80236)

<!-- English original
<a id="ref-ch28ftnref21"></a><sup>[21](#ref-ch28ftnref21-marker)</sup> Limoncelli, Thomas A., et al. (2014). “Application Architectures.” In <em>Practice of Cloud System Administration: DevOps and SRE Practices for Web Services</em>. Boston: Addison-Wesley Professional.
-->

<a id="ref-ch28ftnref21"></a><sup>[21](#ref-ch28ftnref21-marker)</sup> 利蒙切利、托马斯 A. 等人。（2014）。“应用架构”。在 <em>云系统管理实践：Web 服务的 DevOps 和 SRE 实践中</em>。波士顿：艾迪生-韦斯利专业人士。
