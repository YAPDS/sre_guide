{
  "title": "Part III - Practices",
  "heading": "Part III. Practices",
  "slug": "part-iii-practices",
  "weight": 15,
  "source": "https://sre.google/sre-book/part-III-practices/",
  "license": "CC BY-NC-ND 4.0",
  "previous": "09-simplicity",
  "following": "10-practical-alerting-from-time-series-data"
}

<a id="part_sre-practices"></a>

Put simply, SREs run services—a set of related systems, operated for users, who may be internal or external—and are ultimately responsible for the health of these services. Successfully [operating a service](01-Introduction.md)entails a wide range of activities: developing monitoring systems, planning capacity, responding to incidents, ensuring the root causes of outages are addressed, and so on. This section addresses the theory and practice of an SRE’s day-to-day activity: building and operating large [distributed computing systems.](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md)

We can characterize the health of a service—in much the same way that Abraham Maslow categorized human needs [\[Mas43\]](36-Bibliography.md#Mas43)—from the most basic requirements needed for a system to function as a service at all to the higher levels of function—permitting self-actualization and taking active control of the direction of the service rather than reactively fighting fires. This understanding is so fundamental to how we evaluate services at Google that it wasn’t explicitly developed until a number of Google SREs, including our former colleague Mikey Dickerson,<sup><a id="id-dA2uaIyFqF4-marker"></a>[41](#id-dA2uaIyFqF4)</sup> temporarily joined the radically different culture of the United States government to help with the launch of <em>healthcare.gov</em> in late 2013 and early 2014: they needed a way to explain how to increase systems’ reliability.

We’ll use this hierarchy, illustrated in [Figure 3-1](#fig_part-practices_reliability-hierarchy), to look at the elements that go into making a service reliable, from most basic to most advanced.

<a id="fig_part-practices_reliability-hierarchy"></a>

![Service Reliability Hierarchy.](assets/ba2cce0c386bebcc269da01104504dc7.webp) 

<em>Figure III-1. Service Reliability Hierarchy</em>

Monitoring

Without monitoring, you have no way to tell whether the service is even working; absent a thoughtfully designed monitoring infrastructure, you’re flying blind. Maybe everyone who tries to use the website gets an error, maybe not—but you want to be aware of problems before your users notice them. We discuss tools and philosophy in [Practical Alerting from Time-Series Data](10-Practical-Alerting-from-Time-Series-Data.md).

Incident Response

SREs don’t go on-call merely for the sake of it: rather, on-call support is a tool we use to achieve our larger mission and remain in touch with how distributed computing systems actually work (and fail!). If we could find a way to relieve ourselves of carrying a pager, we would. In [Being On-Call](11-Being-On-Call.md), we explain how we balance on-call duties with our other responsibilities.

Once you’re aware that there is a problem, how do you make it go away? That doesn’t necessarily mean fixing it once and for all—maybe you can stop the bleeding by reducing the system’s precision or turning off some features temporarily, allowing it to gracefully degrade, or maybe you can direct traffic to another instance of the service that’s working properly. The details of the solution you choose to implement are necessarily specific to your service and your organization. Responding effectively to incidents, however, is something applicable to all teams.

Figuring out what’s wrong is the first step; we offer a structured approach in [Effective Troubleshooting](12-Effective-Troubleshooting.md).

During an incident, it’s often tempting to give in to adrenalin and start responding ad hoc. We advise against this temptation in [Emergency Response](13-Emergency-Response.md), and counsel in [Managing Incidents](14-Managing-Incidents.md), that managing incidents effectively should reduce their impact and limit outage-induced anxiety.

Postmortem and Root-Cause Analysis

We aim to be alerted on and manually solve only new and exciting problems presented by our service; it’s woefully boring to "fix" the same issue over and over. In fact, this mindset is one of the key differentiators between the SRE philosophy and some more traditional operations-focused environments. This theme is explored in two chapters.

Building a blameless postmortem culture is the first step in understanding what went wrong (and what went right!), as described in [Postmortem Culture: Learning from Failure](15-Postmortem-Culture-Learning-from-Failure.md).

Related to that discussion, in [Tracking Outages](16-Tracking-Outages.md), we briefly describe an internal tool, the outage tracker, that allows SRE teams to keep track of recent production incidents, their causes, and actions taken in response to them.

Testing

Once we understand what tends to go wrong, our next step is attempting to prevent it, because an ounce of prevention is worth a pound of cure. Test suites offer some assurance that our software isn’t making certain classes of errors before it’s released to production; we talk about how best to use these in [Testing for Reliability](17-Testing-for-Reliability.md).

Capacity Planning

In [Software Engineering in SRE](18-Software-Engineering-in-SRE.md), we offer a case study of software engineering in SRE with [Auxon](07-The-Evolution-of-Automation-at-Google.md), a tool for automating capacity planning.

Naturally following capacity planning, load balancing ensures we’re properly using the capacity we’ve built. We discuss how requests to our services get sent to datacenters in [Load Balancing at the Frontend](19-Load-Balancing-at-the-Frontend.md). Then we continue the discussion in [Load Balancing in the Datacenter](20-Load-Balancing-in-the-Datacenter.md) and [Handling Overload](21-Handling-Overload.md), both of which are essential for ensuring service reliability.

Finally, in [Addressing Cascading Failures](22-Addressing-Cascading-Failures.md), we offer advice for addressing cascading failures, both in system design and should your service be caught in a cascading failure.

Development

One of the key aspects of Google’s approach to Site Reliability Engineering is that we do significant large-scale system design and software engineering work within the organization.

In [Managing Critical State: Distributed Consensus for Reliability](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md), we explain distributed consensus, which (in the guise of Paxos) is at the core of many of Google’s distributed systems, including our globally distributed Cron system. In [Distributed Periodic Scheduling with Cron](24-Distributed-Periodic-Scheduling-with-Cron.md), we outline a system that scales to whole datacenters and beyond, which is no easy task.

[Data Processing Pipelines](25-Data-Processing-Pipelines.md), discusses the various forms that data processing pipelines can take: from one-shot MapReduce jobs running periodically to systems that operate in near real-time. Different architectures can lead to surprising and counterintuitive challenges.

Making sure that the data you stored is still there when you want to read it is the heart of data integrity; in [Data Integrity: What You Read Is What You Wrote](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md), we explain how to keep data safe.

Product

Finally, having made our way up the reliability pyramid, we find ourselves at the point of having a workable product. In [Reliable Product Launches at Scale](27-Reliable-Product-Launches-at-Scale.md), we write about how Google does reliable product launches at scale to try to give users the best possible experience starting from Day Zero.

Further Reading from Google SRE

As discussed previously, testing is subtle, and its improper execution can have large effects on overall stability. In an ACM article [\[Kri12\]](36-Bibliography.md#Kri12), we explain how Google performs <em>company-wide</em> resilience testing to ensure we’re capable of weathering the unexpected should a zombie apocalypse or other disaster strike.

While it’s often thought of as a dark art, full of mystifying spreadsheets divining the future, capacity planning is nonetheless vital, and as [\[Hix15a\]](36-Bibliography.md#Hix15a) shows, you don’t actually <em>need</em> a crystal ball to do it right.

Finally, an interesting and new approach to corporate network security is detailed in [\[War14\]](36-Bibliography.md#War14), an initiative to replace privileged intranets with device and user credentials. Driven by SREs at the infrastructure level, this is definitely an approach to keep in mind when you’re creating your next network.

## Footnotes {#footnotes}

<a id="id-dA2uaIyFqF4"></a>

<sup>[41](#id-dA2uaIyFqF4-marker)</sup>Mikey left Google in summer 2014 to become the first administrator of the US Digital Service ([<em> https://www.usds.gov/</em>](https://www.usds.gov/)), an agency intended (in part)to bring SRE principles and practices to the US government’s IT systems.

---

[Source · Google SRE, Part III. Practices](https://sre.google/sre-book/part-III-practices/)

Copyright © 2017 Google, Inc. Published by O'Reilly Media, Inc. Licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
