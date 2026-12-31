{
  "title": "7. Simplicity",
  "heading": "Chapter 7. Simplicity",
  "weight": 15,
  "translationKey": "sre-workbook/07-simplicity",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch07.html",
  "previous": "06-eliminating-toil",
  "following": "08-00-part-ii-practices"
}

<a id="ref-simplicity"></a>

<em>By John Lunney, Robert van Gent, and Scott Ritchie<br> with Diane Bates and Niall Richard Murphy</em>

> <em>A complex system that works is invariably found to have evolved from a simple system that worked.</em>
>
> [Gall’s Law](http://bit.ly/2syRTi5)

Simplicity is an important goal for SREs, as it strongly correlates with reliability: simple software breaks less often and is easier and faster to fix when it does break. Simple systems are easier to understand, easier to maintain, and easier to test.

For SREs, simplicity is an end-to-end goal: it should extend beyond the code itself to the system architecture and the tools and processes used to manage the software lifecycle. This chapter explores some examples that demonstrate how SREs can measure, think about, and encourage simplicity.

<a id="ref-measuring_complexity"></a>

<a id="sec-1"></a>

## Measuring Complexity

Measuring the complexity of software systems is not an absolute science. <a id="ref-ix_compmea"></a>There are a number of ways to measure software code complexity, most of which are quite objective.<sup><a id="ref-ch07fn1-marker"></a>[1](#ref-ch07fn1)</sup> Perhaps the best-known and most widely available standard is [cyclomatic code complexity](http://bit.ly/1nKIrVc), which measures the number of distinct code paths through a specific set of statements. For example, a block of code with no loops or conditionals has a cyclomatic complexity number (CCN) of 1. <a id="ref-idm140087957014032"></a><a id="ref-idm140087957008240"></a><a id="ref-idm140087957007232"></a>The software community is actually quite good at measuring code complexity, and there are measurement tools for a number of integrated development environments (including Visual Studio, Eclipse, and IntelliJ). We’re less adept at understanding whether the resulting measured complexity is necessary or accidental, how the complexity of one method might influence a larger system, and which approaches are best for refactoring.

On the other hand, formal methodologies for measuring system complexity are rare.<sup><a id="ref-ch07fn2-marker"></a>[2](#ref-ch07fn2)</sup> You might be tempted to try a CCN-type approach of counting the number of distinct entities (e.g., microservices) and possible communication paths between them. However, for most sizable systems, that number can grow hopelessly large very quickly.<a id="ref-idm140087957001776"></a>

Some more practical proxies for systems-level complexity include:

**<dfn>Training time</dfn>**

How long does it take a new team member to go on-call? Poor or missing documentation can be a significant source of subjective complexity.

**<dfn>Explanation time</dfn>**

How long does it take to explain a comprehensive high-level view of the service to a new team member (e.g., diagram the system architecture on a whiteboard and explain the functionality and dependencies of each component)?

**<dfn>Administrative diversity</dfn>**

How many ways are there to configure similar settings in different parts of the system? Is configuration stored in a centralized place, or in multiple locations?

**<dfn>Diversity of deployed configurations</dfn>**

How many unique configurations are deployed in production (including binaries, binary versions, flags, and environments)?

**<dfn>Age</dfn>**

How old is the system? [Hyrum’s Law](http://www.hyrumslaw.com/) states that over time, the users of an API depend on every aspect of its implementation, resulting in fragile and unpredictable behaviors.<a id="ref-idm140087956993728"></a>

While measuring complexity is occasionally worthwhile, it’s difficult. However, there seems to be no serious opposition to the observations that:

- In general, complexity will increase in living software systems unless there is a countervailing effort.
- Providing that effort is a worthwhile thing to do.<a id="ref-idm140087956988432"></a>

<a id="ref-simplicity_is_end_to_endcomma_and_sres_ar"></a>

<a id="sec-2"></a>

## Simplicity Is End-to-End, and SREs Are Good for That

Generally, production systems are not designed in a holistic fashion; rather, they grow organically.<a id="ref-ix_simpl"></a> They accumulate components and connections over time as teams add new features and launch new products. While a single change might be relatively simple, every change impacts the components around it. Therefore, overall complexity can quickly become overwhelming. For example, adding retries in one component might overload a database and destabilize the whole system, or make it harder to reason about the path a given query follows through the system.

Frequently, the cost of complexity does not directly affect the individual, team, or role that introduces it—in economic terms, complexity is an externality. Instead, complexity impacts those who continue to work in and around it. Thus, it is important to have a champion for end-to-end system simplicity.

SREs are a natural fit for this role because their work requires them to treat the system as a whole.<sup><a id="ref-ch07fn3-marker"></a>[3](#ref-ch07fn3)</sup> In addition to supporting their own services, SREs must also have insight into the systems their service interacts with. Google’s product development teams often don’t have visibility on production-wide issues, so they find it valuable to consult SREs for advice on the design and operation of their systems.

> **Note**
>
> <strong>Reader action:</strong> Before an engineer goes on-call for the first time, encourage them to draw (and redraw) system diagrams. Keep a canonical set of diagrams in your documentation: they’re useful to new engineers and help more experienced engineers keep up with changes.

In our experience, product developers usually end up working in a narrow subsystem or component. <a id="ref-idm140087956980864"></a>As a result, they don’t have a mental model for the overall system, and their teams don’t create system-level architecture diagrams. These diagrams are useful because they help team members visualize system interactions and articulate issues using a common vocabulary. More often than not, we find the SRE team for the service draws the system-level architecture diagrams.

> **Note**
>
> <strong>Reader action:</strong> Ensure that an SRE reviews all major design docs, and that the team documents show how the new design affects the system architecture. If a design adds complexity, the SRE might be able to suggest alternatives that simplify the system.

<a id="ref-case_study_1_end_to_end_api_simplicity"></a>

<a id="sec-3"></a>

### Case Study 1: End-to-End API Simplicity

<a id="ref-background-id00022"></a>

<a id="sec-4"></a>

#### Background

In a previous role, one of the chapter authors worked at a startup that used a key/value `bag` data structure in its core libraries. <a id="ref-idm140087956969920"></a><a id="ref-idm140087956976464"></a>RPCs (remote procedure calls) took a `bag` and returned a `bag`; actual parameters were stored as key/value pairs inside the `bag`. The core libraries supported common operations on `bag`s, such as serialization, encryption, and logging. All of the core libraries and APIs were extremely simple and flexible—success, right?

Sadly, no: the clients of the libraries ended up paying a penalty for the abstract nature of the core APIs. The set of keys and values (and value types) needed to be carefully documented for each service, but usually weren’t. In addition, maintaining backward/forward compatibility became difficult as parameters were added, removed, or changed over time.

<a id="ref-lessons_learned-id00023"></a>

<a id="sec-5"></a>

#### Lessons learned

Structured data types like [Google’s Protocol Buffers](http://bit.ly/1HhFC5L) or [Apache Thrift](https://thrift.apache.org/) might seem more complex than their abstract general-purpose alternatives, but they result in simpler end-to-end solutions because they force upfront design decisions and documentation.

<a id="ref-case_study_2_project_lifecycle_complexity"></a>

<a id="sec-6"></a>

### Case Study 2: Project Lifecycle Complexity

When you review the tangled spaghetti of your existing system, it might be tempting to replace it wholesale with a new, clean, simple system that solves the same problem.<a id="ref-idm140087956959584"></a><a id="ref-idm140087956957072"></a><a id="ref-idm140087956955648"></a> Unfortunately, the cost of creating a new system while maintaining the current one might not be worthwhile.

<a id="ref-background-id00024"></a>

<a id="sec-7"></a>

#### Background

[Borg](http://bit.ly/2LgqcTd) is Google’s internal container management system.<a id="ref-idm140087956950736"></a> It runs huge numbers of Linux containers and has a wide variety of usage patterns: batch versus production, pipelines versus servers, and more. Over the years, Borg and its surrounding ecosystem grew as hardware changed, features were added, and its scale increased.

[Omega](http://bit.ly/2HdcFJo) was intended to be a more principled, cleaner version of Borg that supported the same use cases.<a id="ref-idm140087956947504"></a> However, the planned switch from Borg to Omega had a few serious problems:

- Borg continued to evolve as Omega was developed, so Omega was always chasing a moving target.
- Early estimates of the difficulty of improving Borg proved overly pessimistic, while the expectations for Omega proved overly optimistic (in practice, the grass isn’t always greener).
- We didn’t fully appreciate how difficult it would be to migrate from Borg to Omega. Millions of lines of configuration code across thousands of services and many SRE teams meant that the migration would be extremely costly in terms of engineering and calendar time. During the migration period, which would likely take years, we’d have to support and maintain both systems.

<a id="ref-what_we_decided_to_do-id00025"></a>

<a id="sec-8"></a>

#### What we decided to do

[Eventually](https://sreworkbook.page.link/6DtX), we fed some of the ideas that emerged while designing Omega back into Borg. We also used many of Omega’s concepts to jump-start [Kubernetes](https://kubernetes.io/), an open source container management system.<a id="ref-idm140087956942416"></a>

<a id="ref-lessons_learned-id00026"></a>

<a id="sec-9"></a>

#### Lessons learned

When considering a rewrite, think about the full project lifecycle, including development toward a moving target, a full migration plan, and extra costs you might incur during the migration time window. Wide APIs with lots of users are very hard to migrate. Don’t compare the expected result to your current system. Instead, compare the expected result to what your current system would look like if you invested the same effort in improving it. Sometimes a rewrite is the best way forward, but make sure you’ve weighed the costs and benefits and that you don’t underestimate the costs.

<a id="ref-regaining_simplicity"></a>

<a id="sec-10"></a>

## Regaining Simplicity

Most simplification work consists of removing elements from a system. Sometimes simplification is direct (e.g., removing a dependency on an unused piece of data fetched from a remote system). Other times, simplification requires redesign. For example, two parts of a system might need access to the same remote data. Rather than fetch it twice, a simpler system might fetch the data once and forward the result.

Whatever the work, leadership must ensure that simplification efforts are celebrated and explicitly prioritized. Simplification is efficiency—instead of saving compute or network resources, it saves engineering time and cognitive load. Treat successful simplification projects just as you treat useful feature launches, and measure and celebrate code addition and removal equally.<sup><a id="ref-ch07fn4-marker"></a>[4](#ref-ch07fn4)</sup> For example, Google’s intranet displays a “Zombie Code Slayer” badge for engineers that delete significant amounts of code.

Simplification is a feature. You need to prioritize and staff simplification projects and reserve time for SREs to work on them. If product developers and SREs do not see simplification projects as beneficial to their careers, they won’t undertake these projects. Consider making simplicity an explicit goal for particularly complex systems or overloaded teams. Create a separate bucket of time to do this work. For example, reserve 10% of engineering project time for “simplicity” projects.<sup><a id="ref-ch07fn5-marker"></a>[5](#ref-ch07fn5)</sup>

> **Note**
>
> <strong>Reader action:</strong> Have engineers brainstorm known complexities in the system and discuss ideas to reduce them.

As a system grows in complexity, there is a temptation to split SRE teams, focusing each new team on smaller parts of the system. While this is sometimes necessary, the reduced scope of the new teams might lessen their motivation or ability to drive larger simplification projects. Consider designating a small rotating group of SREs who maintain working knowledge of the entire stack (likely with less depth), and can push for conformity and simplification across it.

As previously mentioned, the act of diagramming your system can help you identify deeper design problems that hinder your ability to understand the system and predict its behavior. For example, when diagramming your system, you might look for the following:

**<dfn>Amplification</dfn>**

When a call returns an error or times out and is retried on several levels, it causes the total number of RPCs to multiply.

**<dfn>Cyclic dependencies</dfn>**

When a component depends on itself (often indirectly), system integrity can be gravely compromised—in particular, a cold start of the whole system might become impossible.

<a id="ref-case_study_3_simplification_of_the_displa"></a>

<a id="sec-11"></a>

### Case Study 3: Simplification of the Display Ads Spiderweb

<a id="ref-background-id00027"></a>

<a id="sec-12"></a>

#### Background

Google’s Display Ads business has many related products, including some that originated from acquisitions (DoubleClick, AdMob, Invite Media, etc.).<a id="ref-idm140087956918144"></a><a id="ref-idm140087956917504"></a> These products had to be adapted to work with Google infrastructure and existing products. For example, we wanted a website using DoubleClick for Publishers to be able to show ads chosen by Google’s AdSense; similarly, we wanted bidders using DoubleClick Bid Manager to have access to the real-time auctions run on Google’s Ad Exchange.

These independently developed products formed a system of interconnected backends that was difficult to reason about. Observing what happened to traffic as it passed through components was difficult, and provisioning the right amount of capacity for each piece was inconvenient and imprecise. At one point, we added tests to make sure we had removed all infinite loops in the query flow.

<a id="ref-what_we_decided_to_do-id00028"></a>

<a id="sec-13"></a>

#### What we decided to do

Ads serving SREs were the natural drivers for standardization: while each component had a specific developer team, SREs were on-call for the entire stack. One of our first undertakings was to draft uniformity standards and work with developer teams to incrementally adopt them. These standards:

- Established a single way to copy large data sets
- Established a single way to perform external data lookups
- Provided common templates for monitoring, provisioning, and configuration

Before this initiative, separate <a id="ref-idm140087956913520"></a>programs provided frontend and auction functionality for each product. As shown in [Figure 7-1](#ref-previouslycomma_an_ad_request_might_hit_b), when an ad request might hit two targeting systems, we rewrote the request to meet the expectations of the second system. This required additional code and processing, and it also opened the possibility of undesirable loops.

<a id="ref-previouslycomma_an_ad_request_might_hit_b"></a>

![Previously, an ad request might hit both the AdMob and AdSense systems](assets/tsrw_0701.png)

<em>Figure 7-1. Previously, an ad request might hit both the AdMob and AdSense systems</em>

To simplify the system, we added logic to common programs that satisfied all of our use cases, along with flags to guard the programs. Over time, we removed the flags and consolidated the functionality into fewer server backends.

Once the servers were unified, the auction server could talk to both targeting servers directly. As shown in [Figure 7-2](#ref-unified_auction_server_now_performs_a_dat), when multiple targeting servers needed data lookups, the lookup needed to happen only once in the unified auction server.

<a id="ref-unified_auction_server_now_performs_a_dat"></a>

![The unified auction server now performs a data lookup only once](assets/tsrw_0702.png)

<em>Figure 7-2. The unified auction server now performs a data lookup only once</em>

<a id="ref-lessons_learned-id00029"></a>

<a id="sec-14"></a>

#### Lessons learned

It’s best to integrate an already running system into your own infrastructure incrementally.

Just as the presence of very similar functions in a single program represents a “code smell” that indicates deeper design problems, redundant lookups in a single request represent a “system smell.”

When you create well-defined standards with buy-in from SRE and developers, you can provide a clear blueprint for removing complexity that managers are more likely to endorse and reward.

<a id="ref-case_study_4_running_hundreds_of_microser"></a>

<a id="sec-15"></a>

### Case Study 4: Running Hundreds of Microservices on a Shared Platform

<em>by Mike Curtis</em>

<a id="ref-background-id00030"></a>

<a id="sec-16"></a>

#### Background

Over the past 15 years, Google has developed multiple successful product verticals (Search, Ads, and Gmail, to name a few) and produced a steady stream of new and refactored systems.<a id="ref-idm140087956893568"></a><a id="ref-idm140087956891808"></a> Many of these systems have a dedicated SRE team and a corresponding domain-specific production stack that includes a bespoke development workflow, continuous integration and continuous delivery (CI/CD) software cycles, and monitoring. These unique production stacks incur significant overhead in terms of maintenance, development costs, and independent SRE engagement. They also make it harder to move services (or engineers!) between teams, or to add new services.

<a id="ref-what_we_decided_to_do-id00031"></a>

<a id="sec-17"></a>

#### What we decided to do

A set of SRE teams in the social networking space worked to converge the production stacks for their services into a single managed microservices platform, managed by a single group of SREs. The shared platform is compliant with best practices, and it bundles and automatically configures many previously underused features that improve reliability and facilitate debugging. Regardless of their SRE engagement level, new services within the scope of the SRE team were required to use the common platform, and legacy services had to either migrate to the new platform or be phased out.

After its success in the social network space, the shared platform is gaining adoption with other SRE and non-SRE teams across Google.

<a id="ref-design"></a>

<a id="sec-18"></a>

#### Design

We used microservices so we could quickly update and deploy features—a single monolithic service changes slowly. Services are <em>managed</em>, not <em>hosted</em>: rather than removing control and responsibility from individual teams, we empower them to manage their services effectively themselves. We provide workflow tools that service teams can use to release, monitor, and more.

The tools we provide include a UI, API, and a command-line interface that SREs and developers use to interact with their stack. The tools make the developer experience feel unified, even when it involves many underlying systems.

<a id="ref-outcomes"></a>

<a id="sec-19"></a>

#### Outcomes

The platform’s high quality and feature set had an unexpected benefit: developer teams can run hundreds of services without any deep SRE engagement.

The common platform also changed the SRE-developer relationship. As a result, <em>tiered</em> SRE engagement is becoming common at Google.<a id="ref-idm140087956881552"></a> Tiered engagement includes a spectrum of SRE involvement, ranging from light consulting and design reviews to deep engagement (i.e., SREs share on-call duties).

<a id="ref-lessons_learned-id00032"></a>

<a id="sec-20"></a>

#### Lessons learned

Shifting from sparse or ill-defined standards to a highly standardized platform is a long-term investment. Each step might feel incremental, but ultimately, these steps reduce overhead and make running services at scale possible.

It’s important that developers see the value in such a transition. Aim for incremental productivity wins that are unlocked at each stage of development. Don’t try to convince people to perform a huge refactor that pays off only at the very end.

<a id="ref-case_study_5_pdns_no_longer_depends_on_it"></a>

<a id="sec-21"></a>

### Case Study 5: pDNS No Longer Depends on Itself

<a id="ref-background-id00033"></a>

<a id="sec-22"></a>

#### Background

When a client in Google production wants to look up the IP address for a service, it often uses a lookup service called Svelte.<a id="ref-idm140087956870608"></a><a id="ref-idm140087956873616"></a> In the past, to find the IP address for Svelte, the client used a Google naming service called pDNS (Production DNS). The pDNS service is accessed through a load balancer, which looks up the IP addresses for the actual pDNS servers…using Svelte.<a id="ref-idm140087956865248"></a>

<a id="ref-problem_statement-id00034"></a>

<a id="sec-23"></a>

#### Problem statement

pDNS had a transitive dependency on itself, which was unintentionally introduced at some point and only later identified as a reliability concern. Lookups normally didn’t run into issues because the pDNS service is replicated, and the data needed to break out of the dependency loop was always available somewhere in Google production. However, a cold start would have been impossible. In the words of one SRE, “We were like cave dwellers who could only light fires by running with a torch lit from the last campfire.”

<a id="ref-what_we_decided_to_do-id00035"></a>

<a id="sec-24"></a>

#### What we decided to do

We modified a low-level component in Google production to maintain a list of current IP addresses for nearby Svelte servers in local storage for all Google production machines. In addition to breaking the circular dependency described earlier, this change also eliminated an implicit dependency on pDNS for most other Google services.

To avoid similar issues, we also introduced a method for whitelisting the set of services allowed to communicate with pDNS, and slowly worked to reduce that set. As a result, each service lookup in production now has a simpler and more reliable path through the system.

<a id="ref-lessons_learned-id00036"></a>

<a id="sec-25"></a>

#### Lessons learned

Be careful about your service’s dependencies—use an explicit whitelist to prevent accidental additions. Also, be on the lookout for circular dependencies.

<a id="ref-conclusion-id00037"></a>

<a id="sec-26"></a>

## Conclusion

Simplicity is a natural goal for SREs because simple systems tend to be reliable and easy to run. It’s not easy to quantitatively measure simplicity (or its inverse, complexity) for distributed systems, but there are reasonable proxies, and it’s worth picking some and working to improve them.

Because of their end-to-end understanding of a system, SREs are in an excellent position to identify, prevent, and fix sources of complexity, whether they are found in software design, system architecture, configuration, deployment processes, or elsewhere. SREs should be involved in design discussions early on to provide their unique perspective about the costs and benefits of alternatives, with a particular eye toward simplicity. SREs can also proactively develop standards to homogenize production.

As an SRE, pushing for simplicity is an important part of your job description. We strongly recommend that SRE leadership empower SRE teams to push for simplicity, and to explicitly reward these efforts. Systems inevitably creep toward complexity as they evolve, so the fight for simplicity requires continuous attention and commitment—but it is very much worth pursuing.<a id="ref-idm140087956856864"></a>

## Notes

<a id="ref-ch07fn1"></a><sup>[1](#ref-ch07fn1-marker)</sup> If you’re interested in learning more, read this recent [review](https://arxiv.org/abs/1608.01533) of trends in software complexity, or read Horst Zuse, <em>Software Complexity: Measures and Methods</em> (Berlin: Walter de Gruyter, 1991).

<a id="ref-ch07fn2"></a><sup>[2](#ref-ch07fn2-marker)</sup> Although there are examples of it—for example, [“Automated Formal Reasoning about AWS Systems”](http://bit.ly/2spRz6g).

<a id="ref-ch07fn3"></a><sup>[3](#ref-ch07fn3-marker)</sup> As a result, SRE may be a useful investment for product development leads who wish to attack complexity as a proxy for technical debt, but find it hard to justify that work within the scope of their existing team.

<a id="ref-ch07fn4"></a><sup>[4](#ref-ch07fn4-marker)</sup> As Dijkstra [said](http://bit.ly/2xwycxq), “If we wish to count lines of code, we should not regard them as ‘lines produced’ but as ‘lines spent.’”

<a id="ref-ch07fn5"></a><sup>[5](#ref-ch07fn5-marker)</sup> Reserving some portion of time for simplicity projects (10%, for example) doesn’t mean the team has a green light to introduce complexity with the other 90%. It just means you are setting aside some effort with the specific goal of simplification.
