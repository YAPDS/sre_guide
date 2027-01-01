{
  "title": "26. The Service Mesh: Wrangler of Your Microservices?",
  "heading": "Chapter 26. The Service Mesh: Wrangler of Your Microservices?",
  "weight": 34,
  "translationKey": "seeking-sre/26-the-service-mesh-wrangler-of-your-microservices",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch26.html",
  "previous": "25-scriptable-load-balancers",
  "following": "27-00-part-iv-the-human-side-of-sre"
}

<a id="ref-service_mesh_wrangler_of_your_microservic"></a>

<em>Matt Klein, Lyft</em>

<a id="ref-ch26.html0"></a><a id="ref-ch26.html1"></a>Over the past 5 to 10 years, microservices have become all the rage in distributed systems design and operation. Once relegated to only the infrastructures of the largest internet companies, the technosphere now buzzes with phrases such as “immutable container provisioning and scheduling,” “continuous integration and deployment,” “decentralized control,” and “polyglot language implementations.” It is absolutely true that microservice architectures do allow large development teams to operate with more agility. However, often overlooked is the harsh reality that large internet companies have typically invested hundreds of person-years in development and operational effort to make distributed architectures work well in practice. Reliability engineers are left wondering how to grapple with the myriad operational problems that come up when attempting to move away from our monolithic applications and deploy such an architecture in practice. How do services find and communicate with one another? How are distributed services observed and debugged? How are services packaged and deployed? What kind of complex failure scenarios can happen?

As on-the-ground microservice practitioners soon realize, the majority of operational problems that arise when moving to a distributed architecture are ultimately grounded in two areas: networking and observability. It is simply an orders-of-magnitude-larger problem to network and debug a set of intertwined distributed services versus a single monolithic application. What does this fact ultimately mean for reliability engineers? <em>A giant confusing mess that is difficult to reliably operate</em>.

Over the past few years, a new paradigm<sup><a id="ref-ch29ftnref1-marker"></a>[1](#ref-ch29ftnref1)</sup> has emerged that is most commonly known as the <em>service mesh</em>. The service mesh offers a reprieve for those attempting to build and operate microservice architectures by creating a generic substrate on which applications communicate. Developers can write applications in any language, largely unaware of how the distributed network is implemented, instrumented, and, most important, reliably operated. This chapter explores the reasoning behind the introduction of the service mesh as well as the architectural benefits to microservice developers and reliability engineers alike. The chapter ends with a case study of the deployment of an Envoy-based service mesh at Lyft.

<a id="ref-ready_to_get_rid_of_the_monolithquestion"></a>

## Ready to Get Rid of the Monolith?

<a id="ref-idm45637750159832"></a><a id="ref-idm45637750162824"></a>Before anyone starts thinking about microservices, they typically already have a functioning monolithic application composed of the following pieces, as shown in [Figure 26-1](#ref-monolithic_architecture):

- Internet load balancer (e.g., Amazon Web Services \[AWS\] Elastic Load Balancer \[ELB\])
- Stateless application stack (e.g., PHP or Node.js)
- Database (e.g., MongoDB or MySQL)

<a id="ref-monolithic_architecture"></a>

![Monolithic architecture.](assets/ssre_2601.png)

<em>Figure 26-1. Monolithic architecture</em>

Very well-known internet applications (e.g., Twitter, Salesforce, Snapchat, and many others) became extremely large and handle high-traffic loads with only small variations on the items in this list. Why? Because it is vastly simpler to understand and operate such an architecture versus a fully distributed one. This chapter does not go into detail on why companies eventually almost always make the switch from monolith to microservice architecture; much has already been written about that topic.<sup><a id="ref-ch29ftnref2-marker"></a>[2](#ref-ch29ftnref2)</sup> <a id="ref-idm45637750155592"></a>However, from a networking and observability perspective it’s instructive to discuss some of the operational problems that are already typically visible even with this very basic architecture. Let’s look at some here:

**<dfn>Lack of networking visibility</dfn>**

In [Figure 26-1](#ref-monolithic_architecture), the client needs to communicate with the load balancer, the load balancer with the application, and the application with the database. Thus, in actuality the simple monolith is already a distributed application with networking and observability complexities. If something goes wrong, how does an engineer determine the source of the problem? They will rely on whatever stats, logging, and tracing is available. Odds are, the debugging tools and data are meager, hard to access, and different across all of the components, making diagnosis extremely difficult.

**<dfn>Application layer connection handling inefficiencies</dfn>**

Many monolithic web applications make use of an application language that is very productive but not necessarily well performing—for example, Ruby, Python, and Node.js. These languages typically do not deal very well with asynchronous computation and in particular network latency. As request volume increases, the chance of a network stall also increases. When a stall occurs, and without the aid of proper asynchronous back pressure, these platforms can quickly become overwhelmed and fall over.<sup><a id="ref-ch29ftnref3-marker"></a>[3](#ref-ch29ftnref3)</sup>

Even with this relatively “simple” architecture, practitioners are already seeing operational and reliability pain primarily due to networking issues and observability (or rather lack thereof). When a decision is made to move away from the monolith toward a distributed microservice architecture (often for good reasons), the nascent networking and observability issues already seen become substantially worse almost immediately. In fact, it is not uncommon for microservice architectural rollouts to be aborted because of network reliability concerns. Without the proper substrate in place, developers do not understand the network or how to debug it and thus they do not trust it. Developers then typically return to adding features to the monolith, leaving a few “noncritical” microservices running. This is a vicious cycle. In some sense, making the network reliable, transparent, and easy to operate is <em>the</em> requirement for a successful distributed architecture rollout.

<a id="ref-current_state_of_microservice_networking"></a>

## Current State of Microservice Networking

<a id="ref-idm45637750135720"></a><a id="ref-idm45637750136872"></a>At this point, it would be useful to step back and look at the current state of microservice networking in the industry. At a high level, the following components are involved:

**<dfn>Languages and frameworks</dfn>**

Almost all modern applications are <em>polyglot</em> (multilingual). It is very rare these days to find an organization that is capable of restricting the set of languages in use to only one or two. Instead, it is much more common to find a monolith written in Ruby, PHP, or Node.js, while services are written in Python, Go, Java, and C++. With each language comes wildly different performance characteristics as well as one or more frameworks on which applications are built (e.g., REST via Flask in Python and gRPC).

**<dfn>Protocols</dfn>**

Modern distributed applications are composed of many protocols related to real-time remote procedure calls (RPC) (e.g., REST, gRPC, HTTP/1.1, and HTTP/2), messaging (e.g., Kafka and Kinesis), caching (e.g., Redis and memcached), and databases (e.g., MySQL and MongoDB).

**<dfn>Infrastructures</dfn>**

Across the industry we now see applications deployed across on-prem assets, virtual machines within Infrastructure as a Service (IaaS; e.g., AWS Elastic Compute Cloud \[EC2\] and Google Compute Engine \[GCE\]), Containers as a Service (CaaS; e.g., AWS Elastic Container Service \[ECS\] and Google Kubernetes Engine \[GKE\]), and “serverless” or Functions as a Service (FaaS; e.g., AWS Lambda and Google Cloud Functions).

**<dfn>Load balancers</dfn>**

Load balancers are a primary component of a distributed architecture. Deployed solutions range from traditional hardware devices by F5 and Juniper to virtual devices by the same companies as well as cloud solutions such as the AWS ELB and the Google Cloud Platform (GCP) Internal Load Balancing (ILB).

**<dfn>Service discovery</dfn>**

Distributed applications need to find each other. Mechanisms range in complexity from Domain Name System (DNS) to fully consistent solutions like Consul.

**<dfn>Distributed system best practices</dfn>**

At a theoretical level, microservice practitioners are told that they need to employ best practices such as retries with exponential back-off, circuit breaking, rate limiting, and timeouts. The actual implementations of these best practices are usually varied or missing entirely.

**<dfn>Authentication and authorization</dfn>**

Although most internet architectures utilize edge encryption via Transport Layer Security (TLS) and some type of edge authentication, the implementations vary widely, from proprietary to OAuth. For service-to-service authentication and authorization, many deployments do nothing. Others use HTTP basic authentication, while a small percentage have extremely complex systems that make use of mutual TLS, a centralized certificate authority, and Role-Based Access Control (RBAC).

**<dfn>Networking libraries</dfn>**

Trying to stitch all of these things together is a huge variety of in-process networking libraries in every language. These libraries range in complexity from simple HTTP request and response libraries such as the Python requests and PHP cURL libraries, to the gRPC libraries in 10+ languages, to the Java Virtual Machine (JVM) only but hugely feature-rich Finagle. Each library attempts to make transparent one or more of the previously described networking features. One thing common to in-process library solutions is the pain of upgrade; large deployments might have hundreds of services, and typically the only way to upgrade a library across every service is to get them all to deploy. This is painful but not debilitating for feature upgrades. However, for security issues, the number of needed deploys leads to tremendous operational burden.

**<dfn>Observability</dfn>**

<a id="ref-idm45637750127560"></a>Ultimately, developers and reliability engineers need to operate the entire system. They do this via a combination of logging, metrics, and, if they are lucky, distributed tracing. However, all of these components typically output <em>different</em> combinations and formats of logs, metrics, and traces (and sometimes nothing!). The cognitive load of trying to piece together the outputs of all of these disparate systems into a coherent debugging and operations story is extremely difficult, if not impossible.

What do all of the previously described components yield for most practitioners? As stated in the introduction, <em>a giant mess</em>. Another important takeaway is that even though all of these listed items are important, ultimately the most critical thing is observability. As I like to say: <em>observability</em>, <em>observability</em>, <em>observability</em>. Without easy and consistent introspection into the system, debugging the inevitable problems that arise is almost impossible. This leads directly to the general perception that distributed networking is unreliable for application development. To have a successful distributed microservice rollout, it is absolutely critical that all deployed services can access a consistent set of features and observability. As an industry can we do better?

<a id="ref-service_mesh_to_the_rescue"></a>

## Service Mesh to the Rescue

<a id="ref-ch26.html2"></a><a id="ref-ch26.html3"></a>In the face of the confusing networking landscape presented in the previous section, how can developers and reliability engineers take control and bring sanity back to microservice application development? They have two real options:

**<dfn>Option 1</dfn>**

Limit the number of languages used within the organization and introduce extremely complex libraries that encapsulate all of the required features in a consistent way. This is a hugely expensive option, but many of the largest internet companies, including Google, Facebook, and Twitter, have used it successfully (when I mentioned hundreds of person-years in the introduction, this is where many of those years end up).

**<dfn>Option 2</dfn>**

Deploy a “sidecar” high-performance proxy alongside every application as shown in [Figure 26-2](#ref-service_mesh_architecture). This proxy is written once in a single language, encapsulates all of the required features, and aims to make the network transparent to applications—no matter the language in which they are written. When every application is deployed alongside a sidecar proxy, applications talk only to the proxy, and the proxies are responsible for discovering and communicating among themselves, the architecture is now a <em>mesh</em>. A service mesh, to be exact.

<a id="ref-service_mesh_architecture"></a>

![Service mesh architecture.](assets/ssre_2602.png)

<em>Figure 26-2. Service mesh architecture</em>

<a id="ref-benefits_of_a_sidecar_proxy"></a>

### The Benefits of a Sidecar Proxy

Initially, the benefits of a sidecar proxy architecture are counterintuitive. How can introducing an entirely new component into the system increase developer efficiency and overall reliability? In fact, the benefits of this approach are numerous and include the following:

**<dfn>Out-of-process architecture</dfn>**

The fact that the sidecar proxy is an independent server means that a large variety of complicated features can be implemented once. You can then use these features alongside any application language, whether it be Java, Go, Python, or Haskell.

**<dfn>High-performance code base</dfn>**

Because of the self-contained server, it is reasonable for the proxy to be implemented in as high-performance a way as possible, typically still in C/C++. Applications written in less-performant languages still have access to a high-performance substrate (more on the implications of this in a moment).

**<dfn>Pluggability</dfn>**

You can make the proxy pluggable such that it supports different protocols and functionalities. For example, in addition to HTTP, the proxy also can support Redis and MongoDB. You can add connection and/or request-level global rate-limiting to both HTTP and MongoDB traffic. Economies of scale (only one code base!) make it possible to support a large variety of protocols and scenarios.

**<dfn>Advanced protocol support</dfn>**

The sidecar will support the most advanced protocols more quickly than many languages and frameworks; for example, HTTP/2, QUIC, and TLS 1.3.

**<dfn>Service discovery and active/passive health checking</dfn>**

Distributed systems typically make use of multiple kinds of service discovery and health checking. The proxy can implement them all and hide them from applications.

**<dfn>Advanced load balancing</dfn>**

Having consistent and reliable implementations of retry, timeouts, circuit breaking, rate limiting, shadowing, outlier detection, and so on is critical for any moderately large system. When applications can entirely offload these functionalities to the proxy, the application code is far simpler to write, and operators can be assured that every application has access to the same functionality.

**<dfn>Observability</dfn>**

As has already been written several times (and I’ll expand upon shortly), consistent observability is by far the most important thing that the sidecar proxy provides. Operators have access to consistent stats, logs, and traces for every hop in the distributed system. This 100% coverage enables the automatic generation of per-service dashboards and alarms and a high level of operational consistency across every service and the entire organization.

**<dfn>Additional use as an edge proxy</dfn>**

As it turns out, 90% of what an edge proxy and a sidecar proxy do are the same. The operational efficiency gained from using the same software in both locations is large. Why learn how to deploy and monitor both an edge and a sidecar proxy if a single component can do both jobs?

**<dfn>Ease of deployment and upgrade</dfn>**

The sidecar proxy is easy to deploy and upgrade because it is not embedded into applications. Should operators deploy a new binary or configuration of the proxy across all hosts over a period of a few minutes? Probably not. Is it possible with an out-of-process solution? Yes. (Further consider the example of deploying a TLS upgrade to patch a security vulnerability when TLS is embedded in each application.)

The rest of the chapter covers some of the more interesting fine points of the sidecar or service mesh architecture.<a id="ref-idm45637750075720"></a><a id="ref-idm45637750081416"></a>

<a id="ref-eventually_consistent_service_discovery"></a>

### Eventually Consistent Service Discovery

<a id="ref-idm45637750084552"></a><a id="ref-idm45637750083304"></a><a id="ref-idm45637750082152"></a>In distributed systems, service discovery is the mechanism by which distributed processes find one another. There are many varieties of service discovery, ranging from statically configured IPs, to DNS, to systems the rely on fully consistent leader election protocols such as Zookeeper. Over the past 5 to 10 years, it has become fairly common to use fully consistent leader election stores such as Zookeeper, etcd, and Consul for service discovery.

The problem with fully consistent systems is that although required for certain use cases, they are extremely complex and require a large amount of thought and care to run, especially at scale with a high volume of data. It is not uncommon for large companies to have entire teams dedicated to running Zookeeper or etcd. Logic would say that unless a problem truly requires full consistency (e.g., distributed locks), you should not use full consistency! However, historically, even though service discovery is really an eventually consistent problem (does an operator really care whether every host has the same view of the network as every other host as long as the topology eventually converges?), fully consistent stores have been used, leading to many outages when the store goes down.

The optimal service mesh design assumes that an eventually consistent service discovery system is used from the beginning. The data from the discovery system is cross-checked with <em>active</em> as well as <em>passive</em> health checking. Active health checking is the act of sending out-of-band pings such as an HTTP request to a <em>/healthcheck</em> endpoint. Passive health checking is the act of monitoring in-line request/response data to determine remote endpoint health. For example, three HTTP 503 responses in a row might indicate that a remote endpoint is unavailable.

[Table 26-1](#ref-service_discovery_and_active_health_check) shows how the sidecar proxy uses the union of service discovery data and active health checking to yield an overall health status for a backend host. Active health checking is considered to be more reliable than service discovery; this means that if service discovery data is lost but active health checking is still passing, the proxy will still route traffic. Only for the case in which active health checking has failed <em>and</em> the backend is absent from service discovery will the backend be purged. This yields high reliability because the service discovery data can be eventually consistent and come and go without affecting production.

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

The combination of active and passive health checking alongside an eventually consistent discovery store (e.g., every host checking in once per minute into a cache with a time to live \[TTL\]), yields extremely high reliability for possibly the most critical component of the entire distributed system.

<a id="ref-observability_and_alarming"></a>

### Observability and Alarming

<a id="ref-idm45637750054744"></a><a id="ref-idm45637750053320"></a><a id="ref-idm45637750052280"></a>As I have already mentioned several times, observability is ultimately the most important thing that the sidecar proxy and service mesh architecture provides. Problems at the network layer <em>will</em> happen. What’s most important is giving reliability engineers the tools so that they can identify the problem, work around it, and fix it as quickly as possible. To this end, the proxy provides the following features:

**<dfn>Consistent statistics for every hop</dfn>**

Because the sidecar proxy handles both ingress and egress traffic for every application in the system, it follows that every hop in the mesh has coverage by the same robust set of statistics. These range from relatively simple things like requests per second, connections per second, and so on to fully dynamic statistics such as number of HTTP 502s per second and number of Mongo update commands per call site per second, etc.

**<dfn>A persistent request ID that can join logs and traces across the entire system</dfn>**

The proxy can form the trace/request ID root such that a single ID is propagated throughout the system for all network hops. This allows traces to be generated, logs to be joined, and consistent sampling to be done. (1% sampled logs are much more useful if the sampling is done across the entire system and captures entire request flows versus completely random sampling).

**<dfn>Consistent logging for every hop</dfn>**

As with statistics, if all applications are outputting the same request logs regardless of language, it’s substantially easier for humans and tooling to process the data and understand it quickly.

**<dfn>Distributed tracing for the entire system</dfn>**

Tracing is an incredibly powerful tool to visualize distributed system request flows. Typically, however, it’s quite complex to introduce it into a microservice architecture because every application must be modified to create spans, forward context, and so on. The service mesh can provide 100% tracing coverage with no involvement from the application whatsoever.

**<dfn>Consistent system-wide alarming</dfn>**

Instead of relying on every application developer to set up basic alarming around service call success rate, latency, and so forth, the service mesh provides statistics, logging, and tracing, allowing basic alarms to be created automatically for every service. This is an incredibly powerful tool for reliability engineers who can now more easily enforce and audit system-wide behavior.

Using the previously described tools, you can build custom autogenerated dashboards and tooling to expose the generated information to engineers in a way that makes it much easier to sort through everything and determine the root cause of a problem. These include things like “service to service” dashboards, which allow engineers to select a source and destination service from a drop-down list and see statistics, traces, and logs for that hop. The UI/UX possibilities are broad and could be the subject of an entire other chapter!

<a id="ref-sidecar_performance_implications"></a>

### Sidecar Performance Implications

<a id="ref-idm45637750034264"></a><a id="ref-idm45637750032568"></a>By now, hopefully it is clear that the sidecar or service mesh design offers tremendous benefits to developers and reliability engineers. A common concern often follows, however: What about performance? Doesn’t adding all of these extra hops slow things down a lot?

It’s true that adding extra hops into a distributed system will add more latency and utilize more machine resources (CPU and RAM). Because of this, it’s important that the sidecar proxy be written in an extremely efficient manner. Many proxies are still written in native C/C++. However, it’s important to unpack the performance question a bit and dig into the details.

In discussions of performance, there are two primary metrics that are of interest:

**<dfn>Throughput</dfn>**

How much data can be pushed through a component per unit of time (requests per second, connections per second, transactions per second, etc.)?

**<dfn>Tail latency</dfn>**

<a id="ref-idm45637750037800"></a>As throughput ramps up, how does the component perform at the “tail” of the latency histogram? That is, how do per-transaction latency numbers at P50 compare to P99 or even P99.9?

Although throughput is important, in practice it really matters for only the largest companies. This is because for smaller companies, developer time is almost always worth more than infrastructure costs. It’s only at very large scale that overall throughput really begins to matter when considering total cost of ownership (TCO).

Instead, tail latency ends up being the most important performance metric for both small <em>and</em> large companies. This is because the causes of high tail latency are hard to understand and lead to a large amount of developer and operator cognitive load. Engineer time is typically the most precious resource for an organization, and debugging tail latency issues is one of the most time-intensive things that engineers do.

As a result, the sidecar proxy ends up being a double-edged sword. The proxy adds a tremendous amount of functionality to the system, so much that for all but the most performance-intensive applications, no one will notice an extra millisecond here or there as long as the tail latency properties <em>are not highly affected by the proxy itself</em>. This is primarily why the performance and, in particular, tail latency properties of the proxy are so important. If the proxy forms the basis by which the entire distributed system is observed, how can you trust the data if the proxy itself has a large amount of variability? This is why the best proxies are still written in native code with performance objectives similar to operating systems and databases.

<a id="ref-thin_libraries_and_context_propagation"></a>

### Thin Libraries and Context Propagation

<a id="ref-idm45637750043208"></a>The benefits that the service mesh can provide to applications without the application doing anything at all are very large. However, this chapter has so far glossed over the unfortunate reality that no matter what, applications still have a role to play, primarily around context propagation.

<a id="ref-idm45637750018200"></a><a id="ref-idm45637750019864"></a>Context propagation is the act of taking context from an ingress network call, potentially modifying it, and then passing it to an egress network call. How this is done is language or platform specific and not something that the sidecar proxy can provide. Although propagated context has many uses, the primary use as it relates to the service mesh is propagation of request IDs and trace contexts. For HTTP-based architectures this is primarily done via HTTP headers such as `x-request-id` and the Zipkin `x-b3-traceid` header. Users of a service mesh need to provide application- and language-specific thin libraries to enable users to easily propagate the required HTTP headers. Although it is out of scope for this chapter, I would expect to see some convergence of the libraries that developers use for this purpose over the next several years.

The astute reader might now be asking: “But you said that the service mesh is magic! I still have to do something?”

It is true that developers are still required to participate in the mesh at the application layer if full functionality is desired. However, this is still many orders of magnitude less code and functionality that would otherwise need to be duplicated in every language and framework.

<a id="ref-configuration_management_left_parenthesis"></a>

### Configuration Management (Control Plane Versus Data Plane)

<a id="ref-idm45637750013512"></a><a id="ref-idm45637750016872"></a>So far, we have discussed many of the features that the service mesh can provide when building reliable microservice architectures. We have not discussed how the entire system is configured, which can become quite complicated. First, though, a few definitions:

**<dfn>Data plane</dfn>**

<a id="ref-idm45637750010712"></a>This is the portion of the system that actually participates in forwarding network traffic. This includes load balancing, connection pooling, request and response modification, and so on. The data plane touches every byte of every request and response.

**<dfn>Control plane</dfn>**

<a id="ref-idm45637750008632"></a>This is the portion of the system that sets up a topology and provides high-level configuration over what happens at any given time. This includes route tables, backend host registration, traffic modification rules, quotas, and so forth.

To use a subway analogy, the data plane is the actual subway cars going from point A to point B. The control plane is the high-level switching system that occasionally switches tracks, says how many trains should be moving at any one time, and so on.

When deploying a service mesh architecture, it is important to separate the different components in the system. The sidecar proxy itself is the data plane. However, a control plane is required that can take user-defined configuration, which is generally fairly opinionated and depends on the deployment and configuration management system in use, and translate that configuration into a format that the sidecar can understand. The configuration must then be distributed to all of the sidecar proxies.

Typically, the further away from the proxy you get, the more opinionated the system becomes. For example, a user who runs on-prem in a data center on bare-metal machines will have a vastly different service discovery process than someone running inside a CaaS system hosted by a cloud provider. The goal of the sidecar proxy/data plane is to provide a consistent configuration API that can be targeted. In the simplest form, a centralized configuration generator might work like this:

1. Look for global system changes that require data plane modification.
2. Generate new configuration for every proxy in the system.
3. Deploy the configuration changes to every proxy in the system via some mechanism.
4. Force the proxies to reload their configurations.

SmartStack based on HAProxy essentially works as previously described and has been deployed successfully by many companies.

<a id="ref-idm45637750000664"></a>More complex sidecar proxies provide a dynamic configuration API, as shown in [Figure 26-3](#ref-service_mesh_with_dynamic_configuration_a). The API is used to deliver route table changes, backend host changes, what ports to listen on, and what to do when a new connection is received. This architecture allows a centralized management service to control all of the proxies, much like a central control room oversees a subway network (to continue with the subway analogy). In general, the more logic that can be moved to a central location, the easier the system is to manage; a fleshed-out API allows the bootstrap configuration of each sidecar proxy to be trivial and essentially just know how to talk to the management server. All configuration from then on is centrally governed and thus avoids any extra infrastructure to deploy configuration files, drain traffic, force the proxy to restart, and so on.

<a id="ref-service_mesh_with_dynamic_configuration_a"></a>

![Service mesh with dynamic configuration APIs](assets/ssre_2603.png)

<em>Figure 26-3. Service mesh with dynamic configuration APIs</em>

<a id="ref-service_mesh_in_practice"></a>

## The Service Mesh in Practice

<a id="ref-ch26.html4"></a>Although the service mesh concept has only recently gained favor among the microservice community, there are already several competing solutions and large deployments. Proxy solutions include HAProxy, NGINX, Linkerd, Traefik, and Envoy. Fully managed solutions include SmartStack (built on HAProxy) and Istio (built on Envoy and now also supporting Linkerd). What follows is a short description of Lyft’s transition from a monolithic application to a complete service mesh architecture built on top of Envoy. This is by no means the only service mesh success story, but it’s one I am familiar with (I am the creator of Envoy) and will hopefully provide some flavor to the generic service mesh architecture description that most of this chapter has endeavored to describe.

<a id="ref-origin_and_development_of_envoy_at_lyft"></a>

### The Origin and Development of Envoy at Lyft

<a id="ref-idm45637749976952"></a><a id="ref-idm45637749981512"></a><a id="ref-idm45637749980120"></a>By early 2015, Lyft had a primarily monolithic PHP application backed by MongoDB along with tens of microservices written in Python. The application at that time was deployed in a single region within AWS. Lyft had decided to make the jump to a microservice architecture for the same reasons that almost everyone else does: decoupling and increased agility. However, early attempts at decomposition were not going well, primarily due to all of the reasons already laid out in this chapter. <em>The network is inherently unreliable</em>. Lyft developers were having a tremendous amount of trouble debugging network failures and tail latency issues. In some cases, planned services were aborted and more features were added to the monolith because the network was deemed too unreliable to support the workloads. It’s important to also note that Lyft does not currently have an SRE-like job title; all developers are expected to operate their services at a high level of reliability. (The industry move toward DevOps is extremely interesting and worthy of its own chapter; I touch on some of the implications as it relates to Lyft’s service mesh migration in a few moments.)

Envoy began development in the same early 2015 timeframe. The goal of the project was to build a very high-performance network substrate that Lyft developers trusted and would ultimately be fully transparent. This did not happen overnight. Envoy was first deployed at Lyft as an edge proxy to replace and enhance the existing AWS ELB fleet. Immediately, the enhanced observability and protocol support proved to be immensely valuable for triaging and debugging product issues.

After the deployment of Envoy as Lyft’s edge proxy, the development effort moved on to helping with MongoDB stability. We added a Binary JSON (BSON) parser that can inspect MongoDB traffic as well as a raw TCP proxy that could help with limiting the number of connections between our application and the database. Later, we added global rate-limiting support between our applications and the database. Envoy allowed these enhancements to be immediately provided across all of our application stacks without modification.

Over time, Envoy was deployed as a sidecar alongside every application at Lyft. During this time, we removed all internal centralized load balancers, built an eventually consistent service discovery system and API, and deployed a dense HTTP/2 mesh between all Envoys. The presence of the service mesh unlocks a tremendous number of features for Lyft developers, all of which have already been described in this chapter.

How Lyft configures and operates Envoy has also evolved over time. Originally, all configurations were handwritten and deployed alongside the binary via an eventually consistent deploy process and using Salt. Over time this switched to templated and partially machine-generated configurations using Python and Jinja. As of this writing, Lyft (and most other users of Envoy) is moving toward a fully centralized configuration system supported by a complete set of <em>discovery</em> APIs.

The net result of deploying Envoy at Lyft has been that <em>developers no longer consider the network when building applications</em>. When network problems do occur, developers have the tooling in place to help discover and remediate the issue quickly. The networking substrate deployed at Lyft has increased developer productivity, increased overall success rate, and decreased Mean Time to Recovery (MTTR) during incidents.

<a id="ref-operating_envoy_at_lyft"></a>

### Operating Envoy at Lyft

<a id="ref-ch26.html5"></a><a id="ref-ch26.html6"></a><a id="ref-ch26.html7"></a>As I already described, for better or worse Lyft does not have an SRE-like job title. Instead, all developers are expected to be reliability engineers as well. I lead the network team at Lyft, and in addition to developing Envoy we also operate it. Although I have strong opinions about the emergence of DevOps culture in general (out of scope for this chapter), for a system component such as Envoy, I think having the developers of the system also operate it has been a forcing function toward making sure the service mesh truly lives up to the hype of creating a transparent network. In the following subsections, I briefly summarize a few of the more interesting learnings in this regard.

<a id="ref-operational_learnings"></a>

#### Operational learnings

**<dfn>Automated creation of default dashboards, traces, logs, and alarms</dfn>**

<a id="ref-idm45637749966952"></a>At Lyft, we have machine created dashboards for every service that includes Envoy-related stats, logging, and tracing. Off of this data, we automatically create alarms for each service. This creates an operational baseline for every service, which makes it much easier to dive in and begin debugging issues. Additionally, we have a service-to-service dashboard that allows the user to select both the egress and ingress service from drop-down lists and immediately see pertinent statistics for that hop. Finally, we have a “global” Envoy dashboard, which aggregates service mesh-wide statistics into a single place and allows trivial inspection of system-wide health.

**<dfn>Documentation</dfn>**

<a id="ref-idm45637749952888"></a>I can’t state enough how important documentation is and how much we underinvest in it within the industry. Documentation is even more important in a DevOps environment; although we expect all developers to be reliability engineers, in reality the base of knowledge in the field varies greatly. My team spends a tremendous amount of time helping debug system-wide issues, and without quality documentation that we can point developers to, we would be overrun. This primarily equates to an entire set of Lyft internal Envoy documentation about Lyft-specific dashboards, alarms, runbooks, FAQs, configuration guides, and so on, which are more specific than the public Envoy documentation and more accessible to developers without networking experience.

**<dfn>Templated configuration generation</dfn>**

Envoy configuration is extremely complex. We allow development teams at Lyft the flexibility to alter only a tiny portion of it via templates that the network team controls. This allows there to be consistency for most of the system, making it easier to understand in aggregate, while still allowing local flexibility where appropriate (e.g., custom circuit-breaking settings per service).

**<dfn>Hot restart for easy roll-forward and rollback</dfn>**

Lyft, like many organizations, does not currently have access to an immutable container deployment system in production. Envoy has robust “hot restart” functionality, which means that it can be fully restarted, including both configuration and binary, without dropping any connections. This allows us to deploy and roll back quickly and easily.

**<dfn>Administration endpoint for on-node debugging</dfn>**

Envoy provides a robust set of local administration endpoints that are designed to be human readable and easy to interact with. Although it’s nice to aim to never have to log into a host and look at something, in reality reliability engineers do this all the time, and having easy access to runtime information is critical for operational agility.

<a id="ref-development_learnings"></a>

#### Development learnings

**<dfn>Decoupled sidecar deploy process</dfn>**

<a id="ref-idm45637749962824"></a>To truly realize the benefits of the sidecar proxy model in terms of development agility, we allow Envoy to be deployed fully through staging, canary, and production independent of every application. This allows us to roll out new features, fixes, and debugging tools independent of the application deploy process.

<a id="ref-technical_learnings"></a>

#### Technical learnings

**<dfn>Address resolution protocol (ARP) tables</dfn>**

<a id="ref-idm45637749955288"></a><a id="ref-idm45637749960440"></a>Why am I bringing up ARP? This is the most interesting bug that we faced when deploying Envoy at Lyft and something any large service mesh deployment will need to be aware of. ARP is the process by which IP addresses are converted into next-hop MAC addresses (L3 to L2). Kernels contain an ARP cache, which stores the most recently used mappings. In general, any thrashing in this cache will lead to horrendous performance because re-resolution will need to occur repeatedly as cache entries are flushed. The kernel cache size typically defaults to a relatively small value that is tuned for traditional IP-based networks in which the number of immediate L2 neighbors that a node talks to is small. <em>This is not necessarily true for a service mesh!</em> Some modern network designs utilize large and flat L3 IP subnets. In these designs, if a host can communicate with any other host in the subnet (especially if not using intermediate load balancers), the number of neighbors might be large. At Lyft, we had to increase the default size of the per-node ARP cache to account for this reality. On Linux this involves tuning kernel parameters such as `net.ipv4.neigh.default.gc_thresh1` (and other related values). Other operating systems have similar settings.

**<dfn>File descriptor limits</dfn>**

Somewhat related to ARP table size, it’s also important that the sidecar proxy be allowed to create a large number of file descriptors because the proxy will end up creating a large number of mesh connections. Additionally, and primarily based on one extremely bad production outage, Envoy treats a failure to create a file descriptor the same as an out-of-memory (OOM) condition: a fatal crashing error. At runtime, exhausting the number of allowed file descriptors can be extremely difficult to diagnose. Making the condition (which should never happen, given proper configuration) a fatal error leads to greater visibility into a serious problem and ultimately greater reliability.

Overall, the deployment and operation of a service mesh via Envoy at Lyft has been relatively smooth given the focus on incremental delivery, ease of operations, and the points that we just discussed<a id="ref-idm45637749930552"></a><a id="ref-idm45637749931304"></a><a id="ref-idm45637749929128"></a>.<a id="ref-idm45637749936312"></a>

<a id="ref-future_of_the_service_mesh"></a>

## The Future of the Service Mesh

Service mesh development across both sidecar proxies as well as management systems is going to see a large amount of investment over the next 5 to 10 years across both software vendors as well as the large cloud vendors. The benefits to application developers and reliability engineers are tremendous; after an engineer uses and operates a microservice built on top of a well-functioning service mesh, it is very unlikely that they will ever want to deploy an application without one again. The benefits obtained for free are too large.<a id="ref-idm45637749927464"></a><a id="ref-idm45637749926152"></a>

<a id="ref-recommended_reading-id00008"></a>

## Further Reading

- [Envoy proxy](https://www.envoyproxy.io/)
- [“Service mesh data plane vs. control plane”](https://medium.com/@mattklein123/service-mesh-data-plane-vs-control-plane-2774e720f7fc)
- [Istio service mesh](https://istio.io/)
- [“Lyft’s Envoy dashboards”](https://blog.envoyproxy.io/lyfts-envoy-dashboards-5c91738816b1?gi=8f2449271a3d)
- [“The universal data plane API”](https://blog.envoyproxy.io/the-universal-data-plane-api-d15cec7a)
- [“Microservices Patterns With Envoy Sidecar Proxy: The series”](http://blog.christianposta.com/microservices/00-microservices-patterns-with-envoy-proxy-series/)
- [“Introduction to modern network load balancing and proxying”](https://blog.envoyproxy.io/introduction-to-modern-network-load-balancing-and-proxying-a57f6ff80236)
- [“Embracing eventual consistency in SoA networking”](https://blog.envoyproxy.io/embracing-eventual-consistency-in-soa-networking-32a5ee5d443d)

<a id="ref-idm45637749917128"></a>

## Bio

Matt Klein is a software engineer at Lyft and the creator of Envoy. Matt has been working on operating systems, virtualization, distributed systems, and networking, and making systems easy to operate, for more than 15 years across a variety of companies. Some highlights include leading the development of Twitter’s C++ L7 edge proxy and working on high-performance computing and networking in Amazon’s EC2.

## Notes

<a id="ref-ch29ftnref1"></a><sup>[1](#ref-ch29ftnref1-marker)</sup> “New” is used here in a very loose sense. Nothing is really ever new in computing. Service meshes have origins going all the way back to mainframes and Enterprise Service Buses (ESBs).

<a id="ref-ch29ftnref2"></a><sup>[2](#ref-ch29ftnref2-marker)</sup> The writings of Martin Fowler ([<em>https://martinfowler.com/microservices/</em>](https://martinfowler.com/microservices/)) are probably the most well known on this topic.

<a id="ref-ch29ftnref3"></a><sup>[3](#ref-ch29ftnref3-marker)</sup> The typical solution to this problem is to install a high-performance proxy such as HAProxy alongside the application. This pattern has been used for many years, and in some sense, it can be considered a precursor to the full-service mesh.
