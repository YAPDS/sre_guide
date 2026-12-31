{
  "title": "第 11 章 负载管理",
  "heading": "第 11 章 负载管理",
  "weight": 20,
  "translationKey": "sre-workbook/11-managing-load",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch11.html",
  "previous": "10-postmortem-culture-learning-from-failure",
  "following": "12-introducing-non-abstract-large-system-design"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 11. Managing Load
-->

<!-- English original
<a id="ref-managing_load"></a>
-->

<a id="ref-managing_load"></a>

<!-- English original
<em>By Cooper Bethea, Gráinne Sheerin, Jennifer Mace, and Ruth King with Gary Luo and Gary O’Connor</em>
-->

<em>作者：Cooper Bethea, Gráinne Sheerin, Jennifer Mace, and Ruth King with Gary Luo and Gary O’Connor</em>

<!-- English original
No service is 100% available 100% of the time: clients can be inconsiderate, demand can grow fifty-fold, a service might crash in response to a traffic spike, or an anchor might pull up a transatlantic cable. There are people who depend upon your service, and as service owners, we care about our users. When faced with these chains of outage triggers, how can we make our infrastructure as adaptive and reliable as possible?
-->

没有哪项服务能时时刻刻保持 100% 的可用性。客户端可能不顾服务端的承受能力发送请求，需求可能增长到原来的 50 倍，流量突增可能压垮服务，一只船锚也可能钩起横跨大西洋的海底电缆。用户依赖我们提供的服务，作为服务负责人，我们关心他们的体验。面对这些可能引发服务中断的连锁反应，我们怎样才能让基础设施尽量灵活、可靠？

<!-- English original
This chapter describes Google’s approach to traffic management with the hope that you can use these best practices to improve the efficiency, reliability, and availability of your services. Over the years, we have discovered that there’s no single solution for equalizing and stabilizing network load. Instead, we use a combination of tools, technologies, and strategies that work in harmony to help keep our services reliable.
-->

本章介绍 Google 的流量管理方法，希望你可以使用这些最佳实践来提高服务的效率、可靠性和可用性。多年来，我们发现没有单一的解决方案可以平衡和稳定网络负载。相反，我们使用和谐工作的工具、技术和策略的组合，以帮助保持我们的服务的可靠性。

<!-- English original
Before we dive in to this chapter, we recommend reading the philosophies discussed in Chapters 19 ([“Load Balancing at the Frontend”](http://bit.ly/2LQ6TRQ)) and 20 ([“Load Balancing in the Datacenter”](http://bit.ly/2J4faDU)) of our first SRE book.
-->

在深入探讨本章之前，我们建议阅读第 19 章（[“前端负载均衡”](http://bit.ly/2LQ6TRQ)）和 20（[“数据中心负载均衡”](http://bit.ly/2J4faDU)）中讨论的哲学我们的第一本 SRE 书。

<!-- English original
<a id="ref-google_cloud_load_balancing"></a>
-->

<a id="ref-google_cloud_load_balancing"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Google Cloud Load Balancing
-->

## Google Cloud 负载均衡

<!-- English original
These days, most companies don’t develop and maintain their own global load balancing solutions, instead opting to use load balancing services from a larger public cloud provider.<a id="ref-ix_ldbal"></a><a id="ref-ix_GCLB"></a><a id="ref-idm140087955296608"></a> We’ll discuss Google Cloud Load Balancer (GCLB) as a concrete example of large-scale load balancing,<a id="ref-idm140087955291344"></a> but nearly all of the best practices we describe also apply to other cloud providers’ load balancers.
-->

如今，大多数公司没有开发和维护自己的全球负载均衡解决方案，而是选择使用更大的公共云提供商的负载均衡服务。<a id="ref-ix_ldbal"></a><a id="ref-ix_GCLB"></a><a id="ref-idm140087955296608"></a> 我们将讨论 Google Cloud Load Balancer (GCLB) 作为大规模负载均衡的具体示例，<a id="ref-idm140087955291344"></a> 但我们描述的几乎所有最佳实践也适用于其他云提供商的负载均衡器。

<!-- English original
Google has spent the past 18 years building infrastructure to make our services fast and reliable. Today we use these systems to serve YouTube, Maps, Gmail, Search, and many other products and services. GCLB is our publicly consumable global load balancing solution, and is the externalization of one of our internally developed global load balancing systems.
-->

Google 在过去 18 年中一直在构建基础设施，以使我们的服务快速可靠。今天，我们使用这些系统来为 YouTube、地图、Gmail、搜索和许多其他产品和服务提供服务。GCLB 是我们公开消耗的全球负载均衡解决方案，是我们内部开发的全球负载均衡系统之一的外部化。

<!-- English original
This section describes the components of GCLB and how they work together to serve user requests. We trace a typical user request from its creation to delivery at its destination. The Niantic [Pokémon GO](#ref-case_study_1_pokeacutemon_go_on_gclb) case study provides a concrete implementation of GCLB in the real world.
-->

本节介绍 GCLB 的组件以及它们如何协同服务用户请求。我们追踪从创建到目的地交付的典型用户请求。Niantic [Pokémon GO](#ref-case_study_1_pokeacutemon_go_on_gclb) 案例研究提供了 GCLB 在现实世界中的具体实现。

<!-- English original
[Chapter 19](http://bit.ly/2LQ6TRQ) of our first SRE book described how DNS-based load balancing is the simplest and most effective way to balance load before the user’s connection even starts. We also discussed an endemic problem of this approach: it relies on client cooperation to properly expire and refetch DNS records. For this reason, GCLB does not use DNS load balancing.
-->

[我们的第一本 SRE 书的第 19](http://bit.ly/2LQ6TRQ) 章描述了基于 DNS 的负载均衡如何在用户连接开始之前平衡负载的最简单和最有效的方法。我们还讨论了这种方法的一个地方性问题：它依赖于客户端的合作来正确过期和重新获取 DNS 记录。因此，GCLB 不使用 DNS 负载均衡。

<!-- English original
Instead, we use <em>anycast</em>, a method for sending clients to the closest cluster without relying on DNS geolocation. <a id="ref-idm140087955280576"></a>Google’s global load balancer knows where the clients are located and directs packets to the closest web service, providing low latency to users while using a single [virtual IP (VIP)](http://bit.ly/2kFchKX). Using a single VIP means we can increase the time to live (TTL) of our DNS records, which further reduces latency.
-->

相反，我们使用 <em>Anycast</em>，一种将客户端发送到最近集群的方法，而无需依赖 DNS 地理位置。<a id="ref-idm140087955280576"></a>Google 的全局负载均衡器知道客户端的位置，并将数据包定向到最近的 Web 服务，在使用单个 [虚拟 IP (VIP)](http://bit.ly/2kFchKX) 时为用户提供低延迟。使用单个 VIP 意味着我们可以增加 DNS 记录的生存时间（TTL），这进一步减少了延迟。

<!-- English original
<a id="ref-anycast"></a>
-->

<a id="ref-anycast"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Anycast
-->

### 任播

<!-- English original
Anycast is a network addressing and <a id="ref-idm140087955281856"></a>routing methodology.<a id="ref-idm140087955283632"></a> It routes<a id="ref-idm140087955278512"></a> datagrams from a single sender to the topologically nearest node in a group of potential receivers, which are all identified by the same destination IP address. Google announces IPs via [Border Gateway Protocol (BGP)](http://bit.ly/2J5GyBi) from multiple points in our network.<a id="ref-idm140087955276176"></a> We rely on the BGP routing mesh to deliver packets from a user to the closest frontend location that can terminate a transmission control protocol (TCP) session.<a id="ref-idm140087955276752"></a> This deployment eliminates the problems of unicast IP proliferation and finding the closest frontend for a user. Two main issues remain:
-->

anycast 是一种网络寻址和<a id="ref-idm140087955281856"></a>路由方法。<a id="ref-idm140087955283632"></a> 它将<a id="ref-idm140087955278512"></a> 数据报从单个发送器发送到一组潜在接收器中的拓扑最近的节点，这些接收器都由相同的目标 IP 地址标识。Google 通过 [边界网关协议（BGP）](http://bit.ly/2J5GyBi)从我们网络中的多个点宣布 IPS。<a id="ref-idm140087955276176"></a> 我们依靠 BGP 路由网格将数据包从用户传递到可以终止传输控制协议（TCP） 会话的最近的前端位置。<a id="ref-idm140087955276752"></a> 该部署消除了单播 IP 扩散的问题，并为用户找到了最近的前端。还有两个主要问题：

<!-- English original
- Too many nearby users can overwhelm a frontend site.
- BGP route calculation might reset connections.
-->

- 太多附近的用户可能会压倒前端站点。
- BGP 路由计算可能会重置连接。

<!-- English original
Consider an ISP that frequently recalculates its BGP routes such that one of its users prefers either of two frontend sites. Each time the BGP route “flaps,” all in-progress TCP streams are reset as the unfortunate user’s packets are directed to a new frontend with no TCP session state. To address these problems, we have leveraged our connection-level<a id="ref-idm140087955273456"></a> load balancer, Maglev (described shortly), to cohere TCP streams even when routes flap. We refer to this technique as <em>stabilized anycast</em>.
-->

考虑一个经常重新计算其 BGP 路由的 ISP，以便其用户之一更喜欢两个前端站点中的任何一个。每次 BGP 路由“Flaps”时，所有正在进行的 TCP 流都会被重置，因为不幸的用户的数据包被定向到没有 TCP 会话状态的新前端。为了解决这些问题，我们利用我们的连接级<a id="ref-idm140087955273456"></a> 负载均衡器（简称），即使在路由襟翼时也能统一 TCP 流。我们将这种技术称为 <em>稳定的 Anycast</em>。

<!-- English original
<a id="ref-stabilized_anycast"></a>
-->

<a id="ref-stabilized_anycast"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
#### Stabilized anycast
-->

#### 稳定化任播

<!-- English original
As shown in [Figure 11-1](#ref-stabilized_anycast-id00059), Google implements stabilized anycast using Maglev, our custom load balancer.<a id="ref-idm140087955264672"></a><a id="ref-idm140087955265984"></a><a id="ref-idm140087955262320"></a> To stabilize anycast, we provide each Maglev machine with a way to map client IPs to the closest Google frontend site. Sometimes Maglev processes a packet destined for an anycast VIP for a client that is closer to another frontend site. In this case, Maglev forwards that packet to another Maglev on a machine located at the closest frontend site for delivery. The Maglev machines at the closest frontend site then simply treat the packet as they would any other packet, and route it to a local backend.
-->

如[图 11-1](#ref-stabilized_anycast-id00059)所示，Google 使用我们的自定义负载均衡器 Maglev 实现了稳定的 Anycast。<a id="ref-idm140087955264672"></a><a id="ref-idm140087955265984"></a><a id="ref-idm140087955262320"></a> 为了稳定任播，我们为每台 Maglev 机器提供了一种将客户端 IP 映射到最近的 Google 前端站点的方法。有时，Maglev 流会为更接近另一个前端站点的客户端处理发往任播 VIP 的数据包。在这种情况下，Maglev 将该数据包转发到位于最近前端站点的机器上的另一个 Maglev 进行交付。最接近前端站点的 Maglev 机器然后像处理任何其他数据包一样简单地处理数据包，并将其路由到本地后端。

<!-- English original
<a id="ref-stabilized_anycast-id00059"></a>
-->

<a id="ref-stabilized_anycast-id00059"></a>

<!-- English original
![Stabilized anycast](assets/tsrw_1101.png)
-->

![稳定化任播](assets/tsrw_1101.png)

<!-- English original
<em>Figure 11-1. Stabilized anycast</em>
-->

<em>图 11-1　稳定的任播</em>

<!-- English original
<a id="ref-maglev"></a>
-->

<a id="ref-maglev"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Maglev
-->

### Maglev

<!-- English original
[Maglev](http://bit.ly/2LcdhBw), shown in [Figure 11-2](#ref-maglev-id00060), is Google’s custom distributed packet-level load balancer. <a id="ref-idm140087955254368"></a><a id="ref-idm140087955252784"></a>An integral part of our cloud architecture, Maglev machines manage incoming traffic to a cluster. They provide stateful TCP-level load balancing across our frontend servers. Maglev differs from other traditional hardware load balancers in a few key ways:
-->

[Maglev](http://bit.ly/2LcdhBw), 显示在[图 11-2](#ref-maglev-id00060)，是 Google 的自定义分布式数据包级负载均衡器。<a id="ref-idm140087955254368"></a><a id="ref-idm140087955252784"></a>作为我们云架构不可分割的一部分，Maglev 机器管理到集群的传入流量。它们在我们的前端服务器上提供有状态的 TCP 级负载均衡。Maglev 与其他传统硬件负载均衡器在以下几个关键方面有所不同：

<!-- English original
- All packets destined for a given IP address can be evenly spread across a pool of Maglev machines<a id="ref-idm140087955248656"></a> via [Equal-Cost Multi-Path (ECMP) forwarding](http://bit.ly/2H9vYDr). This enables us to boost Maglev capacity by simply adding servers to a pool. Spreading packets evenly also enables Maglev redundancy to be modeled as <em>N</em> + 1, enhancing availability and reliability over traditional load balancing systems (which typically rely on active/passive pairs to give 1 + 1 redundancy).
- Maglev is a Google custom solution. We control the system end-to-end, which allows us to experiment and iterate quickly.
- Maglev runs on commodity hardware in our datacenters, which greatly simplifies deployment.
-->

- 发往同一 IP 地址的所有数据包都可以在一组 Maglev 服务器<a id="ref-idm140087955248656"></a>之间通过[等价多路径（ECMP）转发](http://bit.ly/2H9vYDr)均匀分配。因此，只需向服务器池中添加机器就能提高 Maglev 的处理能力。均匀分配数据包也让 Maglev 可以采用 <em>N</em> + 1 冗余模式。传统负载均衡系统通常依靠主备双机实现 1 + 1 冗余，相比之下，Maglev 的可用性和可靠性都更高。
- Maglev 是一个 Google 自定义解决方案。我们控制端到端的系统，这使我们能够快速进行实验和迭代。
- Maglev 在我们数据中心的商品硬件上运行，极大地简化了部署。

<!-- English original
<a id="ref-maglev-id00060"></a>
-->

<a id="ref-maglev-id00060"></a>

<!-- English original
![Maglev](assets/tsrw_1102.png)
-->

![Maglev](assets/tsrw_1102.png)

<!-- English original
<em>Figure 11-2. Maglev</em>
-->

<em>图 11-2　Maglev</em>

<!-- English original
Maglev packet delivery uses <em>consistent hashing</em> and <em>connection tracking</em>. <a id="ref-idm140087955241776"></a><a id="ref-idm140087955240704"></a>These techniques coalesce TCP streams at our HTTP<a id="ref-idm140087955238544"></a> reverse proxies (also known as <em>Google Front Ends</em>, or <em>GFEs</em>), which terminate TCP sessions.<a id="ref-idm140087955236880"></a> Consistent hashing and connection tracking are key to Maglev’s ability to scale by packet rather than by number of connections. When a router receives a packet destined for a VIP hosted by Maglev, the router forwards the packet to any Maglev machine in the cluster through ECMP. When a Maglev receives a packet, it computes the packet’s 5-tuple hash<sup><a id="ref-ch11fn1-marker"></a>[1](#ref-ch11fn1)</sup> and looks up the hash value in its connection tracking table, which contains routing results for recent connections. If Maglev finds a match and the selected backend service is still healthy, it reuses the connection. Otherwise, Maglev falls back to consistent hashing to choose a backend. The combination of these techniques eliminates the need to share connection state among individual Maglev machines.
-->

Maglev 数据包传递使用 <em>一致性哈希</em> 和 <em>连接跟踪</em>。<a id="ref-idm140087955241776"></a><a id="ref-idm140087955240704"></a>这些技术在我们的 HTTP<a id="ref-idm140087955238544"></a> 反向代理（也称为 <em>Google 前端</em> 或 <em>GFES</em>）上合并 TCP 流终止 TCP 会话。<a id="ref-idm140087955236880"></a> 一致性哈希和连接跟踪是 Maglev 按数据包而不是按连接数量进行扩展的关键。当路由器接收到一个由 Maglev 托管的 VIP 的数据包时，路由器通过 ECMP 将数据包转发到集群中的任何 Maglev 机器。当 Maglev 接收到一个数据包时，它会计算数据包的 5 元组散列<sup><a id="ref-ch11fn1-marker"></a>[1](#ref-ch11fn1)</sup>，并在其连接跟踪表中查找哈希值，该表包含最近连接的路由结果。如果 Maglev 找到匹配项并且选定的后端服务仍然正常，它将重新使用连接。否则，Maglev 会回到一致性哈希来选择后端。这些技术的组合消除了在各个 Maglev 机器之间共享连接状态的需要。

<!-- English original
<a id="ref-global_software_load_balancer"></a>
-->

<a id="ref-global_software_load_balancer"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Global Software Load Balancer
-->

### 全局软件负载均衡器

<!-- English original
GSLB is Google’s Global Software <a id="ref-idm140087955227280"></a>Load Balancer. <a id="ref-idm140087955234592"></a><a id="ref-idm140087955233136"></a>It allows us to balance live user traffic between clusters so that we can match user demand to available service capacity, and so we can handle service failures in a way that’s transparent to users. As shown in [Figure 11-3](#ref-gslb), GSLB controls both the distribution of connections to GFEs and the distribution of requests to backend services.<a id="ref-idm140087955226304"></a> GSLB allows us to serve users from backends and GFEs running in different clusters. In addition to load balancing between frontends and backends, GSLB understands the health of backend services and can automatically drain traffic away from failed clusters.
-->

GSLB 是 Google 的全局软件<a id="ref-idm140087955227280"></a>负载均衡器。<a id="ref-idm140087955234592"></a><a id="ref-idm140087955233136"></a>它在集群间分配实时用户流量，使用户需求与可用服务容量相匹配，还能在用户无感知的情况下应对服务故障。如[图 11-3](#ref-gslb) 所示，GSLB 既控制连接如何分配给 GFE，也控制请求如何分配给后端服务。<a id="ref-idm140087955226304"></a>借助 GSLB，我们可以用运行在不同集群的后端和 GFE 为用户提供服务。除了在前端和后端之间均衡负载，GSLB 还了解后端服务的健康状况，能自动将流量从故障集群移走。

<!-- English original
<a id="ref-gslb"></a>
-->

<a id="ref-gslb"></a>

<!-- English original
![GSLB](assets/tsrw_1103.png)
-->

![GSLB](assets/tsrw_1103.png)

<!-- English original
<em>Figure 11-3. GSLB</em>
-->

<em>图 11-3　GSLB</em>

<!-- English original
<a id="ref-google_front_end"></a>
-->

<a id="ref-google_front_end"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Google Front End
-->

### Google 前端

<!-- English original
As shown in [Figure 11-4](#ref-gfe), the GFE sits between the outside world and various Google services (web search, image search, Gmail, etc.) and is frequently the first Google server a client HTTP(S) request<a id="ref-idm140087955220128"></a> encounters.<a id="ref-idm140087955218336"></a><a id="ref-idm140087955216416"></a> The GFE terminates the client’s TCP and SSL sessions and inspects the HTTP header and URL path to determine which backend service should handle the request. Once the GFE decides where to send the request, it reencrypts the data and forwards the request. For more information on how this encryption process works, see our whitepaper [“Encryption in Transit in Google Cloud”](http://bit.ly/2snyOR0).
-->

如[图 11-4](#ref-gfe)所示，GFE 位于外部世界和各种 Google 服务（网络搜索、图像搜索、Gmail 等）之间，并且经常是第一个客户端 HTTP 请求的 Google 服务器<a id="ref-idm140087955220128"></a> <a id="ref-idm140087955218336"></a><a id="ref-idm140087955216416"></a> GFE 终止客户端的 TCP 和 SSL 会话，并检查 HTTP 标头和 URL 路径以确定应该处理哪个后端服务。一旦 GFE 决定将请求发送到哪里，它就会重新加密数据并转发请求。有关此加密过程如何工作的更多信息，请参阅我们的白皮书 [“在 Google Cloud 中进行传输中的加密”](http://bit.ly/2snyOR0)。

<!-- English original
The GFE is also responsible for health-checking its backends. If a backend server returns a <em>negative acknowledgment</em> (“NACKs” the request) or times out health checks, GFEs stop sending traffic to the failed backend.<a id="ref-idm140087955212624"></a> We use this signal to update GFE backends without impacting uptime. By putting GFE backends into a mode in which they fail health checks while continuing to respond to in-flight requests, we can gracefully remove GFE backends from service without disrupting any user requests. We call this “lame duck” mode and we discuss it in more detail in [Chapter 20](http://bit.ly/2J4faDU) of the first SRE book.
-->

GFE 还负责对其后端进行健康检查。如果后端服务器返回 <em>否定确认</em>（“NACKs”请求）或超时健康检查，GFES 将停止向失败的后端发送流量。<a id="ref-idm140087955212624"></a> 我们使用此信号在不影响正常运行时间的情况下更新 GFE 后端。通过将 GFE 后端置于一种模式下，它们在继续响应飞行中请求时无法运行健康检查，我们可以优雅地从服务中删除 GFE 后端，而不会中断任何用户请求。我们称这种“跛脚鸭”模式，我们将在第一本 SRE 书的 [第 20](http://bit.ly/2J4faDU) 章中更详细地讨论它。

<!-- English original
<a id="ref-gfe"></a>
-->

<a id="ref-gfe"></a>

<!-- English original
![GFE](assets/tsrw_1104.png)
-->

![GFE](assets/tsrw_1104.png)

<!-- English original
<em>Figure 11-4. GFE</em>
-->

<em>图 11-4　GFE</em>

<!-- English original
The GFEs also maintain persistent sessions to all their recently active backends so that a connection is ready to use as soon as a request arrives. This strategy helps reduce latency for our users, particularly in scenarios when we use SSL to secure the connection between GFE and the backend.
-->

GFE 还为所有最近活动的后端维护持久会话，以便在请求到达时就可以使用连接。此策略有助于减少用户的延迟，特别是在我们使用 SSL 来保护 GFE 和后端之间的连接时的情况下。

<!-- English original
<a id="ref-gclb_low_latency"></a>
-->

<a id="ref-gclb_low_latency"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### GCLB: Low Latency
-->

### GCLB：低延迟

<!-- English original
Our network provisioning strategy aims to reduce end-user latency to our services. Because negotiating a secure connection via HTTPS requires<a id="ref-idm140087955206592"></a><a id="ref-idm140087955208480"></a> two network round trips between client and server, it’s particularly important that we minimize the latency of this leg of the request time. <a id="ref-idm140087955203616"></a>To this end, we extended the edge of our network to host Maglev and GFE. These components terminate SSL as close to the user as possible, then forward requests to backend services deeper within our network over long-lived encrypted connections.
-->

我们的网络供应策略旨在减少最终用户对我们服务的延迟。由于通过 HTTPS 协商安全连接需要<a id="ref-idm140087955206592"></a><a id="ref-idm140087955208480"></a> 客户端和服务器之间的两次网络往返行程，因此我们将请求时间的延迟时间降至最低非常重要。<a id="ref-idm140087955203616"></a>为此，我们将网络边缘扩展到托管 Maglev 和 GFE。这些组件终止 SSL 尽可能接近用户，然后通过长时间的加密连接将请求转发到更深的网络中的后端服务。

<!-- English original
We built GCLB atop this combined Maglev/GFE-augmented edge network. When customers create a load balancer, we provision an anycast VIP and program Maglev to load-balance it globally across GFEs at the edge of our network. GFE’s role is to terminate SSL, accept and buffer HTTP requests, forward those requests to the customer’s backend services, and then proxy the responses back to users. GSLB provides the glue between each layer: it enables Maglev to find the nearest GFE location with available capacity, and enables GFE to route requests to the nearest VM instance group with available capacity.
-->

我们在这个组合的 Maglev/GFE 增强边缘网络上构建了 GCLB。当客户创建负载均衡器时，我们会提供任播 VIP 和程序 Maglev 流，以在我们网络边缘的 GFE 中全球平衡其负载均衡。GFE 的作用是终止 SSL、接受和缓冲 HTTP 请求，将这些请求转发给客户的后端服务，然后将响应代理回给用户。GSLB 提供每层之间的粘合剂：它使 Maglev 能够找到具有可用容量的最近 GFE 位置，并使 GFE 能够将请求路由到具有可用容量的最近的 VM 实例组。

<!-- English original
<a id="ref-gclb_high_availability"></a>
-->

<a id="ref-gclb_high_availability"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### GCLB: High Availability
-->

### GCLB：高可用性

<!-- English original
In the interest of providing high availability to our customers, GCLB offers an availability SLA<sup><a id="ref-ch11fn2-marker"></a>[2](#ref-ch11fn2)</sup> of 99.99%. In<a id="ref-idm140087955200080"></a> addition, <a id="ref-idm140087955196688"></a>GCLB<a id="ref-idm140087955195136"></a> provides support tools that enable our customers to improve and manage the availability of their own applications. It’s useful to think of the load balancing system as a sort of traffic manager. During normal operation, GCLB routes traffic to the nearest backend with available capacity. When one instance of your service fails, GCLB detects the failure on your behalf and routes traffic to healthy instances.
-->

为了向我们的客户提供高可用性，GCLB 提供了 99.99% 的可用性 SLA<sup><a id="ref-ch11fn2-marker"></a>[2](#ref-ch11fn2)</sup>。在<a id="ref-idm140087955200080"></a> 中，<a id="ref-idm140087955196688"></a>GCLB<a id="ref-idm140087955195136"></a> 提供了支持工具，使我们的客户能够改进和管理他们自己的应用程序的可用性。将负载均衡系统视为一种流量管理器是很有用的。在正常运行期间，GCLB 将流量路由到具有可用容量的最近后端。当你的服务之一实例失败时，GCLB 会代表你检测到故障并将流量路由到健康实例。

<!-- English original
Canarying and gradual rollouts help GCLB maintain high availability.<a id="ref-idm140087955192272"></a> Canarying is one of our standard release procedures. As described in [Chapter 16](16-canarying-releases.md#ref-canarying_releases) this process involves deploying a new application to a very small number of servers, then gradually increasing traffic and carefully observing system behavior to verify that there are no regressions. This practice reduces the impact of any regressions by catching them early in the canary phase. If the new version crashes or otherwise fails health checks, the load balancer routes around it. If you detect a nonfatal regression, you can administratively remove the instance group from the load balancer without touching the main version of the application.
-->

金丝雀部署和逐步发布有助于 GCLB 保持高可用性。<a id="ref-idm140087955192272"></a> 金丝雀部署是我们的标准发布程序之一。如[第 16](16-canarying-releases.md#ref-canarying_releases)章所述，这个过程涉及将新应用部署到极少数服务器，然后逐渐增加流量并仔细观察系统行为以验证没有回归。这种做法通过在金丝雀阶段早期捕获任何回归来减少任何回归的影响。如果新版本崩溃或以其他方式失败，负载均衡器将在其周围路由。如果检测到非致命回归，你可以从负载均衡器中管理性地删除实例组，而无需触摸应用程序的主要版本。

<!-- English original
<a id="ref-case_study_1_pokeacutemon_go_on_gclb"></a>
-->

<a id="ref-case_study_1_pokeacutemon_go_on_gclb"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Case Study 1: Pokémon GO on GCLB
-->

### 案例一：在 GCLB 上运行 Pokémon GO

<!-- English original
Niantic launched Pokémon GO in the summer of 2016.<a id="ref-ix_Pkemn"></a> It was<a id="ref-ix_ldbalGCcs"></a> the first new Pokémon game in years, the first official Pokémon smartphone game, <a id="ref-ix_GCLBcs"></a>and Niantic’s first project in concert with a major entertainment company. The game was a runaway hit and more popular than anyone expected—that summer you’d regularly see players gathering to duel around landmarks that were Pokémon Gyms in the virtual world.
-->

Niantic 于 2016 年夏季发布 Pokémon GO。<a id="ref-ix_Pkemn"></a> 这是<a id="ref-ix_ldbalGCcs"></a>多年来第一款新的神奇宝贝游戏，第一款官方的神奇宝贝智能手机游戏，<a id="ref-ix_GCLBcs"></a>也是 Niantic 与一家大型娱乐公司合作的第一个项目。这场比赛是一个失控的热门歌曲，比任何人预期的都更受欢迎——那个夏天你会经常看到玩家聚集在虚拟世界中的地标性地标周围。

<!-- English original
Pokémon GO’s success greatly exceeded the expectations of the Niantic engineering team. Prior to launch, they load-tested their software stack to process up to 5x their most optimistic traffic estimates. The actual launch requests per second (RPS) rate was nearly 50x that estimate—enough to present a scaling challenge for nearly any software stack. To further complicate the matter, the world of Pokémon GO is highly interactive and globally shared among its users. All players in a given area see the same view of the game world and interact with each other inside that world. This requires that the game produce and distribute near-real-time updates to a state shared by all participants.
-->

Pokémon Go 的成功大大超出了 Niantic 工程团队的预期。在发布之前，他们对软件堆栈进行了负载测试，以处理其最乐观的流量估计的 5 倍。实际的每秒启动请求（RPS） 率几乎是估计的 50 倍——足以对几乎任何软件堆栈提出扩展挑战。更复杂的是，Pokémon Go 的世界在用户之间具有高度的互动性和全球性。给定区域的所有玩家都可以看到游戏世界的相同视图，并在该世界中相互互动。这要求游戏生成和分发所有参与者共享的状态的近实时更新。

<!-- English original
Scaling the game to 50x more users required a truly impressive effort from the Niantic engineering team. In addition, many engineers across Google provided their assistance in scaling the service for a successful launch. Within two days of migrating to GCLB, the Pokemon GO app became the single largest GCLB service, easily on par with the other top 10 GCLB services.
-->

将游戏扩展到 50 倍的用户需要 Niantic 工程团队真正令人印象深刻的努力。此外，Google 的许多工程师都为成功发布服务提供了帮助。在迁移到 GCLB 的两天内，Pokemon Go 应用程序成为最大的单一 GCLB 服务，与其他 10 大 GCLB 服务相媲美。

<!-- English original
As shown in [Figure 11-5](#ref-pokeacutemon_go_left_parenthesispre_gclbr), when it launched, Pokémon GO used Google’s regional [Network Load Balancer (NLB)](http://bit.ly/2J87EUx) to load-balance ingress traffic across a [Kubernetes](http://bit.ly/2vgpMsX) cluster. Each cluster contained pods of [Nginx](https://www.nginx.com/) instances, which served as Layer 7 reverse proxies that terminated SSL, buffered HTTP requests, and performed routing and load balancing across pods of application server backends.
-->

如[图 11-5](#ref-pokeacutemon_go_left_parenthesispre_gclbr)所示，Pokémon Go 使用 Google 的区域[网络负载均衡器（NLB）](http://bit.ly/2J87EUx)来负载均衡 [Kubernetes](http://bit.ly/2vgpMsX) 集群。每个集群都包含 [nginx](https://www.nginx.com/) 实例的 Pod，它们充当第 7 层反向代理，终止 SSL、缓冲 HTTP 请求，并在应用程序服务器后端的 Pod 中执行路由和负载均衡。

<!-- English original
<a id="ref-pokeacutemon_go_left_parenthesispre_gclbr"></a>
-->

<a id="ref-pokeacutemon_go_left_parenthesispre_gclbr"></a>

<!-- English original
![Pokémon GO (pre-GCLB)](assets/tsrw_1105.png)
-->

![神奇宝贝 GO (Pre-GCLB)](assets/tsrw_1105.png)

<!-- English original
<em>Figure 11-5. Pokémon GO (pre-GCLB)</em>
-->

<em>图 11-5　神奇宝贝 GO (Pre-GCLB)</em>

<!-- English original
NLB is responsible for load balancing at the IP layer, so a service that uses NLB effectively becomes a backend of Maglev. In this case, relying on NLB had the following implications for Niantic:
-->

NLB 负责 IP 层的负载均衡，因此使用 NLB 的服务有效地成为 Maglev 的后端。在这种情况下，依赖 NLB 对 Niantic 有以下影响：

<!-- English original
- The Nginx backends were responsible for terminating SSL for clients, which required two round trips from a client device to Niantic’s frontend proxies.
- The need to buffer HTTP requests from clients led to resource exhaustion on the proxy tier, particularly when clients were only able to send bytes slowly.
- Low-level network attacks such as [SYN flood](http://bit.ly/2J7NKgw) could not be effectively ameliorated by a packet-level proxy.
-->

- Nginx 后端负责为客户终止 SSL，这需要从客户端设备到 Niantic 的前端代理两次往返。
- 需要缓冲来自客户端的 HTTP 请求会导致代理层上的资源耗尽，特别是当客户端只能缓慢发送字节时。
- [Syn Flood](http://bit.ly/2J7NKgw) 等低级网络攻击无法通过数据包级代理得到有效改善。

<!-- English original
In order to scale appropriately, Niantic needed a high-level proxy operating on a large edge network. This solution wasn’t possible with NLB.
-->

为了适当扩展，Niantic 需要一个在大型边缘网络上运行的高级代理。NLB 无法实现此解决方案。

<!-- English original
<a id="ref-migrating_to_gclb"></a>
-->

<a id="ref-migrating_to_gclb"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### Migrating to GCLB
-->

#### 迁移到 GCLB

<!-- English original
A large SYN flood attack made migrating Pokémon GO to GCLB a priority. This migration was a joint effort between Niantic and the Google Customer Reliability Engineering (CRE) and SRE teams.<a id="ref-idm140087955163152"></a> The initial transition took place during a traffic trough and, at the time, was unremarkable. However, unforeseen problems emerged for both Niantic and Google as traffic ramped up to peak. Both Google and Niantic discovered that the true client demand for Pokémon GO traffic was 200% higher than previously observed. The Niantic frontend proxies received so many requests that they weren’t able to keep pace with all inbound connections. Any connection refused in this way wasn’t surfaced in the monitoring for inbound requests. The backends never had a chance.
-->

一次大型同步洪水攻击使迁移的神奇宝贝 Go to GCLB 成为优先事项。此迁移是 Niantic 和 Google 客户可靠性工程（CRE） 和 SRE 团队的共同努力。<a id="ref-idm140087955163152"></a> 最初的过渡发生在流量槽期间，当时并不引人注目。然而，随着流量飙升至高峰，Niantic 和 Google 都出现了不可预见的问题。Google 和 Niantic 都发现，Pokémon Go 流量的真正客户端需求比之前观察到的要高出 200%。Niantic 前端代理收到了如此多的请求，以至于他们无法跟上所有入站连接的步伐。以这种方式拒绝的任何连接都没有出现在对入站请求的监控中。后端从来没有机会。

<!-- English original
This traffic surge caused a classic cascading failure scenario. Numerous backing services for the API—Cloud Datastore, Pokémon GO backends and API servers, and the load balancing system itself—exceeded the capacity available to Niantic’s cloud project. The overload caused Niantic’s backends to become extremely slow (rather than refuse requests), manifesting as requests timing out to the load balancing layer. Under this circumstance, the load balancer retried GET requests, adding to the system load. The combination of extremely high request volume and added retries stressed the SSL client code in the GFE at an unprecedented level, as it tried to reconnect to unresponsive backends. <a id="ref-idm140087955160336"></a>This induced a severe performance regression in GFE such that GCLB’s worldwide capacity was effectively reduced by 50%.
-->

这种流量激增导致了经典的级联故障场景。API 的众多支持服务——Cloud DataStore、Pokémon Go 后端和 API 服务器以及负载均衡系统本身——超出了 Niantic 云项目的可用容量。过载导致 Niantic 的后端变得极其缓慢（而不是拒绝请求），表现为请求超时到负载均衡层。在这种情况下，负载均衡器重试了 GET 请求，增加了系统负载。极高的请求量和增加的重试的组合以前所未有的级别强调了 GFE 中的 SSL 客户端代码，因为它试图重新连接到无响应的后端。<a id="ref-idm140087955160336"></a>这在 GFE 中引起了严重的性能回归，因此 GCLB 的全球容量有效减少了 50%。

<!-- English original
As backends failed, the Pokémon GO app attempted to retry failed requests on behalf of users. At the time, the app’s retry strategy was a single immediate retry, followed by constant backoff. As the outage continued, the service sometimes returned a large number of quick errors—for example, when a shared backend restarted. These error responses served to effectively synchronize client retries, producing a “thundering herd” problem, in which many client requests were issued at essentially the same time. As shown in [Figure 11-6](#ref-traffic_spikes_caused_by_synchronous_clie), these synchronized request spikes ramped up enormously to 20× the previous global RPS peak.
-->

由于后端失败，Pokémon Go 应用程序试图代表用户重试失败的请求。当时，该应用程序的重试策略是一次性重试，然后是不断的回退。随着中断的继续，服务有时会返回大量的快速错误，例如，在共享后端重新启动时。这些错误响应有助于有效地同步客户端重试，产生“雷霆群众”问题，其中基本上同时发出了许多客户端请求。如[图 11-6](#ref-traffic_spikes_caused_by_synchronous_clie) 所示，这些同步请求尖峰大幅提升到之前的全球 RPS 峰值的 20 倍。

<!-- English original
<a id="ref-traffic_spikes_caused_by_synchronous_clie"></a>
-->

<a id="ref-traffic_spikes_caused_by_synchronous_clie"></a>

<!-- English original
![Traffic spikes caused by synchronous client retries](assets/tsrw_1106.png)
-->

![同步客户端重试导致的流量高峰](assets/tsrw_1106.png)

<!-- English original
<em>Figure 11-6. Traffic spikes caused by synchronous client retries</em>
-->

<em>图 11-6　同步客户端重试导致的流量高峰</em>

<!-- English original
<a id="ref-resolving_the_issue"></a>
-->

<a id="ref-resolving_the_issue"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
#### Resolving the issue
-->

#### 解决问题

<!-- English original
These request spikes, combined with the GFE capacity regression, resulted in queuing and high latency for all GCLB services.<a id="ref-idm140087955158688"></a> Google’s on-call Traffic SREs acted to reduce collateral damage to other GCLB users by doing the following:
-->

这些请求峰值与 GFE 容量回归相结合，导致所有 GCLB 服务的排队和高延迟。<a id="ref-idm140087955158688"></a> Google 的值班流量 SRE 通过执行以下操作来减少对其他 GCLB 用户的附带损害：

<!-- English original
1. Isolating GFEs that could serve Pokémon GO traffic from the main pool of load balancers.
2. Enlarging the isolated Pokémon GO pool until it could handle peak traffic despite the performance regression. This action moved the capacity bottleneck from GFE to the Niantic stack, where servers were still timing out, particularly when client retries started to synchronize and spike.
3. With Niantic’s blessing, Traffic SRE implemented administrative overrides to limit the rate of traffic the load balancers would accept on behalf of Pokémon GO. This strategy contained client demand enough to allow Niantic to reestablish normal operation and commence scaling upward.
-->

1. 将可以为 Pokémon Go 流量提供服务的 GFE 与负载均衡器的主池隔离。
2. 扩大孤立的 Pokémon Go 池，直到它可以处理高峰流量，尽管性能倒退。此操作将容量瓶颈从 GFE 转移到 Niantic 堆栈，服务器仍处于超时状态，尤其是在客户端重试开始同步和峰值时。
3. 在 Niantic 的祝福下，Traffic SRE 实施了管理覆盖，以限制负载均衡器代表 Pokémon GO 接受的流量速率。这种策略包含了足够的客户需求，以允许 Niantic 重新建立正常运营并开始向上扩展。

<!-- English original
[Figure 11-7](#ref-pokeacutemon_go_gclb) shows the final network configuration.
-->

[图 11-7](#ref-pokeacutemon_go_gclb) 显示了最终的网络配置。

<!-- English original
<a id="ref-pokeacutemon_go_gclb"></a>
-->

<a id="ref-pokeacutemon_go_gclb"></a>

<!-- English original
![Pokémon GO GCLB](assets/tsrw_1107.png)
-->

![神奇宝贝 GO GCLB](assets/tsrw_1107.png)

<!-- English original
<em>Figure 11-7. Pokémon GO GCLB</em>
-->

<em>图 11-7　神奇宝贝 GO GCLB</em>

<!-- English original
<a id="ref-future_proofing"></a>
-->

<a id="ref-future_proofing"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
#### Future-proofing
-->

#### 为将来做好准备

<!-- English original
In the wake of this incident, Google and Niantic both made significant changes to their systems.<a id="ref-idm140087955144032"></a> Niantic introduced jitter and truncated exponential backoff<sup><a id="ref-ch11fn3-marker"></a>[3](#ref-ch11fn3)</sup> to their clients, which curbed the massive synchronized retry spikes experienced during cascading failure.<a id="ref-idm140087955140288"></a><a id="ref-idm140087955136880"></a> Google learned to consider GFE backends as a potentially significant source of load, and instituted qualification and load testing practices to detect GFE performance degradation caused by slow or otherwise misbehaving backends. Finally, both companies realized they should measure load as close to the client as possible. Had Niantic and Google CRE been able to accurately predict client RPS demand, we would have preemptively scaled up the resources allocated to Niantic even<a id="ref-idm140087955135712"></a> more than<a id="ref-idm140087955133264"></a> we did before <a id="ref-idm140087955131232"></a>conducting the switch to GCLB.<a id="ref-idm140087955129504"></a><a id="ref-idm140087955128080"></a>
-->

在此事件发生后，Google 和 Niantic 都对其系统进行了重大更改。<a id="ref-idm140087955144032"></a> Niantic 向他们的客户引入了抖动和截断指数回退<sup><a id="ref-ch11fn3-marker"></a>[3](#ref-ch11fn3)</sup>，这抑制了级联失败期间经历的大量同步重试尖峰。<a id="ref-idm140087955140288"></a><a id="ref-idm140087955136880"></a> Google 学会了将 GFE 后端视为潜在的重要负载来源，并建立了资格和负载测试实践来检测由缓慢或以其他方式行为不端的后端引起的 GFE 性能下降。最后，两家公司都意识到他们应该尽可能靠近客户测量负载。如果 Niantic 和 Google Cre 能够准确预测客户 RPS 需求，我们会抢先将分配给 Niantic <a id="ref-idm140087955135712"></a> 的资源扩大到 <a id="ref-idm140087955133264"></a> 之前所做的 <a id="ref-idm140087955131232"></a> 将切换到 GCLB。<a id="ref-idm140087955129504"></a><a id="ref-idm140087955128080"></a>

<!-- English original
<a id="ref-autoscaling"></a>
-->

<a id="ref-autoscaling"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
## Autoscaling
-->

## 自动扩缩容

<!-- English original
Tools like GCLB can help you balance load efficiently across your fleet, making your service more stable and reliable. <a id="ref-ix_autosc"></a>Sometimes you simply don’t have enough resources reserved to manage your existing traffic.<a id="ref-idm140087955122416"></a> You can use [autoscaling](http://bit.ly/2xBvgzu) to scale your fleet strategically. Whether you increase the resources per machine (vertical scaling) or increase the total number of machines in the pool (horizontal scaling), autoscaling is a powerful tool and, when used correctly, can enhance your service availability and utilization. Conversely, if misconfigured or misused, autoscaling can negatively impact your service. This section describes some best practices, common failure modes, and current limitations of autoscaling.
-->

像 GCLB 这样的工具可以帮助你有效地平衡车队的负载，使你的服务更加稳定和可靠。<a id="ref-ix_autosc"></a>有时你根本没有足够的资源来管理你现有的流量。<a id="ref-idm140087955122416"></a> 你可以使用 [自动扩展](http://bit.ly/2xBvgzu) 战略性地扩展你的舰队。无论你增加每台机器的资源（垂直缩放）还是增加池中机器总数（水平缩放），自动扩展都是一个强大的工具，如果使用得当，可以提高你的服务可用性和利用率。相反，如果配置错误或误用，自动扩缩容会对你的服务产生负面影响。本节介绍了自动扩缩容的一些最佳实践、常见故障模式和当前限制。

<!-- English original
<a id="ref-handling_unhealthy_machines"></a>
-->

<a id="ref-handling_unhealthy_machines"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
### Handling Unhealthy Machines
-->

### 处理不健康的机器

<!-- English original
Autoscaling normally averages utilization over all instances regardless of their state, and assumes that instances are homogeneous in terms of request processing efficiency.<a id="ref-idm140087955116016"></a><a id="ref-idm140087955117696"></a> Autoscaling runs into problems when machines are not serving (known as <em>unhealthy instances</em>) but are still counted toward the utilization average. In this scenario, autoscaling simply won’t occur. A variety of issues can trigger this failure mode, including:
-->

自动扩缩容通常会对所有实例的使用率进行平均，无论其状态如何，并假设实例在请求处理效率方面是同质的。<a id="ref-idm140087955116016"></a><a id="ref-idm140087955117696"></a> 当机器不提供服务时，自动扩缩容会遇到问题（称为 <em>不健康实例</em>），但仍计入利用率平均值。在这种情况下，自动扩缩容不会发生。各种问题会触发此故障模式，包括：

<!-- English original
- Instances taking a long time to get ready to serve (e.g., when loading a binary or warming up)
- Instances stuck in a nonserving state (i.e., zombies)
-->

- 实例需要很长时间才能准备好服务（例如，在加载二进制或热身时）
- 实例卡在非服务状态（即僵尸）

<!-- English original
We can improve this situation using a variety of tactics. You can make the following improvements in combination or individually:
-->

我们可以使用各种策略来改善这种情况。你可以组合或单独进行以下改进：

<!-- English original
**<dfn>Load balancing</dfn>**
-->

**<dfn>负载均衡</dfn>**

<!-- English original
Autoscale using a capacity metric as observed by the load balancer. This will automatically discount unhealthy instances from the average.<a id="ref-idm140087955109824"></a>
-->

使用负载均衡器观察到的容量指标进行自动扩缩容。这将自动从平均值中折扣不健康的实例。<a id="ref-idm140087955109824"></a>

<!-- English original
**<dfn>Wait for new instances to stabilize before collecting metrics</dfn>**
-->

**<dfn>在收集指标之前等待新实例稳定</dfn>**

<!-- English original
You can configure autoscaler to collect information about new instances only once new instances become healthy (GCE refers to this period of inactivity as a <em>cool-down period</em>).
-->

你可以将 AutoScaler 配置为仅在新实例变得健康后收集有关新实例的信息（GCE 将此不活动周期称为 <em>冷却时间段</em>）。

<!-- English original
**<dfn>Autoscale and autoheal</dfn>**
-->

**<dfn>自动扩缩容和自动治疗</dfn>**

<!-- English original
Autohealing monitors your instances and attempts to restart them if they are unhealthy.<a id="ref-idm140087955103584"></a> Typically, you configure your autohealer to monitor a health metric exposed by your instances. If autohealer detects that an instance is down or unhealthy, it will attempt a restart. When configuring your autohealer, it’s important to ensure you leave sufficient time for your instances to become healthy after a restart.
-->

AutoHealing 监控你的实例并尝试在它们不健康时重新启动它们。<a id="ref-idm140087955103584"></a> 通常，你将 AutoHealer 配置为监控实例公开的健康指标。如果 AutoHealer 检测到实例已关闭或不健康，它将尝试重新启动。配置 AutoHealer 时，重要的是要确保在重新启动后为实例留出足够的时间使其变得健康。

<!-- English original
Using a mix of these solutions, you can optimize horizontal autoscaling to keep track only of healthy machines. Remember that when running your service, autoscaler will continuously adjust the size of your fleet. Creating new instances is never instant.
-->

使用这些解决方案的组合，你可以优化水平自动扩缩容以仅跟踪健康机器。请记住，在运行你的服务时，AutoScaler 将不断调整你的车队规模。创建新实例永远不会是即时的。

<!-- English original
<a id="ref-working_with_stateful_systems"></a>
-->

<a id="ref-working_with_stateful_systems"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Working with Stateful Systems
-->

### 管理有状态系统

<!-- English original
A stateful system sends all requests in a user session consistently to the same backend server. <a id="ref-idm140087955101376"></a><a id="ref-idm140087955100576"></a>If these pathways are overburdened, adding more instances (i.e., horizontal scaling) won’t help. Intelligent, task-level routing that spreads the load around (e.g., using consistent hashing<sup><a id="ref-ch11fn4-marker"></a>[4](#ref-ch11fn4)</sup>) is a better strategy for stateful systems.<a id="ref-idm140087955094944"></a>
-->

有状态系统将用户会话中的所有请求一致地发送到同一后端服务器。<a id="ref-idm140087955101376"></a><a id="ref-idm140087955100576"></a>如果这些途径负担过重，添加更多实例（即水平缩放）将无济于事。分散负载的智能任务级路由（例如，使用一致性散列<sup><a id="ref-ch11fn4-marker"></a>[4](#ref-ch11fn4)</sup>）是有状态系统的更好策略。<a id="ref-idm140087955094944"></a>

<!-- English original
Vertical autoscaling can be useful in stateful systems. <a id="ref-idm140087955092688"></a>When used in combination with task-level balancing to even out load on your system, vertical autoscaling can help absorb short-term hotspots. Use this strategy with caution: because vertical autoscaling is typically uniform across all instances, your low-traffic instances may grow unnecessarily large.
-->

垂直自动扩缩容在有状态系统中很有用。<a id="ref-idm140087955092688"></a>与任务级平衡结合使用以平衡系统负载时，垂直自动扩缩容可以帮助吸收短期热点。谨慎使用此策略：由于垂直自动扩缩容在所有实例中通常是均匀的，因此你的低流量实例可能会变得不必要地变大。

<!-- English original
<a id="ref-configuring_conservatively"></a>
-->

<a id="ref-configuring_conservatively"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Configuring Conservatively
-->

### 采用保守的配置

<!-- English original
Using autoscaling to scale up is more important and less risky than using it to scale down since a failure to scale up can result in overload and dropped traffic. <a id="ref-idm140087955087312"></a>By design, most autoscaler implementations are intentionally more sensitive to jumps in traffic than to drops in traffic. When scaling up, autoscalers are inclined to add extra serving capacity quickly. When scaling down, they are more cautious and wait longer for their scaling condition to hold true before slowly reducing resources.
-->

使用自动扩缩容来扩大规模比使用它来缩小规模更为重要且风险更小，因为无法扩展可能会导致过载和流量减少。<a id="ref-idm140087955087312"></a>通过设计，大多数自动扩缩容器实现对流量的跳跃比对流量的下降更敏感。扩展时，自动扩缩容器倾向于快速增加额外的服务容量。在缩小时，它们会更加谨慎，并且在慢慢减少资源之前等待缩放条件保持为 true 的时间更长。

<!-- English original
The load spikes you can absorb increase as your service moves further away from a bottleneck. We recommend configuring your autoscaler to keep your service far from key system bottlenecks (such as CPU). Autoscaler also needs adequate time to react, particularly when new instances cannot turn up and serve instantly. We recommend that user-facing services reserve enough spare capacity for both overload protection and redundancy.<sup><a id="ref-ch11fn5-marker"></a>[5](#ref-ch11fn5)</sup>
-->

随着你的服务远离瓶颈，你可以吸收的负载峰值增加。我们建议你配置 AutoScaler 以使你的服务远离关键系统瓶颈（如 CPU）。AutoScaler 还需要足够的时间来做出反应，特别是当新实例无法立即启动并提供服务时。我们建议面向用户的服务为过载保护和冗余保留足够的备用容量。<sup><a id="ref-ch11fn5-marker"></a>[5](#ref-ch11fn5)</sup>

<!-- English original
<a id="ref-setting_constraints"></a>
-->

<a id="ref-setting_constraints"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Setting Constraints
-->

### 设定约束

<!-- English original
Autoscaler is a powerful tool; if misconfigured, it can scale out of control. You might inadvertently trigger serious consequences by introducing a bug or changing a setting.<a id="ref-idm140087955082832"></a> For example, consider the following scenarios:
-->

AutoScaler 是一个强大的工具；如果配置不当，它可能会无法控制。你可能会因引入错误或更改设置而无意中触发严重后果。<a id="ref-idm140087955082832"></a> 例如，考虑以下场景：

<!-- English original
- You configured autoscaling to scale based on CPU utilization. You release a new version of your system, which contains a bug causing the server to consume CPU without doing any work. Autoscaler reacts by upsizing this job again and again until all available [quota](http://bit.ly/2sqo0RO) is wasted.
- Nothing has changed in your service, but a dependency is failing. This failure causes all requests to get stuck on your servers and never finish, consuming resources all the while. Autoscaler will scale up the jobs, causing more and more traffic to get stuck. The increased load on your failing dependency can prevent the dependency from recovering.
-->

- 你将自动扩缩容配置为根据 CPU 利用率进行扩展。你发布了系统的新版本，其中包含导致服务器在不做任何工作的情况下消耗 CPU 的错误。AutoScaler 通过一次又一次地升级此作业进行反应，直到所有可用的 [quota](http://bit.ly/2sqo0RO) 都被浪费。
- 你的服务没有任何变化，但依赖关系失败。此失败导致所有请求卡在你的服务器上，并且永远不会完成，一直消耗资源。AutoScaler 将扩大工作范围，导致越来越多的流量卡住。失败依赖的增加负载可能会阻止依赖项恢复。

<!-- English original
It’s useful to constrain the work that your autoscaler is allowed to perform. Set a minimum and maximum bound for scaling, making sure that you have enough quota to scale to the set limits. Doing so prevents you from depleting your quota and helps with capacity planning.
-->

约束 AutoScaler 允许执行的工作非常有用。设置缩放的最小值和最大限制，确保有足够的配额缩放到设置的限制。这样做可以防止你耗尽你的配额，并有助于进行容量规划。

<!-- English original
<a id="ref-including_kill_switches_and_manual_overri"></a>
-->

<a id="ref-including_kill_switches_and_manual_overri"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
### Including Kill Switches and Manual Overrides
-->

### 提供紧急停用开关和人工干预机制

<!-- English original
It’s a good idea to have a kill switch in case something goes wrong with your autoscaling. <a id="ref-idm140087955073888"></a><a id="ref-idm140087955073120"></a><a id="ref-idm140087955074864"></a>Make sure your on-call engineers understand how to disable autoscaling and how to manually scale if necessary. Your autoscaling kill switch functionality should be easy, obvious, fast, and well documented.
-->

如果你的自动扩缩容出现问题，最好使用终止开关。<a id="ref-idm140087955073888"></a><a id="ref-idm140087955073120"></a><a id="ref-idm140087955074864"></a>确保你的值班工程师了解如何禁用自动扩缩容以及如何在必要时手动缩放。你的自动扩缩容杀伤开关功能应该简单、明显、快速且有据可查。

<!-- English original
<a id="ref-avoiding_overloading_backends"></a>
-->

<a id="ref-avoiding_overloading_backends"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
### Avoiding Overloading Backends
-->

### 防止后端过载

<!-- English original
A correctly configured autoscaler will scale up in response to an increase in traffic. An increase in traffic will have consequences down the stack.<a id="ref-idm140087955067328"></a><a id="ref-idm140087955069088"></a> Backend services, such as databases, need to absorb any additional load your servers might create. Therefore, it’s a good idea to perform a detailed dependency analysis on your backend services before deploying your autoscaler, particularly as some services may scale more linearly than others. Ensure your backends have enough extra capacity to serve increased traffic and are able to degrade gracefully when overloaded. Use the data from your analysis to inform the limits of your autoscaler configuration.
-->

正确配置的自动扩缩容器将根据流量的增加而扩大规模。流量的增加将对堆栈产生影响。<a id="ref-idm140087955067328"></a><a id="ref-idm140087955069088"></a> 后端服务（例如数据库）需要吸收服务器可能创建的任何额外负载。因此，在部署 AutoScaler 之前对后端服务执行详细的依赖关系分析是个好主意，特别是因为某些服务可能比其他服务更线性地扩展。确保你的后端具有足够的额外容量来提供更高的流量，并且在超载时能够优雅地降级。使用分析中的数据来告知 AutoScaler 配置的限制。

<!-- English original
Service deployments commonly run a variety of microservices that share quota. If a microservice scales up in response to a traffic spike, it might use most of the quota. If increased traffic on a single microservice means increased traffic on other microservices, there will be no available quota for the remaining microservices to grow. In this scenario, a dependency analysis can help guide you toward preemptively implementing limited scaling. Alternatively, you can implement separate quotas per microservice (which may entail splitting your service into separate projects).
-->

服务部署通常运行各种共享配额的微服务。如果微服务因流量高峰而扩大规模，它可能会使用大部分配额。如果单个微服务上的流量增加意味着其他微服务上的流量增加，那么剩余的微服务将没有可用的配额增长。在这种情况下，依赖分析可以帮助引导你抢先实施有限的扩展。或者，你可以为每个微服务实现单独的配额（这可能需要将你的服务拆分为单独的项目）。

<!-- English original
<a id="ref-avoiding_traffic_imbalance"></a>
-->

<a id="ref-avoiding_traffic_imbalance"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### Avoiding Traffic Imbalance
-->

### 避免流量分布不均

<!-- English original
Some autoscalers (e.g., AWS EC2, GCP) can balance <a id="ref-idm140087955056864"></a>instances across regional groups of instances ([RMiGs](http://bit.ly/2J7NNJe)). In <a id="ref-idm140087955057312"></a>addition to regular autoscaling, these autoscalers run a separate job that constantly attempts to even out the size of each zone across the region. Rebalancing traffic in this way avoids having one large zone. If the system you’re using allocates quota per zone, this strategy evens out your quota usage.<a id="ref-idm140087955060960"></a> In addition, autoscaling across regions provides more diversity for failure domains.
-->

一些自动扩缩容器（例如，AWS EC2、GCP）可以平衡 <a id="ref-idm140087955056864"></a> 跨区域实例组的实例（[RMIGS](http://bit.ly/2J7NNJe)）。在<a id="ref-idm140087955057312"></a>除了常规自动扩缩容之外，这些自动扩缩容器运行一个单独的工作，不断尝试平衡整个区域中每个区域的大小。以这种方式重新平衡流量避免了一个大区域。如果你使用的系统为每个区域分配配额，则此策略会使你的配额使用量均匀。<a id="ref-idm140087955060960"></a> 此外，跨区域自动扩缩容为故障域提供了更多的多样性。

<!-- English original
<a id="ref-combining_strategies_to_manage_load"></a>
-->

<a id="ref-combining_strategies_to_manage_load"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
## Combining Strategies to Manage Load
-->

## 结合多种策略管理负载

<!-- English original
If your system becomes sufficiently complex, you may need to use more than one kind of load management. <a id="ref-ix_ldbalcom"></a><a id="ref-idm140087955062192"></a>For example, you might run several managed instance groups that scale with load but are cloned across multiple regions for capacity; therefore, you also need to balance traffic between regions. <a id="ref-idm140087955052336"></a>In this case, your system needs to use both <em>load balancing</em> and <em>load-based autoscaling</em>.
-->

如果你的系统变得足够复杂，你可能需要使用一种以上的负载管理。<a id="ref-ix_ldbalcom"></a><a id="ref-idm140087955062192"></a>例如，你可能会运行几个随负载扩展但跨多个区域克隆的托管实例组以提高容量；因此，你还需要平衡区域之间的流量。<a id="ref-idm140087955052336"></a>在这种情况下，你的系统需要同时使用 <em>负载均衡</em> 和 <em>基于负载的自动扩缩容</em>。

<!-- English original
Or maybe you run a website across three colocated facilities around the world. You’d like to serve locally for latency, but since it takes weeks to deploy more machines, overflow capacity needs to spill over to other locations. If your site gets popular on social media and suddenly experiences a five-fold increase in traffic, you’d prefer to serve what requests you can. Therefore, you implement load shedding to drop excess traffic. In this case, your system needs to use both <em>load balancing</em> and <em>load shedding</em>.<a id="ref-idm140087955040784"></a>
-->

或者，你可能会在世界各地的三个位于同一地点的设施中运行一个网站。你希望在本地服务以延时服务，但由于部署更多机器需要数周时间，因此溢出容量需要溢出到其他位置。如果你的网站在社交媒体上流行并突然体验到五倍的流量增加，你更愿意满足你的要求。因此，你实现减载以减少多余的流量。在这种情况下，你的系统需要同时使用 <em>负载均衡</em> 和 <em>负载卸载</em>。<a id="ref-idm140087955040784"></a>

<!-- English original
Or perhaps your data processing pipeline lives in a Kubernetes cluster in one cloud region. When data processing slows significantly, it provisions more pods to handle the work. However, when data comes in so fast that reading it causes you to run out of memory, or slows down garbage collection, your pods may need to shed that load temporarily or permanently. In this case, your system needs to use both <em>load-based autoscaling</em> and <em>load shedding</em> techniques.<a id="ref-idm140087955047696"></a>
-->

或者你的数据处理流水线位于一个云区域中的 Kubernetes 集群中。当数据处理显着减慢时，它会提供更多的 Pod 来处理工作。但是，当数据传入速度如此之快以至于读取它会导致你耗尽内存或减慢垃圾收集速度时，你的 Pod 可能需要暂时或永久地释放该负载。在这种情况下，你的系统需要同时使用 <em>基于负载的自动扩缩容</em> 和 <em>负载卸载</em> 技术。<a id="ref-idm140087955047696"></a>

<!-- English original
Load balancing, load shedding, and autoscaling are all systems designed for the same goal: to equalize and stabilize the system load. Since the three systems are often implemented, installed, and configured separately, they seem independent. However, as shown in [Figure 11-8](#ref-full_traffic_management_system), they’re not entirely independent. The following case study illustrates how these systems can interact.
-->

负载均衡、减载和自动扩缩容都是为相同目标而设计的系统：平衡和稳定系统负载。由于这三个系统通常是单独实现、安装和配置的，因此它们似乎是独立的。然而，如[图 11-8](#ref-full_traffic_management_system) 所示，它们并不完全独立。以下案例研究说明了这些系统如何交互。

<!-- English original
<a id="ref-full_traffic_management_system"></a>
-->

<a id="ref-full_traffic_management_system"></a>

<!-- English original
![A full traffic management system](assets/tsrw_1108.png)
-->

![完整的流量管理系统](assets/tsrw_1108.png)

<!-- English original
<em>Figure 11-8. A full traffic management system</em>
-->

<em>图 11-8　完整的流量管理系统</em>

<!-- English original
<a id="ref-case_study_2_when_load_shedding_attacks"></a>
-->

<a id="ref-case_study_2_when_load_shedding_attacks"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Case Study 2: When Load Shedding Attacks
-->

### 案例二：负载卸载适得其反

<!-- English original
Imagine a fictional company, Dressy, that sells dresses online via an app. As this is a traffic-driven service,<a id="ref-idm140087955037728"></a> the development team at Dressy deployed their app across three regions.<a id="ref-ix_ldshd"></a> This deployment allows their app to respond quickly to user requests and weather single-zone failures—or so they thought.
-->

想象一家虚构的公司，Dressy，通过应用程序在线销售连衣裙。由于这是一项流量驱动服务，<a id="ref-idm140087955037728"></a> Dressy 的开发团队在三个区域部署了他们的应用程序。<a id="ref-ix_ldshd"></a> 这种部署允许他们的应用程序快速响应用户请求和天气单区故障——或者他们认为的那样。

<!-- English original
The customer service team at Dressy starts receiving complaints that customers can’t access the app. Dressy’s development teams investigate and notice a problem: their load balancing is inexplicably drawing all user traffic into region A, even though that region is full-to-overflowing and both B and C are empty (and equally large). The timeline of events (see [Figure 11-9](#ref-regional_traffic)) is as follows:
-->

Dressy 的客户服务团队开始收到客户无法访问该应用程序的投诉。Dressy 的开发团队调查并注意到一个问题：他们的负载均衡莫名其妙地将所有用户流量吸引到区域 A，即使该区域完全溢出并且 B 和 C 都是空的（而且同样大）。事件的时间线（见[图 11-9](#ref-regional_traffic)）如下：

<!-- English original
1. At the beginning of the day, the traffic graphs showed all three clusters steady at 90 RPS.
2. At 10:46 a.m., traffic started to rise in all three regions as eager shoppers began hunting for bargains.
3. At 11:00 a.m., region A reached 120 RPS just before regions B and C.
4. At 11:10 a.m., region A continued to grow to 400 RPS, while B and C dipped to 40 RPS.
5. The load balancer settled at this state.
6. The majority of requests hitting region A were returning 503 errors.
7. Users whose requests hit this cluster started to complain.
-->

1. 在一天开始时，流量图显示所有三个集群都稳定在 90 rps。
2. 上午 10 点 46 分，随着热心的购物者开始寻找便宜货，所有三个地区的流量开始增加。
3. 在上午 11:00，A 区在 B 区和 C 区之前达到了 120 rps。
4. 在上午 11 点 10 分，A 区继续增长到 400 rps，而 B 和 C 下降到 40 rps。
5. 负载均衡器在该状态下稳定。
6. 大多数到达 A 区的请求都返回了 503 个错误。
7. 请求到达此集群的用户开始抱怨。

<!-- English original
<a id="ref-regional_traffic"></a>
-->

<a id="ref-regional_traffic"></a>

<!-- English original
![Regional traffic](assets/tsrw_1109.png)
-->

![区域流量](assets/tsrw_1109.png)

<!-- English original
<em>Figure 11-9. Regional traffic</em>
-->

<em>图 11-9　区域流量</em>

<!-- English original
If the development team had consulted their load balancer’s fullness graphs, they would have seen something very strange. The load balancer was utilization-aware: it was reading CPU utilization from Dressy’s containers and using this information to estimate fullness. As far as it could tell, per-request CPU utilization was 10 times lower in region A than either B or C. The load balancer determined that all regions were equally loaded, and its job was done.
-->

如果开发团队查阅了他们的负载均衡器的丰满度图，他们就会看到一些非常奇怪的东西。负载均衡器具有利用率感知：它正在从 Dressy 的容器中读取 CPU 利用率，并使用这些信息来估计丰满度。据了解，A 区的每个请求 CPU 利用率比 B 或 C 低 10 倍。负载均衡器确定所有区域的负载均等，并完成了其工作。

<!-- English original
<a id="ref-what_was_happeningquestion_mark"></a>
-->

<a id="ref-what_was_happeningquestion_mark"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### What was happening?
-->

#### 当时发生了什么？

<!-- English original
Earlier in the week, to protect against cascading overload, the team enabled load shedding. Whenever CPU utilization reached a certain threshold, a server would return an error for any new requests it received rather than attempting to process them. On this particular day, region A reached this threshold slightly ahead of the other regions. Each server began rejecting 10% of requests it received, then 20% of requests, then 50%. During this time frame, CPU usage remained constant.
-->

本周早些时候，为了防止级联过载，该团队启用了减载功能。每当 CPU 利用率达到某个阈值时，服务器将返回收到的任何新请求的错误，而不是尝试处理它们。在这一天，A 区达到了这个阈值，略高于其他地区。每台服务器开始拒绝其收到的 10% 的请求，然后是 20% 的请求，然后是 50%。在此时间范围内，CPU 使用率保持不变。

<!-- English original
As far as the load balancer system was concerned, each successive dropped request was a reduction in the per-request CPU cost. Region A was far more efficient than regions B and C. It was serving 240 RPS at 80% CPU (the shedding cap), while B and C were managing only 120 RPS. Logically, it decided to send more requests to A.
-->

就负载均衡器系统而言，每个连续丢弃的请求都是降低每个请求的 CPU 成本。区域 A 比区域 B 和 C 效率更高。它以 80% 的 CPU（脱落上限）提供 240 RPS，而 B 和 C 仅管理 120 RPS。从逻辑上讲，它决定向 a 发送更多请求。

<!-- English original
<a id="ref-what_went_wrongquestion_mark"></a>
-->

<a id="ref-what_went_wrongquestion_mark"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### What went wrong?
-->

#### 哪里出了问题？

<!-- English original
In brief, the load balancer didn’t know that the “efficient” requests were errors because the load shedding and load balancing systems weren’t communicating. Each system was added and enabled separately, likely by different engineers. No one had examined them as one unified load management system.
-->

简而言之，负载均衡器不知道“有效”的请求是错误的，因为负载均衡和负载均衡系统没有通信。每个系统都是由不同的工程师单独添加和启用的。没有人将它们作为一种统一的负载管理系统进行检查。

<!-- English original
<a id="ref-lessons_learned-id00061"></a>
-->

<a id="ref-lessons_learned-id00061"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Lessons learned
-->

#### 经验教训

<!-- English original
To effectively manage system load, we need to be deliberate—both in the configuration of our individual load management tools and in the management of their interactions. For example, in the Dressy case study, adding error handling to the load balancer logic would have fixed the problem. Let’s say each “error” request counts as 120% CPU utilization (any number over 100 will work). Now region A looks overloaded. Requests will spread to B and C, and the system will equalize.
-->

为了有效地管理系统负载，我们需要经过深思熟虑——无论是配置我们个人的负载管理工具，还是在管理它们的交互方面。例如，在 Dressy 案例研究中，将错误处理添加到负载均衡器逻辑中会解决问题。假设每个“错误”请求都计为 120% 的 CPU 利用率（任何超过 100 的数字都可以工作）。现在 A 区看起来超载了。请求将传播到 B 和 C，系统将平衡。

<!-- English original
You can use similar logic to extrapolate this example to any combination of load management tactics. When adopting a new load management tool, carefully examine how it interacts with other tools your system is already using and instrument their intersection. Add monitoring to detect feedback loops. Make sure your emergency shutdown triggers can be coordinated across your load management systems, and consider adding automatic shutdown triggers if these systems are behaving wildly out of control. If you don’t take appropriate precautions up front, you’ll likely have to do so in the wake of a postmortem.
-->

你可以使用类似的逻辑将此示例外推到任何负载管理策略的组合。采用新的负载管理工具时，请仔细检查它如何与系统已经使用的其他工具进行交互，并检测它们的交叉点。添加监控以检测反馈回路。确保你的紧急关机触发器可以在你的负载管理系统中进行协调，并考虑在这些系统表现出严重失控的情况下添加自动关机触发器。如果你没有提前采取适当的预防措施，你可能必须在事后复盘之后这样做。

<!-- English original
It is easy to say “take precautions.” More specifically, here are some precautions you might consider, depending on the kind of load management you deploy:
-->

很容易说“采取预防措施”。更具体地说，你可以考虑以下一些注意事项，具体取决于你部署的负载管理类型：

<!-- English original
**<dfn>Load balancing</dfn>**
-->

**<dfn>负载均衡</dfn>**

<!-- English original
Load balancing minimizes latency by routing<a id="ref-idm140087955004976"></a> to the location closest to the user. Autoscaling <a id="ref-idm140087955016992"></a>can work together with load balancing to increase the size of locations close to the user and then route more traffic there, creating a positive feedback loop.
-->

负载均衡通过路由<a id="ref-idm140087955004976"></a>到离用户最近的位置来最大限度地减少延迟。自动扩缩容 <a id="ref-idm140087955016992"></a> 可以与负载均衡一起工作，以增加靠近用户的位置的大小，然后将更多流量路由到那里，从而创建一个正反馈回路。

<!-- English original
If demand is primarily closest to one location, that location will grow in size until all serving capacity is in one spot. If this location goes down, the remaining locations will become overloaded and traffic may be dropped. Scaling these locations up will not be instant. You can avoid this situation by setting a minimum number of instances per location to keep spare capacity for failover.
-->

如果需求主要最接近一个位置，则该位置的规模将扩大，直到所有服务容量都在一处。如果此位置下降，剩余的位置将变得超载并且流量可能会下降。扩大这些位置将不会是即时的。你可以通过设置每个位置的最少实例数来保留故障转移的备用容量来避免这种情况。

<!-- English original
**<dfn>Load shedding</dfn>**
-->

**<dfn>减负荷</dfn>**

<!-- English original
It’s a good idea to set your thresholds such that your system autoscales before load shedding kicks in.<a id="ref-idm140087955010480"></a> Otherwise, your system might start shedding traffic it could have served had it scaled up first.
-->

设置阈值是一个好主意，以便你的系统在减载之前自动扩缩容。<a id="ref-idm140087955010480"></a> 否则，你的系统可能会开始减少流量，如果它首先扩大规模，它可能会为其提供服务。

<!-- English original
**<dfn>Managing load with RPC</dfn>**
-->

**<dfn>使用 RPC 管理负载</dfn>**

<!-- English original
Handling the right requests is important for efficiency: you don’t want to autoscale up to serve requests that won’t benefit users, or shed load unnecessarily because you’re processing unimportant requests. When using both autoscaling and load shedding, it’s important that you set deadlines on your RPC requests.<a id="ref-idm140087955009712"></a>
-->

处理正确的请求对于效率很重要：你不希望自动扩展以服务不会使用户受益的请求，或者因为你正在处理不重要的请求而不必要地减轻负载。在同时使用自动扩缩容和减载时，为 RPC 请求设置最后期限非常重要。<a id="ref-idm140087955009712"></a>

<!-- English original
Processes hold resources for all in-flight requests, and release those resources when the requests are completed. In the absence of a specific deadline, the system will hold resources for all in-progress requests, up to the maximum possible limit. By default, this deadline is a very large number (which depends on the language implementation—some language APIs work in terms of a fixed point in time, and others with a duration of time). This behavior causes clients, and ultimately users, to experience higher latency. The service is also at risk of running out of resources (like memory) and crashing.
-->

进程保存所有飞行中请求的资源，并在请求完成时释放这些资源。在没有特定截止日期的情况下，系统将为所有进行中的请求保存资源，达到最大可能的限制。默认情况下，这个截止日期是一个非常大的数字（这取决于语言实现——一些语言 API 的工作时间是固定的时间点，而另一些语言 API 的工作时间是持续时间的）。这种行为会导致客户（最终用户）体验到更高的延迟。该服务还面临资源（如内存）耗尽和崩溃的风险。

<!-- English original
To handle this scenario gracefully, we recommend that the server terminates requests that take too long, and that clients cancel requests that are no longer useful to them. For example, a server shouldn’t start an expensive search operation if the client already returned an error to the user. To set behavior expectations for a service, you could simply provide a comment in the API’s <em>.proto</em> file to suggest a default deadline. Also, set deliberate deadlines for the client (for examples, see our blog post [“gRPC and Deadlines”](http://bit.ly/2xwpwXL)).
-->

为了优雅地处理这种情况，我们建议服务器终止时间过长的请求，并且客户端取消对它们不再有用的请求。例如，如果客户端已经向用户返回了错误，服务器不应该启动昂贵的搜索操作。要设置服务的行为期望，你只需在 API 的 <em>.proto</em> 文件中提供注释以建议默认截止日期。此外，为客户设定故意截止日期（例如，请参阅我们的博客文章 [“Grpc 和截止日期”](http://bit.ly/2xwpwXL)）。

<!-- English original
<a id="ref-conclusion-id00062"></a>
-->

<a id="ref-conclusion-id00062"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
In Google’s <a id="ref-idm140087954997808"></a>experience, there are no perfect traffic management configurations. Autoscaling is a powerful tool, but it’s easy to get wrong. Unless carefully configured, autoscaling can result in disastrous consequences—for example, potentially catastrophic feedback cycles between load balancing, load shedding, and autoscaling when these tools are configured in isolation. As the Pokémon GO case study illustrates, traffic management works best when it’s based upon a holistic view of the interactions between systems.
-->

在 Google 的 <a id="ref-idm140087954997808"></a> 经验中，没有完美的流量管理配置。自动扩缩容是一个强大的工具，但很容易出错。除非经过仔细配置，否则自动扩展可能会导致灾难性的后果，例如，当这些工具单独配置时，负载均衡、减载和自动扩缩容之间的潜在灾难性反馈循环。正如 Pokémon Go 案例研究所说明的那样，当流量管理基于系统之间交互的整体视图时，它的效果最好。

<!-- English original
Time and time again, we’ve seen that no amount of load shedding, autoscaling, or throttling will save our services when they all fail in sync. For example, in the Pokémon GO case study, we had a “thundering herd” of synchronized client retries combined with load balancers that waited for unresponsive backend servers. To fail your services gracefully, you need to plan ahead to mitigate potential problems. Your mitigation strategy might involve setting flags, changing default behaviors, enabling expensive logging, or exposing the current value of parameters the traffic management system uses for decisions.
-->

一次又一次，我们已经看到，当我们的服务都同步失败时，再多的减载、自动扩缩容或限制都无法挽救我们的服务。例如，在 Pokémon Go 案例研究中，我们有一群“雷霆”客户端重试与负载均衡器相结合，等待后端服务器无响应。为了优雅地失败你的服务，你需要提前计划以缓解潜在问题。你的缓解策略可能涉及设置标志、更改默认行为、启用昂贵的日志记录或公开流量管理系统用于决策的参数的当前值。

<!-- English original
We hope the strategies and insights provided in this chapter can help you manage traffic for your own services and keep your users happy.
-->

我们希望本章中提供的策略和见解能够帮助你管理自己的服务流量并让你的用户满意。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch11fn1"></a><sup>[1](#ref-ch11fn1-marker)</sup> 5-tuple includes the following: source address, destination address, source port, destination port, and the transport protocol type.
-->

<a id="ref-ch11fn1"></a><sup>[1](#ref-ch11fn1-marker)</sup> 5-tuple 包括以下内容：源地址、目标地址、源端口、目标端口和传输协议类型。

<!-- English original
<a id="ref-ch11fn2"></a><sup>[2](#ref-ch11fn2-marker)</sup> See the Google Cloud Platform blog post [“SLOs, SLIs, SLAs, Oh My—CRE Life Lessons”](http://bit.ly/2LL02ch) for an explanation of the difference between SLOs and SLAs.
-->

<a id="ref-ch11fn2"></a><sup>[2](#ref-ch11fn2-marker)</sup> 请参阅 Google Cloud Platform 博客文章 [“SLO、SLI、SLA、Oh My-Cre Life 课程”](http://bit.ly/2LL02ch)，了解 SLO 和 SLA 之间的区别。

<!-- English original
<a id="ref-ch11fn3"></a><sup>[3](#ref-ch11fn3-marker)</sup> For more information on this topic, see [Chapter 22](http://bit.ly/2Hbpl3z) of the first SRE book.
-->

<a id="ref-ch11fn3"></a><sup>[3](#ref-ch11fn3-marker)</sup> 有关此主题的更多信息，请参阅第一本 SRE 书的 [第 22](http://bit.ly/2Hbpl3z) 章。

<!-- English original
<a id="ref-ch11fn4"></a><sup>[4](#ref-ch11fn4-marker)</sup> See <em>Site Reliability Engineering</em>, [Chapter 19](http://bit.ly/2LQ6TRQ).
-->

<a id="ref-ch11fn4"></a><sup>[4](#ref-ch11fn4-marker)</sup> 参见 <em>SRE</em>，[第 19](http://bit.ly/2LQ6TRQ) 章。

<!-- English original
<a id="ref-ch11fn5"></a><sup>[5](#ref-ch11fn5-marker)</sup> For more info about redundancy in capacity planning, see <em>Site Reliability Engineering</em>, [Appendix B](http://bit.ly/2syqM76).
-->

<a id="ref-ch11fn5"></a><sup>[5](#ref-ch11fn5-marker)</sup> 有关容量规划中冗余的更多信息，请参阅 <em>SRE</em>、[附录 B](http://bit.ly/2syqM76)。
