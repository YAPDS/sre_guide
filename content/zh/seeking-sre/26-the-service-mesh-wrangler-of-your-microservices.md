{
  "title": "第 26 章　服务网格能管好你的微服务吗？",
  "heading": "第 26 章　服务网格能管好你的微服务吗？",
  "weight": 34,
  "translationKey": "seeking-sre/26-the-service-mesh-wrangler-of-your-microservices",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch26.html",
  "previous": "25-scriptable-load-balancers",
  "following": "27-00-part-iv-the-human-side-of-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 26. The Service Mesh: Wrangler of Your Microservices?
-->

<!-- English original
<a id="ref-service_mesh_wrangler_of_your_microservic"></a>
-->

<a id="ref-service_mesh_wrangler_of_your_microservic"></a>

<!-- English original
<em>Matt Klein, Lyft</em>
-->

<em>Matt Klein，Lyft</em>

<!-- English original
<a id="ref-ch26.html0"></a><a id="ref-ch26.html1"></a>Over the past 5 to 10 years, microservices have become all the rage in distributed systems design and operation. Once relegated to only the infrastructures of the largest internet companies, the technosphere now buzzes with phrases such as “immutable container provisioning and scheduling,” “continuous integration and deployment,” “decentralized control,” and “polyglot language implementations.” It is absolutely true that microservice architectures do allow large development teams to operate with more agility. However, often overlooked is the harsh reality that large internet companies have typically invested hundreds of person-years in development and operational effort to make distributed architectures work well in practice. Reliability engineers are left wondering how to grapple with the myriad operational problems that come up when attempting to move away from our monolithic applications and deploy such an architecture in practice. How do services find and communicate with one another? How are distributed services observed and debugged? How are services packaged and deployed? What kind of complex failure scenarios can happen?
-->

<a id="ref-ch26.html0"></a><a id="ref-ch26.html1"></a>在过去的 5 到 10 年中，微服务在分布式系统设计和操作中风靡一时。曾经被归入最大互联网公司的基础设施，Technosphere 现在充满了诸如“不可变的容器配置和调度”、“持续集成和部署”、“去中心化控制”和“多语种语言实现”等短语。微服务架构确实允许大型开发团队更敏捷地运行，这是绝对正确的。然而，经常被忽视的是大型互联网公司通常在开发和运营工作中投入数百人年的残酷现实，以使分布式架构在实践中运作良好。可靠性工程师想知道如何解决在尝试摆脱单一应用程序并在实践中部署这样的架构时出现的无数操作问题。服务如何相互查找和沟通？如何观察和调试分布式服务？如何打包和部署服务？会发生什么样的复杂故障场景？

<!-- English original
As on-the-ground microservice practitioners soon realize, the majority of operational problems that arise when moving to a distributed architecture are ultimately grounded in two areas: networking and observability. It is simply an orders-of-magnitude-larger problem to network and debug a set of intertwined distributed services versus a single monolithic application. What does this fact ultimately mean for reliability engineers? <em>A giant confusing mess that is difficult to reliably operate</em>.
-->

正如现场微服务从业人员很快意识到的那样，迁移到分布式架构时出现的大多数操作问题最终都基于两个领域：网络和可观测性。与单个单片应用程序相比，将一组交织的分布式服务联网和调试是一个大小阶的问题。这一事实最终对可靠性工程师意味着什么？<em>一个难以可靠运行的混乱混乱的巨大混乱</em>。

<!-- English original
Over the past few years, a new paradigm<sup><a id="ref-ch29ftnref1-marker"></a>[1](#ref-ch29ftnref1)</sup> has emerged that is most commonly known as the <em>service mesh</em>. The service mesh offers a reprieve for those attempting to build and operate microservice architectures by creating a generic substrate on which applications communicate. Developers can write applications in any language, largely unaware of how the distributed network is implemented, instrumented, and, most important, reliably operated. This chapter explores the reasoning behind the introduction of the service mesh as well as the architectural benefits to microservice developers and reliability engineers alike. The chapter ends with a case study of the deployment of an Envoy-based service mesh at Lyft.
-->

在过去的几年里，出现了一种新的范式<sup><a id="ref-ch29ftnref1-marker"></a>[1](#ref-ch29ftnref1)</sup>，最常被称为<em>服务网格</em>。Service Mesh 为那些试图通过创建应用程序进行通信的通用基板来构建和操作微服务架构的人提供了一个缓解方法。开发人员可以用任何语言编写应用程序，但在很大程度上不知道分布式网络是如何实现、检测的，最重要的是，可靠地运行。本章探讨了引入服务网格背后的原因以及对微服务开发人员和可靠性工程师的架构优势。本章以在 Lyft 部署基于 Envoy 的服务网格的案例研究结束。

<!-- English original
<a id="ref-ready_to_get_rid_of_the_monolithquestion"></a>
-->

<a id="ref-ready_to_get_rid_of_the_monolithquestion"></a>

<!-- English original
## Ready to Get Rid of the Monolith?
-->

## 准备拆分单体应用了吗？

<!-- English original
<a id="ref-idm45637750159832"></a><a id="ref-idm45637750162824"></a>Before anyone starts thinking about microservices, they typically already have a functioning monolithic application composed of the following pieces, as shown in [Figure 26-1](#ref-monolithic_architecture):
-->

<a id="ref-idm45637750159832"></a><a id="ref-idm45637750162824"></a>在任何人开始考虑微服务之前，它们通常已经具有由以下部分组成的功能单片应用程序，如[图 26-1](#ref-monolithic_architecture) 所示：

<!-- English original
- Internet load balancer (e.g., Amazon Web Services \[AWS\] Elastic Load Balancer \[ELB\])
- Stateless application stack (e.g., PHP or Node.js)
- Database (e.g., MongoDB or MySQL)
-->

- Internet 负载均衡器（例如，Amazon Web Services \[AWS\] Elastic Load Balancer \[ELB\]）
- 无状态应用程序堆栈（例如，PHP 或 Node.js）
- 数据库（例如，MongoDB 或 MySQL）

<!-- English original
<a id="ref-monolithic_architecture"></a>
-->

<a id="ref-monolithic_architecture"></a>

<!-- English original
![Monolithic architecture.](assets/ssre_2601.png)
-->

![单体建筑。](assets/ssre_2601.png)

<!-- English original
<em>Figure 26-1. Monolithic architecture</em>
-->

<em>图 26-1　整体建筑</em>

<!-- English original
Very well-known internet applications (e.g., Twitter, Salesforce, Snapchat, and many others) became extremely large and handle high-traffic loads with only small variations on the items in this list. Why? Because it is vastly simpler to understand and operate such an architecture versus a fully distributed one. This chapter does not go into detail on why companies eventually almost always make the switch from monolith to microservice architecture; much has already been written about that topic.<sup><a id="ref-ch29ftnref2-marker"></a>[2](#ref-ch29ftnref2)</sup> <a id="ref-idm45637750155592"></a>However, from a networking and observability perspective it’s instructive to discuss some of the operational problems that are already typically visible even with this very basic architecture. Let’s look at some here:
-->

非常知名的互联网应用程序（例如，Twitter、Salesforce、Snapchat 和许多其他应用程序）变得非常大，并且处理高流量负载，而此列表中的项目只有很小的变化。为什么？因为与完全分布式的架构相比，理解和操作这种架构要简单得多。本章没有详细说明为什么公司最终几乎总是从单体架构转换为微服务架构。关于这个话题已经写了很多。<sup><a id="ref-ch29ftnref2-marker"></a>[2](#ref-ch29ftnref2)</sup> <a id="ref-idm45637750155592"></a>然而，从网络和可观测性的角度来看，讨论一些通常已经可见的操作问题是有益的，即使使用这种非常基本的架构也是如此。让我们在这里看一些：

<!-- English original
**<dfn>Lack of networking visibility</dfn>**
-->

**<dfn>缺乏网络可见性</dfn>**

<!-- English original
In [Figure 26-1](#ref-monolithic_architecture), the client needs to communicate with the load balancer, the load balancer with the application, and the application with the database. Thus, in actuality the simple monolith is already a distributed application with networking and observability complexities. If something goes wrong, how does an engineer determine the source of the problem? They will rely on whatever stats, logging, and tracing is available. Odds are, the debugging tools and data are meager, hard to access, and different across all of the components, making diagnosis extremely difficult.
-->

在[图 26-1](#ref-monolithic_architecture)中，客户端需要与负载均衡器、应用程序的负载均衡器以及与数据库的应用程序进行通信。因此，实际上，简单的单体已经是一个具有网络和可观测性复杂性的分布式应用程序。如果出现问题，工程师如何确定问题的根源？他们将依赖任何可用的统计数据、日志记录和跟踪。很有可能，调试工具和数据在所有组件中都很少、难以访问和不同，因此诊断极其困难。

<!-- English original
**<dfn>Application layer connection handling inefficiencies</dfn>**
-->

**<dfn>应用层连接处理效率低下</dfn>**

<!-- English original
Many monolithic web applications make use of an application language that is very productive but not necessarily well performing—for example, Ruby, Python, and Node.js. These languages typically do not deal very well with asynchronous computation and in particular network latency. As request volume increases, the chance of a network stall also increases. When a stall occurs, and without the aid of proper asynchronous back pressure, these platforms can quickly become overwhelmed and fall over.<sup><a id="ref-ch29ftnref3-marker"></a>[3](#ref-ch29ftnref3)</sup>
-->

许多单片 Web 应用程序使用的应用语言非常高效，但不一定表现良好——例如，Ruby、Python 和 Node.js。这些语言通常不能很好地处理异步计算，特别是网络延迟。随着请求量的增加，网络停滞的机会也会增加。当出现失速时，并且在没有适当的异步背压的帮助下，这些平台会很快变得不堪重负并翻倒。<sup><a id="ref-ch29ftnref3-marker"></a>[3](#ref-ch29ftnref3)</sup>

<!-- English original
Even with this relatively “simple” architecture, practitioners are already seeing operational and reliability pain primarily due to networking issues and observability (or rather lack thereof). When a decision is made to move away from the monolith toward a distributed microservice architecture (often for good reasons), the nascent networking and observability issues already seen become substantially worse almost immediately. In fact, it is not uncommon for microservice architectural rollouts to be aborted because of network reliability concerns. Without the proper substrate in place, developers do not understand the network or how to debug it and thus they do not trust it. Developers then typically return to adding features to the monolith, leaving a few “noncritical” microservices running. This is a vicious cycle. In some sense, making the network reliable, transparent, and easy to operate is <em>the</em> requirement for a successful distributed architecture rollout.
-->

即使有这种相对“简单”的架构，从业者也已经看到了主要是由于网络问题和可观测性（或者更确切地说是缺乏）的操作和可靠性的痛苦。当决定从单体转向分布式微服务架构（通常是出于充分的原因）时，已经看到的新生网络和可观测性问题几乎立即变得更加糟糕。事实上，由于网络可靠性问题，微服务架构部署的中止并不少见。如果没有适当的基板，开发人员将无法了解网络或如何调试它，因此他们不信任它。然后，开发人员通常会回到将功能添加到单体中，从而使一些“非关键”微服务运行。这是一个恶性循环。从某种意义上说，使网络可靠、透明、易于操作是成功分布式架构部署的<em></em>的要求。

<!-- English original
<a id="ref-current_state_of_microservice_networking"></a>
-->

<a id="ref-current_state_of_microservice_networking"></a>

<!-- English original
## Current State of Microservice Networking
-->

## 微服务网络的现状

<!-- English original
<a id="ref-idm45637750135720"></a><a id="ref-idm45637750136872"></a>At this point, it would be useful to step back and look at the current state of microservice networking in the industry. At a high level, the following components are involved:
-->

<a id="ref-idm45637750135720"></a><a id="ref-idm45637750136872"></a>在这一点上，退后一步看看行业中微服务网络的现状将是有用的。在高层次上，涉及以下组件：

<!-- English original
**<dfn>Languages and frameworks</dfn>**
-->

**<dfn>语言和框架</dfn>**

<!-- English original
Almost all modern applications are <em>polyglot</em> (multilingual). It is very rare these days to find an organization that is capable of restricting the set of languages in use to only one or two. Instead, it is much more common to find a monolith written in Ruby, PHP, or Node.js, while services are written in Python, Go, Java, and C++. With each language comes wildly different performance characteristics as well as one or more frameworks on which applications are built (e.g., REST via Flask in Python and gRPC).
-->

几乎所有的现代应用程序都是 <em>Polyglot</em>（多语言）。如今，很少能找到一个能够将使用的语言集限制为只有一两个的组织。相反，找到用 Ruby、PHP 或 Node.js 编写的整体更为常见，而服务是用 Python、Go、Java 和 C++ 编写的。每种语言都带来了截然不同的性能特征以及构建应用程序的一种或多种框架（例如，通过 Python 和 Grpc 中的 Flask 进行 REST）。

<!-- English original
**<dfn>Protocols</dfn>**
-->

**<dfn>协议</dfn>**

<!-- English original
Modern distributed applications are composed of many protocols related to real-time remote procedure calls (RPC) (e.g., REST, gRPC, HTTP/1.1, and HTTP/2), messaging (e.g., Kafka and Kinesis), caching (e.g., Redis and memcached), and databases (e.g., MySQL and MongoDB).
-->

现代分布式应用程序由许多与实时远程过程调用 (RPC) 相关的协议（例如，REST、GRPC、HTTP/1.1 和 HTTP/2）、消息传递（例如，Kafka 和 Kinesis）、缓存（例如 Redis 和 Memcached）和数据库（例如，MySQL 和 MongoDB）。

<!-- English original
**<dfn>Infrastructures</dfn>**
-->

**<dfn>基础设施</dfn>**

<!-- English original
Across the industry we now see applications deployed across on-prem assets, virtual machines within Infrastructure as a Service (IaaS; e.g., AWS Elastic Compute Cloud \[EC2\] and Google Compute Engine \[GCE\]), Containers as a Service (CaaS; e.g., AWS Elastic Container Service \[ECS\] and Google Kubernetes Engine \[GKE\]), and “serverless” or Functions as a Service (FaaS; e.g., AWS Lambda and Google Cloud Functions).
-->

在整个行业中，我们看到应用程序部署在本地资产、基础设施中的虚拟机（IaaS）（例如，AWS Elastic Compute Cloud \[EC2\] 和 Google Compute Engine \[GCE\]）中，容器作为一个容器服务（例如，AWS Elastic Container Service \[ECS\] 和 Google Kubernetes 引擎 \[GKE\]），以及“无服务器”或作为服务功能的功能（FAAS；例如 AWS） Lambda 和 Google Cloud 函数）。

<!-- English original
**<dfn>Load balancers</dfn>**
-->

**<dfn>负载均衡器</dfn>**

<!-- English original
Load balancers are a primary component of a distributed architecture. Deployed solutions range from traditional hardware devices by F5 and Juniper to virtual devices by the same companies as well as cloud solutions such as the AWS ELB and the Google Cloud Platform (GCP) Internal Load Balancing (ILB).
-->

负载均衡器是分布式架构的主要组件。部署的解决方案范围从 F5 和瞻博网络的传统硬件设备到同一公司的虚拟设备以及 AWS ELB 和 Google Cloud Platform (GCP) 内部负载均衡 (ILB) 等云解决方案。

<!-- English original
**<dfn>Service discovery</dfn>**
-->

**<dfn>服务发现</dfn>**

<!-- English original
Distributed applications need to find each other. Mechanisms range in complexity from Domain Name System (DNS) to fully consistent solutions like Consul.
-->

分布式应用程序需要互相寻找。从域名系统（DNS）到像 Consul 这样的完全一致的解决方案，机制的范围很广。

<!-- English original
**<dfn>Distributed system best practices</dfn>**
-->

**<dfn>分布式系统最佳实践</dfn>**

<!-- English original
At a theoretical level, microservice practitioners are told that they need to employ best practices such as retries with exponential back-off, circuit breaking, rate limiting, and timeouts. The actual implementations of these best practices are usually varied or missing entirely.
-->

在理论层面，微服务从业人员被告知他们需要采用最佳实践，例如具有指数回退、电路中断、速率限制和超时的重试。这些最佳实践的实际实现通常是多种多样的或完全缺失的。

<!-- English original
**<dfn>Authentication and authorization</dfn>**
-->

**<dfn>认证和授权</dfn>**

<!-- English original
Although most internet architectures utilize edge encryption via Transport Layer Security (TLS) and some type of edge authentication, the implementations vary widely, from proprietary to OAuth. For service-to-service authentication and authorization, many deployments do nothing. Others use HTTP basic authentication, while a small percentage have extremely complex systems that make use of mutual TLS, a centralized certificate authority, and Role-Based Access Control (RBAC).
-->

尽管大多数互联网架构通过传输层安全性 (TLS) 和某种类型的边缘身份验证使用边缘加密，但实现范围从专有到 OAuth 差异很大。对于服务到服务的身份验证和授权，许多部署都不做任何事情。其他人使用 HTTP 基本身份验证，而一小部分人使用了相互 TLS、集中式证书颁发机构和基于角色的访问控制 (RBAC) 的极其复杂的系统。

<!-- English original
**<dfn>Networking libraries</dfn>**
-->

**<dfn>网络图书馆</dfn>**

<!-- English original
Trying to stitch all of these things together is a huge variety of in-process networking libraries in every language. These libraries range in complexity from simple HTTP request and response libraries such as the Python requests and PHP cURL libraries, to the gRPC libraries in 10+ languages, to the Java Virtual Machine (JVM) only but hugely feature-rich Finagle. Each library attempts to make transparent one or more of the previously described networking features. One thing common to in-process library solutions is the pain of upgrade; large deployments might have hundreds of services, and typically the only way to upgrade a library across every service is to get them all to deploy. This is painful but not debilitating for feature upgrades. However, for security issues, the number of needed deploys leads to tremendous operational burden.
-->

试图将所有这些东西拼接在一起是每种语言的大量进程内网络库。这些库的复杂程度从简单的 HTTP 请求和响应库（如 Python 请求和 PHP CURL 库）到 10 多种语言的 GRPC 库，再到 Java 虚拟机（JVM），但功能丰富的 Finagle。每个库都尝试使先前描述的网络功能中的一种或多种透明化。进程内库解决方案常见的一件事是升级的痛苦。大型部署可能有数百个服务，通常在每个服务中升级库的唯一方法是让它们全部部署。这对于功能升级来说是痛苦的，但并不令人衰弱。然而，对于安全问题，所需部署的数量会导致巨大的运营负担。

<!-- English original
**<dfn>Observability</dfn>**
-->

**<dfn>可观测性</dfn>**

<!-- English original
<a id="ref-idm45637750127560"></a>Ultimately, developers and reliability engineers need to operate the entire system. They do this via a combination of logging, metrics, and, if they are lucky, distributed tracing. However, all of these components typically output <em>different</em> combinations and formats of logs, metrics, and traces (and sometimes nothing!). The cognitive load of trying to piece together the outputs of all of these disparate systems into a coherent debugging and operations story is extremely difficult, if not impossible.
-->

<a id="ref-idm45637750127560"></a>最终，开发人员和可靠性工程师需要操作整个系统。他们通过日志记录、指标以及如果幸运的话来实现分布式追踪。但是，所有这些组件通常输出 <em>不同的</em> 日志、度量和跟踪的组合和格式（有时什么都没有！）。试图将所有这些不同系统的输出拼凑成一个连贯的调试和操作故事的认知负荷是极其困难的，如果不是不可能的话。

<!-- English original
What do all of the previously described components yield for most practitioners? As stated in the introduction, <em>a giant mess</em>. Another important takeaway is that even though all of these listed items are important, ultimately the most critical thing is observability. As I like to say: <em>observability</em>, <em>observability</em>, <em>observability</em>. Without easy and consistent introspection into the system, debugging the inevitable problems that arise is almost impossible. This leads directly to the general perception that distributed networking is unreliable for application development. To have a successful distributed microservice rollout, it is absolutely critical that all deployed services can access a consistent set of features and observability. As an industry can we do better?
-->

对于大多数从业者来说，所有前面描述的组件都产生了什么？正如引言中所述，<em>一个巨大的混乱</em>。另一个重要的收获是，尽管所有这些列出的项目都很重要，但最终最关键的是可观测性。正如我想说的：<em>可观测性</em>、<em>可观测性</em>、<em>可观测性</em>。如果没有简单和一致的系统内省，调试出现的不可避免的问题几乎是不可能的。这直接导致了分布式网络对于应用程序开发不可靠的普遍看法。要成功进行分布式微服务部署，所有部署的服务都可以访问一组一致的功能和可观测性，这绝对是至关重要的。作为一个行业，我们能做得更好吗？

<!-- English original
<a id="ref-service_mesh_to_the_rescue"></a>
-->

<a id="ref-service_mesh_to_the_rescue"></a>

<!-- English original
## Service Mesh to the Rescue
-->

## 用服务网格解决问题

<!-- English original
<a id="ref-ch26.html2"></a><a id="ref-ch26.html3"></a>In the face of the confusing networking landscape presented in the previous section, how can developers and reliability engineers take control and bring sanity back to microservice application development? They have two real options:
-->

<a id="ref-ch26.html2"></a><a id="ref-ch26.html3"></a>面对上一节中介绍的令人困惑的网络环境，开发人员和可靠性工程师如何控制并使理智恢复到微服务应用程序开发中？他们有两个实实在在的选择：

<!-- English original
**<dfn>Option 1</dfn>**
-->

**<dfn>选项 1</dfn>**

<!-- English original
Limit the number of languages used within the organization and introduce extremely complex libraries that encapsulate all of the required features in a consistent way. This is a hugely expensive option, but many of the largest internet companies, including Google, Facebook, and Twitter, have used it successfully (when I mentioned hundreds of person-years in the introduction, this is where many of those years end up).
-->

限制组织中使用的语言数量，并引入极其复杂的库，以一致的方式封装所有必需的功能。这是一个非常昂贵的选择，但包括 Google、Facebook 和 Twitter 在内的许多最大的互联网公司都成功地使用了它（当我在介绍中提到数百人年时，这就是许多年的最终结果）。

<!-- English original
**<dfn>Option 2</dfn>**
-->

**<dfn>选项 2</dfn>**

<!-- English original
Deploy a “sidecar” high-performance proxy alongside every application as shown in [Figure 26-2](#ref-service_mesh_architecture). This proxy is written once in a single language, encapsulates all of the required features, and aims to make the network transparent to applications—no matter the language in which they are written. When every application is deployed alongside a sidecar proxy, applications talk only to the proxy, and the proxies are responsible for discovering and communicating among themselves, the architecture is now a <em>mesh</em>. A service mesh, to be exact.
-->

如[图 26-2](#ref-service_mesh_architecture) 所示，在每个应用程序旁边部署“Sidecar”高性能代理。该代理以单一语言编写一次，封装了所有必需的功能，旨在使网络对应用程序透明——无论它们使用哪种语言。当每个应用程序都与 Sidecar 代理一起部署时，应用程序仅与代理交谈，而代理负责它们之间的发现和通信，该架构现在是 <em>mesh</em>。确切地说，服务网格。

<!-- English original
<a id="ref-service_mesh_architecture"></a>
-->

<a id="ref-service_mesh_architecture"></a>

<!-- English original
![Service mesh architecture.](assets/ssre_2602.png)
-->

![服务网格架构。](assets/ssre_2602.png)

<!-- English original
<em>Figure 26-2. Service mesh architecture</em>
-->

<em>图 26-2　服务网格架构</em>

<!-- English original
<a id="ref-benefits_of_a_sidecar_proxy"></a>
-->

<a id="ref-benefits_of_a_sidecar_proxy"></a>

<!-- English original
### The Benefits of a Sidecar Proxy
-->

### 边车代理的好处

<!-- English original
Initially, the benefits of a sidecar proxy architecture are counterintuitive. How can introducing an entirely new component into the system increase developer efficiency and overall reliability? In fact, the benefits of this approach are numerous and include the following:
-->

最初，Sidecar 代理架构的好处是违反直觉的。将全新的组件引入系统如何提高开发人员的效率和整体可靠性？事实上，这种方法的好处很多，包括以下内容：

<!-- English original
**<dfn>Out-of-process architecture</dfn>**
-->

**<dfn>进程外架构</dfn>**

<!-- English original
The fact that the sidecar proxy is an independent server means that a large variety of complicated features can be implemented once. You can then use these features alongside any application language, whether it be Java, Go, Python, or Haskell.
-->

sidecar 代理是一个独立的服务器，这意味着可以实现大量复杂的功能。然后，您可以将这些功能与任何应用程序语言一起使用，无论是 Java、Go、Python 还是 Haskell。

<!-- English original
**<dfn>High-performance code base</dfn>**
-->

**<dfn>高性能代码库</dfn>**

<!-- English original
Because of the self-contained server, it is reasonable for the proxy to be implemented in as high-performance a way as possible, typically still in C/C++. Applications written in less-performant languages still have access to a high-performance substrate (more on the implications of this in a moment).
-->

由于自包含的服务器，代理以尽可能高性能的方式实现是合理的，通常仍以 C/C++ 形式实现。用性能较差的语言编写的应用程序仍然可以访问高性能基板（更多关于这一点的影响）。

<!-- English original
**<dfn>Pluggability</dfn>**
-->

**<dfn>可插拔性</dfn>**

<!-- English original
You can make the proxy pluggable such that it supports different protocols and functionalities. For example, in addition to HTTP, the proxy also can support Redis and MongoDB. You can add connection and/or request-level global rate-limiting to both HTTP and MongoDB traffic. Economies of scale (only one code base!) make it possible to support a large variety of protocols and scenarios.
-->

您可以使代理可插拔，使其支持不同的协议和功能。例如，除了 HTTP 之外，代理还可以支持 Redis 和 MongoDB。您可以为 HTTP 和 MongoDB 流量添加连接和/或请求级全局限速。规模经济（只有一个代码库！）使支持多种协议和场景成为可能。

<!-- English original
**<dfn>Advanced protocol support</dfn>**
-->

**<dfn>高级协议支持</dfn>**

<!-- English original
The sidecar will support the most advanced protocols more quickly than many languages and frameworks; for example, HTTP/2, QUIC, and TLS 1.3.
-->

Sidecar 将比许多语言和框架更快地支持最先进的协议；例如，HTTP/2、QUIC 和 TLS 1.3。

<!-- English original
**<dfn>Service discovery and active/passive health checking</dfn>**
-->

**<dfn>服务发现和主动/被动健康检查</dfn>**

<!-- English original
Distributed systems typically make use of multiple kinds of service discovery and health checking. The proxy can implement them all and hide them from applications.
-->

分布式系统通常使用多种服务发现和健康检查。代理可以将它们全部实现并隐藏在应用程序中。

<!-- English original
**<dfn>Advanced load balancing</dfn>**
-->

**<dfn>高级负载均衡</dfn>**

<!-- English original
Having consistent and reliable implementations of retry, timeouts, circuit breaking, rate limiting, shadowing, outlier detection, and so on is critical for any moderately large system. When applications can entirely offload these functionalities to the proxy, the application code is far simpler to write, and operators can be assured that every application has access to the same functionality.
-->

具有一致和可靠的重试、超时、断路、速率限制、阴影、异常值检测等实现对于任何中等大型系统都至关重要。当应用程序可以将这些功能完全卸载到代理时，应用程序代码更易于编写，并且可以确保每个应用程序都可以访问相同的功能。

<!-- English original
**<dfn>Observability</dfn>**
-->

**<dfn>可观测性</dfn>**

<!-- English original
As has already been written several times (and I’ll expand upon shortly), consistent observability is by far the most important thing that the sidecar proxy provides. Operators have access to consistent stats, logs, and traces for every hop in the distributed system. This 100% coverage enables the automatic generation of per-service dashboards and alarms and a high level of operational consistency across every service and the entire organization.
-->

正如已经写了好几次（我很快会继续扩展），一致性可观测性是迄今为止 Sidecar 代理提供的最重要的东西。运营商可以访问分布式系统中每个跳跃的一致统计、日志和跟踪。这种 100% 的覆盖范围可以自动生成每项服务的仪表板和告警，并在每个服务和整个组织中实现高度的运营一致性。

<!-- English original
**<dfn>Additional use as an edge proxy</dfn>**
-->

**<dfn>额外用作边缘代理</dfn>**

<!-- English original
As it turns out, 90% of what an edge proxy and a sidecar proxy do are the same. The operational efficiency gained from using the same software in both locations is large. Why learn how to deploy and monitor both an edge and a sidecar proxy if a single component can do both jobs?
-->

事实证明，Edge 代理和 Sidecar 代理的 90% 是相同的。在两个位置使用相同的软件获得的操作效率很大。如果单个组件可以同时完成两个工作，为什么还要学习如何部署和监控 Edge 和 Sidecar 代理？

<!-- English original
**<dfn>Ease of deployment and upgrade</dfn>**
-->

**<dfn>易于部署和升级</dfn>**

<!-- English original
The sidecar proxy is easy to deploy and upgrade because it is not embedded into applications. Should operators deploy a new binary or configuration of the proxy across all hosts over a period of a few minutes? Probably not. Is it possible with an out-of-process solution? Yes. (Further consider the example of deploying a TLS upgrade to patch a security vulnerability when TLS is embedded in each application.)
-->

Sidecar 代理易于部署和升级，因为它没有嵌入到应用程序中。运营商是否应该在几分钟内在所有主机上部署新的二进制或代理配置？可能不是。是否可以使用进程外解决方案？是的。（进一步考虑在每个应用程序中嵌入 TLS 时部署 TLS 升级以修补安全漏洞的示例。）

<!-- English original
The rest of the chapter covers some of the more interesting fine points of the sidecar or service mesh architecture.<a id="ref-idm45637750075720"></a><a id="ref-idm45637750081416"></a>
-->

本章的其余部分涵盖了 Sidecar 或 Service Mesh 架构的一些更有趣的细节。<a id="ref-idm45637750075720"></a><a id="ref-idm45637750081416"></a>

<!-- English original
<a id="ref-eventually_consistent_service_discovery"></a>
-->

<a id="ref-eventually_consistent_service_discovery"></a>

<!-- English original
### Eventually Consistent Service Discovery
-->

### 最终一致的服务发现

<!-- English original
<a id="ref-idm45637750084552"></a><a id="ref-idm45637750083304"></a><a id="ref-idm45637750082152"></a>In distributed systems, service discovery is the mechanism by which distributed processes find one another. There are many varieties of service discovery, ranging from statically configured IPs, to DNS, to systems the rely on fully consistent leader election protocols such as Zookeeper. Over the past 5 to 10 years, it has become fairly common to use fully consistent leader election stores such as Zookeeper, etcd, and Consul for service discovery.
-->

<a id="ref-idm45637750084552"></a><a id="ref-idm45637750083304"></a><a id="ref-idm45637750082152"></a>在分布式系统中，服务发现是分布式进程相互找到的机制。有许多种类的服务发现，从静态配置的 IP 到 DNS，再到依赖完全一致的领导者选举协议（如 ZooKeeper）的系统。在过去的 5 到 10 年中，使用完全一致的领导者选举商店（如 ZooKeeper、etcd 和 Consul for Service Discovery）已经变得相当普遍。

<!-- English original
The problem with fully consistent systems is that although required for certain use cases, they are extremely complex and require a large amount of thought and care to run, especially at scale with a high volume of data. It is not uncommon for large companies to have entire teams dedicated to running Zookeeper or etcd. Logic would say that unless a problem truly requires full consistency (e.g., distributed locks), you should not use full consistency! However, historically, even though service discovery is really an eventually consistent problem (does an operator really care whether every host has the same view of the network as every other host as long as the topology eventually converges?), fully consistent stores have been used, leading to many outages when the store goes down.
-->

完全一致的系统的问题在于，尽管在某些用例中需要它们，但它们非常复杂，需要大量的思考和谨慎才能运行，尤其是在大规模数据量的情况下。大型公司拥有专门用于运行 ZooKeeper 或 etcd 的整个团队的情况并不少见。逻辑会说，除非问题确实需要完全一致性（例如，分布式锁），您不应该使用完全一致性！然而，从历史上看，尽管服务发现确实是一个最终一致的问题（运营商是否真的关心每个主机是否与其他主机具有相同的网络视图，只要拓扑最终收敛？），完全一致的商店已被使用，导致商店倒闭时许多中断。

<!-- English original
The optimal service mesh design assumes that an eventually consistent service discovery system is used from the beginning. The data from the discovery system is cross-checked with <em>active</em> as well as <em>passive</em> health checking. Active health checking is the act of sending out-of-band pings such as an HTTP request to a <em>/healthcheck</em> endpoint. Passive health checking is the act of monitoring in-line request/response data to determine remote endpoint health. For example, three HTTP 503 responses in a row might indicate that a remote endpoint is unavailable.
-->

最优服务网格设计假定从一开始就使用最终一致的服务发现系统。来自发现系统的数据与 <em>active</em> 以及 <em>被动</em> 健康检查交叉检查。主动健康检查是将带外 ping （例如 HTTP 请求）发送到 <em>/healthcheck</em> 端点的行为。被动健康检查是监控在线请求/响应数据以确定远程端点健康状况的行为。例如，一行中的三个 HTTP 503 响应可能表明远程端点不可用。

<!-- English original
[Table 26-1](#ref-service_discovery_and_active_health_check) shows how the sidecar proxy uses the union of service discovery data and active health checking to yield an overall health status for a backend host. Active health checking is considered to be more reliable than service discovery; this means that if service discovery data is lost but active health checking is still passing, the proxy will still route traffic. Only for the case in which active health checking has failed <em>and</em> the backend is absent from service discovery will the backend be purged. This yields high reliability because the service discovery data can be eventually consistent and come and go without affecting production.
-->

[表 26-1](#ref-service_discovery_and_active_health_check) 显示了 Sidecar 代理如何使用服务发现数据和主动运行状况检查来生成后端主机的整体健康状态。主动健康检查被认为比服务发现更可靠；这意味着如果服务发现数据丢失但仍在通过，则代理仍将路由流量。仅对于主动健康检查失败 <em>和</em> 的情况，服务发现中缺少后端，后端将被清除。这产生了高可靠性，因为服务发现数据最终可以保持一致并且来来去去而不会影响生产。

<!-- English original
<table id="ref-service_discovery_and_active_health_check">
<caption><span>Table 26-1. </span>Service discovery and active health checking matrix</caption>
<thead>
<tr>
<th> </th>
<th><strong>Active HC OK</strong></th>
<th><strong>Active HC failed</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Service discovery present</td>
<td>Route</td>
<td>Don’t route</td>
</tr>
<tr>
<td>Service discovery absent</td>
<td>Route</td>
<td>Don’t route and purge</td>
</tr>
</tbody>
</table>
-->

<table id="ref-service_discovery_and_active_health_check">
<caption><span>表 26-1　</span>服务发现和主动健康检查矩阵</caption>
<thead>
<tr>
<th> </th>
<th><strong>活跃的 HC 好</strong></th>
<th><strong>活动 HC 失败</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>服务发现存在</td>
<td>路线</td>
<td>不要路由</td>
</tr>
<tr>
<td>服务发现缺席</td>
<td>路线</td>
<td>不要路由和清除</td>
</tr>
</tbody>
</table>

<!-- English original
The combination of active and passive health checking alongside an eventually consistent discovery store (e.g., every host checking in once per minute into a cache with a time to live \[TTL\]), yields extremely high reliability for possibly the most critical component of the entire distributed system.
-->

将主动和被动健康检查与最终一致的发现存储（例如，每个主机每分钟检查一次并存活时间 \[TTL\]）的组合为整个分布式系统中最关键的组件提供了极高的可靠性。

<!-- English original
<a id="ref-observability_and_alarming"></a>
-->

<a id="ref-observability_and_alarming"></a>

<!-- English original
### Observability and Alarming
-->

### 可观测性与告警

<!-- English original
<a id="ref-idm45637750054744"></a><a id="ref-idm45637750053320"></a><a id="ref-idm45637750052280"></a>As I have already mentioned several times, observability is ultimately the most important thing that the sidecar proxy and service mesh architecture provides. Problems at the network layer <em>will</em> happen. What’s most important is giving reliability engineers the tools so that they can identify the problem, work around it, and fix it as quickly as possible. To this end, the proxy provides the following features:
-->

<a id="ref-idm45637750054744"></a><a id="ref-idm45637750053320"></a><a id="ref-idm45637750052280"></a>正如我已经多次提到的，可观测性最终是 Sidecar 代理和服务网格架构提供的最重要的东西。网络层 <em>的问题将</em> 发生。最重要的是为可靠性工程师提供工具，以便他们能够识别问题、解决问题并尽快修复它。为此，代理提供以下功能：

<!-- English original
**<dfn>Consistent statistics for every hop</dfn>**
-->

**<dfn>每个跳跃的一致统计数据</dfn>**

<!-- English original
Because the sidecar proxy handles both ingress and egress traffic for every application in the system, it follows that every hop in the mesh has coverage by the same robust set of statistics. These range from relatively simple things like requests per second, connections per second, and so on to fully dynamic statistics such as number of HTTP 502s per second and number of Mongo update commands per call site per second, etc.
-->

因为 sidecar 代理处理系统中每个应用程序的入口和出口流量，因此网格中的每个跳跃都具有相同的健壮的一组统计信息。这些范围从相对简单的东西，比如每秒请求、每秒连接等到完全动态的统计数据，例如每秒 HTTP 502s 的数量和每个呼叫站点每秒的 Mongo 更新命令数等。

<!-- English original
**<dfn>A persistent request ID that can join logs and traces across the entire system</dfn>**
-->

**<dfn>可以在整个系统中连接日志和跟踪的持久请求 ID</dfn>**

<!-- English original
The proxy can form the trace/request ID root such that a single ID is propagated throughout the system for all network hops. This allows traces to be generated, logs to be joined, and consistent sampling to be done. (1% sampled logs are much more useful if the sampling is done across the entire system and captures entire request flows versus completely random sampling).
-->

代理可以形成跟踪/请求 ID 根，使得单个 ID 在整个系统中传播到所有网络跳跃。这允许生成跟踪、要连接的日志以及进行一致的采样。（如果在整个系统中进行采样并捕获整个请求流，与完全随机抽样相比，1% 的采样日志更有用）。

<!-- English original
**<dfn>Consistent logging for every hop</dfn>**
-->

**<dfn>每个跳跃的一致记录</dfn>**

<!-- English original
As with statistics, if all applications are outputting the same request logs regardless of language, it’s substantially easier for humans and tooling to process the data and understand it quickly.
-->

与统计数据一样，如果所有应用程序都输出相同的请求日志，无论语言如何，人类和工具都可以更轻松地处理数据并快速理解数据。

<!-- English original
**<dfn>Distributed tracing for the entire system</dfn>**
-->

**<dfn>整个系统的分布式追踪</dfn>**

<!-- English original
Tracing is an incredibly powerful tool to visualize distributed system request flows. Typically, however, it’s quite complex to introduce it into a microservice architecture because every application must be modified to create spans, forward context, and so on. The service mesh can provide 100% tracing coverage with no involvement from the application whatsoever.
-->

跟踪是一个非常强大的工具，可以可视化分布式系统请求流。然而，将其引入微服务架构通常非常复杂，因为必须修改每个应用程序以创建跨度、转发上下文等。服务网格可以提供 100% 的跟踪覆盖率，而无需任何应用程序的参与。

<!-- English original
**<dfn>Consistent system-wide alarming</dfn>**
-->

**<dfn>一致的系统范围内的告警</dfn>**

<!-- English original
Instead of relying on every application developer to set up basic alarming around service call success rate, latency, and so forth, the service mesh provides statistics, logging, and tracing, allowing basic alarms to be created automatically for every service. This is an incredibly powerful tool for reliability engineers who can now more easily enforce and audit system-wide behavior.
-->

服务网格没有依赖每个应用程序开发人员来围绕服务调用成功率、延迟等设置基本告警，而是提供统计、日志和跟踪，允许为每个服务自动创建基本告警。对于现在可以更轻松地执行和审核系统范围内的行为的可靠性工程师来说，这是一个非常强大的工具。

<!-- English original
Using the previously described tools, you can build custom autogenerated dashboards and tooling to expose the generated information to engineers in a way that makes it much easier to sort through everything and determine the root cause of a problem. These include things like “service to service” dashboards, which allow engineers to select a source and destination service from a drop-down list and see statistics, traces, and logs for that hop. The UI/UX possibilities are broad and could be the subject of an entire other chapter!
-->

使用前面描述的工具，您可以构建自定义自动生成的仪表板和工具，以使生成的信息向工程师公开，以便更轻松地对所有内容进行排序并确定问题的根本原因。其中包括“服务到服务”仪表板，允许工程师从下拉列表中选择源和目标服务，并查看该跳跃的统计信息、跟踪和日志。UI/UX 的可能性很广泛，可能是另一章的主题！

<!-- English original
<a id="ref-sidecar_performance_implications"></a>
-->

<a id="ref-sidecar_performance_implications"></a>

<!-- English original
### Sidecar Performance Implications
-->

### 边车性能影响

<!-- English original
<a id="ref-idm45637750034264"></a><a id="ref-idm45637750032568"></a>By now, hopefully it is clear that the sidecar or service mesh design offers tremendous benefits to developers and reliability engineers. A common concern often follows, however: What about performance? Doesn’t adding all of these extra hops slow things down a lot?
-->

<a id="ref-idm45637750034264"></a><a id="ref-idm45637750032568"></a>到目前为止，希望 Sidecar 或 Service Mesh 设计为开发人员和可靠性工程师提供了巨大的优势。然而，经常出现一个共同的问题：性能呢？添加所有这些额外的啤酒花不会减慢事情的速度吗？

<!-- English original
It’s true that adding extra hops into a distributed system will add more latency and utilize more machine resources (CPU and RAM). Because of this, it’s important that the sidecar proxy be written in an extremely efficient manner. Many proxies are still written in native C/C++. However, it’s important to unpack the performance question a bit and dig into the details.
-->

确实，在分布式系统中添加额外的跳数会增加更多的延迟并利用更多的机器资源（CPU 和 RAM）。正因为如此，以极其有效的方式编写 Sidecar 代理非常重要。许多代理仍然是用本机 C/C++ 编写的。但是，重要的是稍微解开性能问题并深入研究细节。

<!-- English original
In discussions of performance, there are two primary metrics that are of interest:
-->

在讨论性能时，有两个主要的指标是感兴趣的：

<!-- English original
**<dfn>Throughput</dfn>**
-->

**<dfn>吞吐量</dfn>**

<!-- English original
How much data can be pushed through a component per unit of time (requests per second, connections per second, transactions per second, etc.)?
-->

每单位时间可以通过组件推送多少数据（每秒请求、每秒连接、每秒事务等）？

<!-- English original
**<dfn>Tail latency</dfn>**
-->

**<dfn>尾延迟</dfn>**

<!-- English original
<a id="ref-idm45637750037800"></a>As throughput ramps up, how does the component perform at the “tail” of the latency histogram? That is, how do per-transaction latency numbers at P50 compare to P99 or even P99.9?
-->

<a id="ref-idm45637750037800"></a>随着吞吐量的增加，组件在延迟直方图的“尾部”中的性能如何？也就是说，与 P99 甚至 P99.9 相比，P50 处的每个事务延迟数字如何？

<!-- English original
Although throughput is important, in practice it really matters for only the largest companies. This is because for smaller companies, developer time is almost always worth more than infrastructure costs. It’s only at very large scale that overall throughput really begins to matter when considering total cost of ownership (TCO).
-->

尽管吞吐量很重要，但实际上它只对最大的公司很重要。这是因为对于较小的公司来说，开发人员的时间几乎总是比基础设施成本更有价值。在考虑总拥有成本 (TCO) 时，只有在非常大的范围内，整体吞吐量才真正开始重要。

<!-- English original
Instead, tail latency ends up being the most important performance metric for both small <em>and</em> large companies. This is because the causes of high tail latency are hard to understand and lead to a large amount of developer and operator cognitive load. Engineer time is typically the most precious resource for an organization, and debugging tail latency issues is one of the most time-intensive things that engineers do.
-->

相反，尾延迟最终成为小型 <em>和</em> 大公司的最重要的性能指标。这是因为高尾延迟的原因很难理解，并导致大量的开发人员和操作员的认知负荷。工程师时间通常是组织最宝贵的资源，调试尾延迟问题是工程师做的最耗时的事情之一。

<!-- English original
As a result, the sidecar proxy ends up being a double-edged sword. The proxy adds a tremendous amount of functionality to the system, so much that for all but the most performance-intensive applications, no one will notice an extra millisecond here or there as long as the tail latency properties <em>are not highly affected by the proxy itself</em>. This is primarily why the performance and, in particular, tail latency properties of the proxy are so important. If the proxy forms the basis by which the entire distributed system is observed, how can you trust the data if the proxy itself has a large amount of variability? This is why the best proxies are still written in native code with performance objectives similar to operating systems and databases.
-->

结果，Sidecar 代理最终成为一把双刃剑。代理为系统添加了大量的功能，以至于除了性能最密集的应用程序之外的所有应用程序，只要尾延迟属性<em>没有受到代理本身的高度影响</em>，就没有人会注意到额外的毫秒。这主要是为什么代理的性能，特别是尾延迟属性如此重要的原因。如果代理形成了整个分布式系统的基础，那么如果代理本身具有很大的可变性，您如何信任数据？这就是为什么最好的代理仍然是用与操作系统和数据库相似的性能目标编写的。

<!-- English original
<a id="ref-thin_libraries_and_context_propagation"></a>
-->

<a id="ref-thin_libraries_and_context_propagation"></a>

<!-- English original
### Thin Libraries and Context Propagation
-->

### 精简库和上下文传播

<!-- English original
<a id="ref-idm45637750043208"></a>The benefits that the service mesh can provide to applications without the application doing anything at all are very large. However, this chapter has so far glossed over the unfortunate reality that no matter what, applications still have a role to play, primarily around context propagation.
-->

<a id="ref-idm45637750043208"></a>服务网格可以为应用程序提供的好处是非常大的。然而，到目前为止，本章已经掩盖了一个不幸的现实，即无论如何，应用程序仍然可以发挥作用，主要是围绕上下文传播。

<!-- English original
<a id="ref-idm45637750018200"></a><a id="ref-idm45637750019864"></a>Context propagation is the act of taking context from an ingress network call, potentially modifying it, and then passing it to an egress network call. How this is done is language or platform specific and not something that the sidecar proxy can provide. Although propagated context has many uses, the primary use as it relates to the service mesh is propagation of request IDs and trace contexts. For HTTP-based architectures this is primarily done via HTTP headers such as `x-request-id` and the Zipkin `x-b3-traceid` header. Users of a service mesh need to provide application- and language-specific thin libraries to enable users to easily propagate the required HTTP headers. Although it is out of scope for this chapter, I would expect to see some convergence of the libraries that developers use for this purpose over the next several years.
-->

<a id="ref-idm45637750018200"></a><a id="ref-idm45637750019864"></a>上下文传播是从入口网络调用中获取上下文，可能对其进行修改，然后将其传递给出口网络调用的行为。如何做到这一点是特定于语言或平台的，而不是 Sidecar 代理可以提供的东西。尽管传播的上下文有很多用途，但与服务网格相关的主要用途是传播请求 ID 和跟踪上下文。对于基于 HTTP 的架构，这主要是通过 HTTP 标头完成的，例如 `x-request-id` 和 Zipkin `x-b3-traceid` 标头。服务网格的用户需要提供特定于应用程序和语言的精简库，以使用户能够轻松传播所需的 HTTP 头。虽然它超出了本章的范围，但我希望看到开发人员在接下来的几年中用于此目的的库的一些融合。

<!-- English original
The astute reader might now be asking: “But you said that the service mesh is magic! I still have to do something?”
-->

精明的读者现在可能会问：“但是你说服务网格很神奇！我还要做点什么吗？”

<!-- English original
It is true that developers are still required to participate in the mesh at the application layer if full functionality is desired. However, this is still many orders of magnitude less code and functionality that would otherwise need to be duplicated in every language and framework.
-->

确实，如果需要完整的功能，开发人员仍然需要在应用层参与网格。但是，这仍然是少了许多数量级的代码和功能，否则需要在每种语言和框架中复制。

<!-- English original
<a id="ref-configuration_management_left_parenthesis"></a>
-->

<a id="ref-configuration_management_left_parenthesis"></a>

<!-- English original
### Configuration Management (Control Plane Versus Data Plane)
-->

### 配置管理（控制平面与数据平面）

<!-- English original
<a id="ref-idm45637750013512"></a><a id="ref-idm45637750016872"></a>So far, we have discussed many of the features that the service mesh can provide when building reliable microservice architectures. We have not discussed how the entire system is configured, which can become quite complicated. First, though, a few definitions:
-->

<a id="ref-idm45637750013512"></a><a id="ref-idm45637750016872"></a>到目前为止，我们已经讨论了服务网格在构建可靠的微服务架构时可以提供的许多功能。我们没有讨论整个系统是如何配置的，这可能会变得相当复杂。首先，有几个定义：

<!-- English original
**<dfn>Data plane</dfn>**
-->

**<dfn>数据平面</dfn>**

<!-- English original
<a id="ref-idm45637750010712"></a>This is the portion of the system that actually participates in forwarding network traffic. This includes load balancing, connection pooling, request and response modification, and so on. The data plane touches every byte of every request and response.
-->

<a id="ref-idm45637750010712"></a>这是实际参与转发网络流量的系统部分。这包括负载均衡、连接池、请求和响应修改等。数据平面触及每个请求和响应的每个字节。

<!-- English original
**<dfn>Control plane</dfn>**
-->

**<dfn>控制平面</dfn>**

<!-- English original
<a id="ref-idm45637750008632"></a>This is the portion of the system that sets up a topology and provides high-level configuration over what happens at any given time. This includes route tables, backend host registration, traffic modification rules, quotas, and so forth.
-->

<a id="ref-idm45637750008632"></a>这是设置拓扑并提供对任何给定时间发生的情况的高级配置的系统部分。这包括路由表、后端主机注册、流量修改规则、配额等。

<!-- English original
To use a subway analogy, the data plane is the actual subway cars going from point A to point B. The control plane is the high-level switching system that occasionally switches tracks, says how many trains should be moving at any one time, and so on.
-->

用地铁类比，数据平面是从 A 点到 B 点的实际地铁车厢。控制平面是偶尔切换轨道的高电平切换系统，说有多少列车应该在任何时候移动，等等。

<!-- English original
When deploying a service mesh architecture, it is important to separate the different components in the system. The sidecar proxy itself is the data plane. However, a control plane is required that can take user-defined configuration, which is generally fairly opinionated and depends on the deployment and configuration management system in use, and translate that configuration into a format that the sidecar can understand. The configuration must then be distributed to all of the sidecar proxies.
-->

部署服务网格架构时，将系统中的不同组件分开非常重要。sidecar 代理本身就是数据平面。但是，需要一个可以采用用户定义的配置的控制平面，这通常是相当固执的，取决于使用的部署和配置管理系统，并将该配置转换为 sidecar 可以理解的格式。然后必须将配置分发到所有 Sidecar 代理。

<!-- English original
Typically, the further away from the proxy you get, the more opinionated the system becomes. For example, a user who runs on-prem in a data center on bare-metal machines will have a vastly different service discovery process than someone running inside a CaaS system hosted by a cloud provider. The goal of the sidecar proxy/data plane is to provide a consistent configuration API that can be targeted. In the simplest form, a centralized configuration generator might work like this:
-->

通常，您获得的代理越远，系统就会变得越有固执己见。例如，在裸机数据中心的数据中心内运行的用户将拥有与在云提供商托管的 CaaS 系统中运行的人截然不同的服务发现过程。Sidecar 代理/数据平面的目标是提供一个一致的配置 API，可以针对性。在最简单的形式中，集中式配置生成器可以像这样工作：

<!-- English original
1. Look for global system changes that require data plane modification.
2. Generate new configuration for every proxy in the system.
3. Deploy the configuration changes to every proxy in the system via some mechanism.
4. Force the proxies to reload their configurations.
-->

1. 查找需要修改数据平面的全局系统更改。
2. 为系统中的每个代理生成新配置。
3. 通过某种机制将配置更改部署到系统中的每个代理。
4. 强制代理重新加载它们的配置。

<!-- English original
SmartStack based on HAProxy essentially works as previously described and has been deployed successfully by many companies.
-->

基于 HAProxy 的 SmartStack 基本上如前所述工作，并已被许多公司成功部署。

<!-- English original
<a id="ref-idm45637750000664"></a>More complex sidecar proxies provide a dynamic configuration API, as shown in [Figure 26-3](#ref-service_mesh_with_dynamic_configuration_a). The API is used to deliver route table changes, backend host changes, what ports to listen on, and what to do when a new connection is received. This architecture allows a centralized management service to control all of the proxies, much like a central control room oversees a subway network (to continue with the subway analogy). In general, the more logic that can be moved to a central location, the easier the system is to manage; a fleshed-out API allows the bootstrap configuration of each sidecar proxy to be trivial and essentially just know how to talk to the management server. All configuration from then on is centrally governed and thus avoids any extra infrastructure to deploy configuration files, drain traffic, force the proxy to restart, and so on.
-->

<a id="ref-idm45637750000664"></a>更复杂的 Sidecar 代理提供了动态配置 API，如 [图 26-3](#ref-service_mesh_with_dynamic_configuration_a) 所示。API 用于传递路由表更改、后端主机更改、侦听哪些端口以及接收新连接时该怎么做。这种架构允许集中管理服务控制所有代理，就像中央控制室监督地铁网络（继续地铁类比）。一般来说，可以移动到中心位置的逻辑越多，系统就越容易管理；充实的 API 允许每个 sidecar 代理的引导配置是微不足道的，基本上只知道如何与管理服务器交谈。从那时起，所有配置都是集中管理的，因此避免了任何额外的基础设施来部署配置文件、消耗流量、强制代理重新启动等等。

<!-- English original
<a id="ref-service_mesh_with_dynamic_configuration_a"></a>
-->

<a id="ref-service_mesh_with_dynamic_configuration_a"></a>

<!-- English original
![Service mesh with dynamic configuration APIs](assets/ssre_2603.png)
-->

![具有动态配置 API 的服务网格](assets/ssre_2603.png)

<!-- English original
<em>Figure 26-3. Service mesh with dynamic configuration APIs</em>
-->

<em>图 26-3　具有动态配置 API 的服务网格</em>

<!-- English original
<a id="ref-service_mesh_in_practice"></a>
-->

<a id="ref-service_mesh_in_practice"></a>

<!-- English original
## The Service Mesh in Practice
-->

## 实践中的服务网格

<!-- English original
<a id="ref-ch26.html4"></a>Although the service mesh concept has only recently gained favor among the microservice community, there are already several competing solutions and large deployments. Proxy solutions include HAProxy, NGINX, Linkerd, Traefik, and Envoy. Fully managed solutions include SmartStack (built on HAProxy) and Istio (built on Envoy and now also supporting Linkerd). What follows is a short description of Lyft’s transition from a monolithic application to a complete service mesh architecture built on top of Envoy. This is by no means the only service mesh success story, but it’s one I am familiar with (I am the creator of Envoy) and will hopefully provide some flavor to the generic service mesh architecture description that most of this chapter has endeavored to describe.
-->

<a id="ref-ch26.html4"></a>尽管 Service Mesh 概念最近才在微服务社区中获得青睐，但已经有几种相互竞争的解决方案和大型部署。代理解决方案包括 HAProxy、Nginx、Linkerd、Traefik 和 Envoy。完全托管的解决方案包括 SmartStack（基于 HAProxy）和 Istio（基于 Envoy 构建，现在还支持 Linkerd）。以下是对 Lyft 从单片应用程序到构建在 Envoy 之上的完整服务网格架构的过渡的简短描述。这绝不是唯一的服务网格成功故事，但它是我熟悉的一个（我是 Envoy 的创建者），并希望为本章的大部分内容提供一些通用的服务网格架构描述。

<!-- English original
<a id="ref-origin_and_development_of_envoy_at_lyft"></a>
-->

<a id="ref-origin_and_development_of_envoy_at_lyft"></a>

<!-- English original
### The Origin and Development of Envoy at Lyft
-->

### Lyft 的 Envoy：起源与演进

<!-- English original
<a id="ref-idm45637749976952"></a><a id="ref-idm45637749981512"></a><a id="ref-idm45637749980120"></a>By early 2015, Lyft had a primarily monolithic PHP application backed by MongoDB along with tens of microservices written in Python. The application at that time was deployed in a single region within AWS. Lyft had decided to make the jump to a microservice architecture for the same reasons that almost everyone else does: decoupling and increased agility. However, early attempts at decomposition were not going well, primarily due to all of the reasons already laid out in this chapter. <em>The network is inherently unreliable</em>. Lyft developers were having a tremendous amount of trouble debugging network failures and tail latency issues. In some cases, planned services were aborted and more features were added to the monolith because the network was deemed too unreliable to support the workloads. It’s important to also note that Lyft does not currently have an SRE-like job title; all developers are expected to operate their services at a high level of reliability. (The industry move toward DevOps is extremely interesting and worthy of its own chapter; I touch on some of the implications as it relates to Lyft’s service mesh migration in a few moments.)
-->

<a id="ref-idm45637749976952"></a><a id="ref-idm45637749981512"></a><a id="ref-idm45637749980120"></a>到 2015 年初，Lyft 拥有一个主要由 MongoDB 支持的单片 PHP 应用程序以及数十个用 Python 编写的微服务。当时的应用程序部署在 AWS 中的单个区域中。Lyft 决定跳转到微服务架构，原因与几乎所有其他人一样：脱钩和提高敏捷性。然而，早期的分解尝试并不顺利，主要是由于本章中已经列出的所有原因。<em>网络本质上是不可靠的</em>。Lyft 开发人员在调试网络故障和尾延迟问题时遇到了大量的麻烦。在某些情况下，计划中的服务被中止，并添加了更多功能，因为该网络被认为太不可靠而无法支持工作负载。还需要注意的是，Lyft 目前没有类似 SRE 的职位。所有开发人员都应以高可靠性运行他们的服务。（行业向 DevOps 的发展非常有趣，值得自己的章节；我稍后谈到与 Lyft 的服务网格迁移有关的一些影响。）

<!-- English original
Envoy began development in the same early 2015 timeframe. The goal of the project was to build a very high-performance network substrate that Lyft developers trusted and would ultimately be fully transparent. This did not happen overnight. Envoy was first deployed at Lyft as an edge proxy to replace and enhance the existing AWS ELB fleet. Immediately, the enhanced observability and protocol support proved to be immensely valuable for triaging and debugging product issues.
-->

Envoy 于 2015 年初开始开发。该项目的目标是构建一个非常高性能的网络基板，Lyft 开发人员信任并最终将完全透明。这不是一夜之间发生的。Envoy 最初被部署在 Lyft 作为边缘代理，以替换和增强现有的 AWS ELB 机队。立即，增强的可观测性和协议支持对于分类和调试产品问题非常有价值。

<!-- English original
After the deployment of Envoy as Lyft’s edge proxy, the development effort moved on to helping with MongoDB stability. We added a Binary JSON (BSON) parser that can inspect MongoDB traffic as well as a raw TCP proxy that could help with limiting the number of connections between our application and the database. Later, we added global rate-limiting support between our applications and the database. Envoy allowed these enhancements to be immediately provided across all of our application stacks without modification.
-->

在部署 Envoy 作为 Lyft 的边缘代理之后，开发工作继续帮助 MongoDB 稳定性。我们添加了一个二进制 JSON (BSON) 解析器，它可以检查 MongoDB 流量以及一个原始 TCP 代理，它可以帮助限制我们的应用程序和数据库之间的连接数量。后来，我们在应用程序和数据库之间添加了全局限速支持。Envoy 允许在我们所有的应用程序堆栈中立即提供这些增强功能，而无需修改。

<!-- English original
Over time, Envoy was deployed as a sidecar alongside every application at Lyft. During this time, we removed all internal centralized load balancers, built an eventually consistent service discovery system and API, and deployed a dense HTTP/2 mesh between all Envoys. The presence of the service mesh unlocks a tremendous number of features for Lyft developers, all of which have already been described in this chapter.
-->

随着时间的推移，Envoy 被部署为 Lyft 的每个应用程序的 Sidecar。在此期间，我们删除了所有内部集中式负载均衡器，构建了最终一致的服务发现系统和 API，并在所有 Envoys 之间部署了密集的 HTTP/2 网格。服务网格的存在为 Lyft 开发人员解锁了大量功能，本章已经描述了所有这些功能。

<!-- English original
How Lyft configures and operates Envoy has also evolved over time. Originally, all configurations were handwritten and deployed alongside the binary via an eventually consistent deploy process and using Salt. Over time this switched to templated and partially machine-generated configurations using Python and Jinja. As of this writing, Lyft (and most other users of Envoy) is moving toward a fully centralized configuration system supported by a complete set of <em>discovery</em> APIs.
-->

Lyft 配置和运营 Envoy 的方式也随着时间的推移而发展。最初，所有配置都是通过最终一致的部署流程和使用 Salt 与二进制文件一起手写和部署的。随着时间的推移，这会使用 Python 和 Jinja 切换到模板化和部分机器生成的配置。在撰写本文时，Lyft（以及 Envoy 的大多数其他用户）正在转向由一组 <em>Discovery</em> API 支持的完全集中式配置系统。

<!-- English original
The net result of deploying Envoy at Lyft has been that <em>developers no longer consider the network when building applications</em>. When network problems do occur, developers have the tooling in place to help discover and remediate the issue quickly. The networking substrate deployed at Lyft has increased developer productivity, increased overall success rate, and decreased Mean Time to Recovery (MTTR) during incidents.
-->

在 Lyft 部署 Envoy 的最终结果是 <em>开发人员在构建应用程序时不再考虑网络</em>。当网络问题确实发生时，开发人员就可以使用工具来帮助快速发现和修复问题。Lyft 部署的网络基板提高了开发人员的生产力、提高了整体成功率，并减少了事件期间的平均恢复时间 (MTTR)。

<!-- English original
<a id="ref-operating_envoy_at_lyft"></a>
-->

<a id="ref-operating_envoy_at_lyft"></a>

<!-- English original
### Operating Envoy at Lyft
-->

### Lyft 如何运维 Envoy

<!-- English original
<a id="ref-ch26.html5"></a><a id="ref-ch26.html6"></a><a id="ref-ch26.html7"></a>As I already described, for better or worse Lyft does not have an SRE-like job title. Instead, all developers are expected to be reliability engineers as well. I lead the network team at Lyft, and in addition to developing Envoy we also operate it. Although I have strong opinions about the emergence of DevOps culture in general (out of scope for this chapter), for a system component such as Envoy, I think having the developers of the system also operate it has been a forcing function toward making sure the service mesh truly lives up to the hype of creating a transparent network. In the following subsections, I briefly summarize a few of the more interesting learnings in this regard.
-->

<a id="ref-ch26.html5"></a><a id="ref-ch26.html6"></a><a id="ref-ch26.html7"></a>正如我已经描述的，无论好坏，Lyft 没有类似 SRE 的职位。相反，所有开发人员也应该是可靠性工程师。我领导 Lyft 的网络团队，除了开发 Envoy 之外，我们还运营它。虽然我对 DevOps 文化的出现有很强的意见（超出本章的范围），但对于 Envoy 等系统组件，我认为让系统的开发人员也运行它是确保服务网格真正符合创建透明度的炒作的强制功能。网络。在以下小节中，我简要总结了这方面的一些更有趣的学习。

<!-- English original
<a id="ref-operational_learnings"></a>
-->

<a id="ref-operational_learnings"></a>

<!-- English original
#### Operational learnings
-->

#### 操作学习

<!-- English original
**<dfn>Automated creation of default dashboards, traces, logs, and alarms</dfn>**
-->

**<dfn>自动创建默认仪表板、跟踪、日志和告警</dfn>**

<!-- English original
<a id="ref-idm45637749966952"></a>At Lyft, we have machine created dashboards for every service that includes Envoy-related stats, logging, and tracing. Off of this data, we automatically create alarms for each service. This creates an operational baseline for every service, which makes it much easier to dive in and begin debugging issues. Additionally, we have a service-to-service dashboard that allows the user to select both the egress and ingress service from drop-down lists and immediately see pertinent statistics for that hop. Finally, we have a “global” Envoy dashboard, which aggregates service mesh-wide statistics into a single place and allows trivial inspection of system-wide health.
-->

<a id="ref-idm45637749966952"></a>在 Lyft，我们为每个服务创建了仪表板，其中包括与 Envoy 相关的统计数据、日志记录和跟踪。关闭这些数据，我们会自动为每个服务创建告警。这为每个服务创建了一个操作基线，这使得深入并开始调试问题变得更加容易。此外，我们有一个服务到服务的仪表板，允许用户从下拉列表中选择出口和入口服务，并立即查看该跳跃的相关统计信息。最后，我们有一个“全局”Envoy 仪表板，它将服务网格范围的统计数据聚合到一个地方，并允许对系统范围的健康状况进行微不足道的检查。

<!-- English original
**<dfn>Documentation</dfn>**
-->

**<dfn>文档</dfn>**

<!-- English original
<a id="ref-idm45637749952888"></a>I can’t state enough how important documentation is and how much we underinvest in it within the industry. Documentation is even more important in a DevOps environment; although we expect all developers to be reliability engineers, in reality the base of knowledge in the field varies greatly. My team spends a tremendous amount of time helping debug system-wide issues, and without quality documentation that we can point developers to, we would be overrun. This primarily equates to an entire set of Lyft internal Envoy documentation about Lyft-specific dashboards, alarms, runbooks, FAQs, configuration guides, and so on, which are more specific than the public Envoy documentation and more accessible to developers without networking experience.
-->

<a id="ref-idm45637749952888"></a>我无法说明文档的重要性以及我们在行业中的投资不足。在 DevOps 环境中，文档更为重要；尽管我们希望所有开发人员都是可靠性工程师，但实际上该领域的知识基础差异很大。我的团队花费大量时间帮助调试系统范围的问题，如果没有我们可以指出的高质量文档，我们就会被超越。这主要等同于一整套关于 Lyft 特定的仪表板、告警、运行手册、常见问题解答、配置指南等的 Lyft 内部 Envoy 文档，这些文档比公共 Envoy 文档更具体，并且开发人员更容易访问没有网络经验的开发人员。

<!-- English original
**<dfn>Templated configuration generation</dfn>**
-->

**<dfn>模板化配置生成</dfn>**

<!-- English original
Envoy configuration is extremely complex. We allow development teams at Lyft the flexibility to alter only a tiny portion of it via templates that the network team controls. This allows there to be consistency for most of the system, making it easier to understand in aggregate, while still allowing local flexibility where appropriate (e.g., custom circuit-breaking settings per service).
-->

Envoy 配置非常复杂。我们允许 Lyft 的开发团队通过网络团队控制的模板仅更改其中的一小部分。这使得大多数系统的一致性，使总体上更容易理解，同时仍然允许在适当的情况下进行本地灵活性（例如，每个服务的自定义断路设置）。

<!-- English original
**<dfn>Hot restart for easy roll-forward and rollback</dfn>**
-->

**<dfn>热重启，便于滚动和回滚</dfn>**

<!-- English original
Lyft, like many organizations, does not currently have access to an immutable container deployment system in production. Envoy has robust “hot restart” functionality, which means that it can be fully restarted, including both configuration and binary, without dropping any connections. This allows us to deploy and roll back quickly and easily.
-->

与许多组织一样，Lyft 目前无法访问生产中的不可变容器部署系统。Envoy 具有强大的“热重启”功能，这意味着它可以完全重新启动，包括配置和二进制，而不会丢弃任何连接。这使我们能够快速轻松地部署和回滚。

<!-- English original
**<dfn>Administration endpoint for on-node debugging</dfn>**
-->

**<dfn>用于节点调试的管理端点</dfn>**

<!-- English original
Envoy provides a robust set of local administration endpoints that are designed to be human readable and easy to interact with. Although it’s nice to aim to never have to log into a host and look at something, in reality reliability engineers do this all the time, and having easy access to runtime information is critical for operational agility.
-->

Envoy 提供了一组强大的本地管理端点，这些端点旨在易于与人为可读且易于交互。尽管目标是永远不必登录主机并查看某些东西是很好的，但实际上可靠性工程师一直在这样做，并且轻松访问运行时信息对于操作敏捷性至关重要。

<!-- English original
<a id="ref-development_learnings"></a>
-->

<a id="ref-development_learnings"></a>

<!-- English original
#### Development learnings
-->

#### 发展学习

<!-- English original
**<dfn>Decoupled sidecar deploy process</dfn>**
-->

**<dfn>去耦的 Sidecar 部署过程</dfn>**

<!-- English original
<a id="ref-idm45637749962824"></a>To truly realize the benefits of the sidecar proxy model in terms of development agility, we allow Envoy to be deployed fully through staging, canary, and production independent of every application. This allows us to roll out new features, fixes, and debugging tools independent of the application deploy process.
-->

<a id="ref-idm45637749962824"></a>为了真正实现 Sidecar 代理模型在开发敏捷性方面的好处，我们允许 Envoy 完全部署在各个应用程序的分期、金丝雀和生产环境中。这使我们能够独立于应用程序部署流程推出新的功能、修复和调试工具。

<!-- English original
<a id="ref-technical_learnings"></a>
-->

<a id="ref-technical_learnings"></a>

<!-- English original
#### Technical learnings
-->

#### 技术学习

<!-- English original
**<dfn>Address resolution protocol (ARP) tables</dfn>**
-->

**<dfn>地址解析协议 (ARP) 表</dfn>**

<!-- English original
<a id="ref-idm45637749955288"></a><a id="ref-idm45637749960440"></a>Why am I bringing up ARP? This is the most interesting bug that we faced when deploying Envoy at Lyft and something any large service mesh deployment will need to be aware of. ARP is the process by which IP addresses are converted into next-hop MAC addresses (L3 to L2). Kernels contain an ARP cache, which stores the most recently used mappings. In general, any thrashing in this cache will lead to horrendous performance because re-resolution will need to occur repeatedly as cache entries are flushed. The kernel cache size typically defaults to a relatively small value that is tuned for traditional IP-based networks in which the number of immediate L2 neighbors that a node talks to is small. <em>This is not necessarily true for a service mesh!</em> Some modern network designs utilize large and flat L3 IP subnets. In these designs, if a host can communicate with any other host in the subnet (especially if not using intermediate load balancers), the number of neighbors might be large. At Lyft, we had to increase the default size of the per-node ARP cache to account for this reality. On Linux this involves tuning kernel parameters such as `net.ipv4.neigh.default.gc_thresh1` (and other related values). Other operating systems have similar settings.
-->

<a id="ref-idm45637749955288"></a><a id="ref-idm45637749960440"></a>我为什么要提起 ARP？这是我们在 Lyft 部署 Envoy 时遇到的最有趣的错误，以及任何大型 Service Mesh 部署都需要注意的问题。ARP 是将 IP 地址转换为下一跳 MAC 地址（L3 到 L2）的过程。内核包含一个 ARP 缓存，它存储最近使用的映射。通常，此缓存中的任何抖动都会导致可怕的性能，因为在缓存条目被刷新时需要重复进行重新分辨率。内核高速缓存大小通常默认为相对较小的值，该值针对节点所通信的直接 L2 邻居的数量较少的传统基于 IP 的网络进行调整。<em>这对于服务网格来说不一定是正确的！</em> 一些现代网络设计使用大而扁平的 L3 IP 子网。在这些设计中，如果主机可以与子网中的任何其他主机通信（尤其是如果不使用中间负载均衡器），则邻居数量可能很大。在 Lyft，我们必须增加每个节点 ARP 缓存的默认大小来解释这一现实。在 Linux 上，这涉及调整内核参数，例如 `net.ipv4.neigh.default.gc_thresh1`（和其他相关值）。其他操作系统也有类似的设置。

<!-- English original
**<dfn>File descriptor limits</dfn>**
-->

**<dfn>文件描述符限制</dfn>**

<!-- English original
Somewhat related to ARP table size, it’s also important that the sidecar proxy be allowed to create a large number of file descriptors because the proxy will end up creating a large number of mesh connections. Additionally, and primarily based on one extremely bad production outage, Envoy treats a failure to create a file descriptor the same as an out-of-memory (OOM) condition: a fatal crashing error. At runtime, exhausting the number of allowed file descriptors can be extremely difficult to diagnose. Making the condition (which should never happen, given proper configuration) a fatal error leads to greater visibility into a serious problem and ultimately greater reliability.
-->

与 ARP 表大小相关，允许 Sidecar 代理创建大量文件描述符也很重要，因为代理最终将创建大量网格连接。此外，Envoy 主要基于一个极其糟糕的生产中断，将无法创建与内存不足 (OOM) 条件相同的文件描述符：致命的崩溃错误。在运行时，用尽允许的文件描述符的数量可能非常难以诊断。使条件（在适当的配置下，这不应该发生）一个致命的错误会导致对严重问题的可见性更大，并最终提高可靠性。

<!-- English original
Overall, the deployment and operation of a service mesh via Envoy at Lyft has been relatively smooth given the focus on incremental delivery, ease of operations, and the points that we just discussed<a id="ref-idm45637749930552"></a><a id="ref-idm45637749931304"></a><a id="ref-idm45637749929128"></a>.<a id="ref-idm45637749936312"></a>
-->

总体而言，考虑到增量交付、操作的便利性以及我们刚刚讨论的要点<a id="ref-idm45637749930552"></a><a id="ref-idm45637749931304"></a><a id="ref-idm45637749929128"></a>，通过 Envoy 在 Lyft 部署和操作服务网格相对顺畅。<a id="ref-idm45637749936312"></a>

<!-- English original
<a id="ref-future_of_the_service_mesh"></a>
-->

<a id="ref-future_of_the_service_mesh"></a>

<!-- English original
## The Future of the Service Mesh
-->

## 服务网格的未来

<!-- English original
Service mesh development across both sidecar proxies as well as management systems is going to see a large amount of investment over the next 5 to 10 years across both software vendors as well as the large cloud vendors. The benefits to application developers and reliability engineers are tremendous; after an engineer uses and operates a microservice built on top of a well-functioning service mesh, it is very unlikely that they will ever want to deploy an application without one again. The benefits obtained for free are too large.<a id="ref-idm45637749927464"></a><a id="ref-idm45637749926152"></a>
-->

未来 5 到 10 年，Sidecar 代理和管理系统的服务网格开发将在软件供应商和大型云供应商中获得大量投资。对应用程序开发人员和可靠性工程师的好处是巨大的；在一名工程师使用并操作建立在功能良好的服务网格之上的微服务之后，他们不太可能想要在没有一个应用程序的情况下部署一个应用程序。免费获得的好处太大了。<a id="ref-idm45637749927464"></a><a id="ref-idm45637749926152"></a>

<!-- English original
<a id="ref-recommended_reading-id00008"></a>
-->

<a id="ref-recommended_reading-id00008"></a>

<!-- English original
## Further Reading
-->

## 延伸阅读

<!-- English original
- [Envoy proxy](https://www.envoyproxy.io/)
- [“Service mesh data plane vs. control plane”](https://medium.com/@mattklein123/service-mesh-data-plane-vs-control-plane-2774e720f7fc)
- [Istio service mesh](https://istio.io/)
- [“Lyft’s Envoy dashboards”](https://blog.envoyproxy.io/lyfts-envoy-dashboards-5c91738816b1?gi=8f2449271a3d)
- [“The universal data plane API”](https://blog.envoyproxy.io/the-universal-data-plane-api-d15cec7a)
- [“Microservices Patterns With Envoy Sidecar Proxy: The series”](http://blog.christianposta.com/microservices/00-microservices-patterns-with-envoy-proxy-series/)
- [“Introduction to modern network load balancing and proxying”](https://blog.envoyproxy.io/introduction-to-modern-network-load-balancing-and-proxying-a57f6ff80236)
- [“Embracing eventual consistency in SoA networking”](https://blog.envoyproxy.io/embracing-eventual-consistency-in-soa-networking-32a5ee5d443d)
-->

- [使者代理](https://www.envoyproxy.io/)
- [“服务网格数据平面与控制平面”](https://medium.com/@mattklein123/service-mesh-data-plane-vs-control-plane-2774e720f7fc)
- [Istio 服务网格](https://istio.io/)
- [“Lyft 的 Envoy 仪表板”](https://blog.envoyproxy.io/lyfts-envoy-dashboards-5c91738816b1?gi=8f2449271a3d)
- [“通用数据平面 API”](https://blog.envoyproxy.io/the-universal-data-plane-api-d15cec7a)
- [“Envoy Sidecar Proxy 的微服务模式：系列”](http://blog.christianposta.com/microservices/00-microservices-patterns-with-envoy-proxy-series/)
- [“现代网络负载均衡和代理介绍”](https://blog.envoyproxy.io/introduction-to-modern-network-load-balancing-and-proxying-a57f6ff80236)
- [“在 SOA 网络中拥抱最终的一致性”](https://blog.envoyproxy.io/embracing-eventual-consistency-in-soa-networking-32a5ee5d443d)

<!-- English original
<a id="ref-idm45637749917128"></a>
-->

<a id="ref-idm45637749917128"></a>

<!-- English original
## Bio
-->

## 贡献者经历

<!-- English original
Matt Klein is a software engineer at Lyft and the creator of Envoy. Matt has been working on operating systems, virtualization, distributed systems, and networking, and making systems easy to operate, for more than 15 years across a variety of companies. Some highlights include leading the development of Twitter’s C++ L7 edge proxy and working on high-performance computing and networking in Amazon’s EC2.
-->

Matt Klein 是 Lyft 的软件工程师，也是 Envoy 的创建者。Matt 一直致力于操作系统、虚拟化、分布式系统和网络，并使系统易于操作，在各种公司中超过 15 年。一些亮点包括引领 Twitter 的 C++ L7 边缘代理的开发以及在亚马逊的 EC2 中进行高性能计算和网络。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch29ftnref1"></a><sup>[1](#ref-ch29ftnref1-marker)</sup> “New” is used here in a very loose sense. Nothing is really ever new in computing. Service meshes have origins going all the way back to mainframes and Enterprise Service Buses (ESBs).
-->

<a id="ref-ch29ftnref1"></a><sup>[1](#ref-ch29ftnref1-marker)</sup> “新”在这里以非常松散的意义使用。在计算中，没有什么是真正的新事物。服务网格的起源一直回到大型机和企业服务总线 (ESB)。

<!-- English original
<a id="ref-ch29ftnref2"></a><sup>[2](#ref-ch29ftnref2-marker)</sup> The writings of Martin Fowler ([<em>https://martinfowler.com/microservices/</em>](https://martinfowler.com/microservices/)) are probably the most well known on this topic.
-->

<a id="ref-ch29ftnref2"></a><sup>[2](#ref-ch29ftnref2-marker)</sup> Martin Fowler ([<em>https://martinfowler.com/microservices/</em>](https://martinfowler.com/microservices/)) 的著作可能是该主题中最知名的。

<!-- English original
<a id="ref-ch29ftnref3"></a><sup>[3](#ref-ch29ftnref3-marker)</sup> The typical solution to this problem is to install a high-performance proxy such as HAProxy alongside the application. This pattern has been used for many years, and in some sense, it can be considered a precursor to the full-service mesh.
-->

<a id="ref-ch29ftnref3"></a><sup>[3](#ref-ch29ftnref3-marker)</sup> 解决此问题的典型解决方案是在应用程序旁边安装高性能代理（例如 HAProxy）。这种模式已经使用了很多年，在某种意义上，它可以被认为是全方位服务网格的前身。
