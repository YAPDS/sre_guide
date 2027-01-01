{
  "title": "22. SRE as a Success Culture",
  "heading": "Chapter 22. SRE as a Success Culture",
  "weight": 30,
  "translationKey": "seeking-sre/22-sre-as-a-success-culture",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch22.html",
  "previous": "21-the-art-and-science-of-the-service-level-objective",
  "following": "23-sre-antipatterns"
}

<a id="ref-sre_as_a_success_culture"></a>

<em>Kurt Andersen, LinkedIn</em>

<a id="ref-ch22.html0"></a><a id="ref-ch22.html1"></a>If you read much about the practices of Site Reliability Engineering (SRE) or the professional concerns discussed by site reliability engineers (also SRE), you could quickly gain the impression that the central concept is failure, or the results of failures, or having fewer failures, or avoiding failure in distributed computing systems. However, SRE is most productive and valuable when focused on achieving business success than when focused on preventing or mitigating failure. Peter Senge captured some of the key mental shifts that characterize site reliability engineering:

> \[a\] shift of mind from seeing parts to seeing wholes, ... from reacting to the present to creating the future.<sup><a id="ref-ch22fn1-marker"></a>[1](#ref-ch22fn1)</sup>

Unlocking the full benefit of SRE involves cultural changes to empower teams to optimize the full-service life cycle toward successfully delivering the business metrics (service level) to delight their users. SRE teams and practices are most effective when aligned with a supportive corporate culture. To get the full value from the SRE work in your company, it is also important to ensure that site reliability is considered proactively throughout the life cycle of services—from ideation through retirement.

<a id="ref-where_did_sre_come_fromquestion_mark"></a>

## Where Did SRE Come From?

<a id="ref-ch22.html2"></a><a id="ref-ch22.html3"></a>The idea of SRE coalesced sometime around 2003 to 2007. This is roughly the same period when the idea of the <a id="ref-idm45637751051848"></a>“DevOps” movement came into being, and both originated in the tech sector of Silicon Valley. Although DevOps focuses on the leading edge of how to reliably create and deploy software into production, the companies that were the innovators for SRE already had effective practices which would be labeled Continuous Integration (CI) and Continuous Deployment (CD) today. With these fundamentals already in place, SRE practice was able to focus later in the value chain on customer benefit.

> SREs work at the intersection of software and systems engineering to sustain highly reliable and scalable distributed systems engineering and all of the necessary disciplines to support those practices.<sup><a id="ref-idm45637751048936-marker"></a>[2](#ref-idm45637751048936)</sup>

The complete ecosystem of any given product or service includes not just the utilities (equipment, software, third-party functions) that are used to provide the service, but also the data, other service providers, the users, and the complex interplay among all of those components. All of these components are in the purview of a mature SRE team. To accomplish their work, SREs rely on measurement and data rather than guesses or instinct, following <a id="ref-idm45637751037544"></a>Lord Kelvin’s dictum:

> When you can measure what you are speaking about, and express it in numbers, you know something about it; but when you cannot measure it, when you cannot express it in numbers, your knowledge is of a meagre and unsatisfactory kind; it may be the beginning of knowledge, but you have scarcely, in your thoughts, advanced to the stage of science, whatever the matter may be.<sup><a id="ref-ch22fn2-marker"></a>[3](#ref-ch22fn2)</sup>

SRE uses measurement to define and track the adherence to Service-Level Objectives (SLOs) and leading indicators that are traditionally known as <a id="ref-idm45637751036136"></a>Key Performance Indicators (KPIs). It is still somewhat challenging to directly measure “user satisfaction,” but SREs are ultimately focused on increasing user satisfaction and business success through providing the right levels of reliability and responsiveness that allow the rest of the development teams to deliver a continuously improving feature set to the users.

<a id="ref-idm45637751033928"></a>Tim O’Reilly described SRE in [<em>WTF? What’s the Future and Why It’s Up to Us</em>](https://www.oreilly.com/tim/wtf-book.html) as “…its core \[is\] the practice of ‘debugging’ the disconnect between software development and operations…building new connective tissue.” This is particularly the case with regard to the complexities that arise as systems move from the domain of being complicated into being complex/chaotic as distributed architectures. Even though this characterization is true—SREs are highly capable of debugging complex distributed systems—that capability comes as a byproduct of focusing on entire system aggregates and, at the same time, being able to zoom in to critical minutiae that affect the behavior and performance of systems. In the most effective engagements, site reliability considerations are engineered into services from their initial conceptual stages just like [bugs are most cheaply fixed early in the software life cycle](https://www.researchgate.net/figure/255965523_IBM-System-Science-Institute-Relative-Cost-of-Fixing-Defects).

SRE practices have arisen among groups and organizations supporting service delivery models that have been “born in the cloud.” The lifeblood of these organizations is the continuous delivery of online value. With an online service, users are impacted in near real time by changes to the system rather than being removed in both time and place via some intermediate software distribution mechanism. If the site is not “up” and performing correctly with adequate response speed, it is not being reliable and it is not delivering the intended benefit to the end users. This immediate or near-real-time feedback loop facilitates reliability engineering at a whole-site level. Rapid feedback for large-scale system behaviors enables a qualitatively different approach, analogous to the way that unit tests and Test-Driven Design (TDD) changed software engineering and increased the reliability of individual pieces of software. Reliability engineering is a broader discipline that encompasses safety disciplines. SRE practices, as applied to computing functions, are extending beyond their cloud-origin cultures to be implemented in other contexts, including critical internal-facing IT services, banking, manufacturing and other segments.<a id="ref-idm45637751031592"></a><a id="ref-idm45637751029528"></a>

<a id="ref-key_values_for_sre"></a>

## Key Values for SRE

<a id="ref-ch22.html4"></a>There are four key values for the practice of site reliability. Different organizations might phrase them slightly differently or have different relative rankings, but they are widely spread in the zeitgeist of the profession. Without establishing these as fundamental cultural values SRE will not exist in the way it is currently known. Just as [<em>Effective DevOps</em>](http://shop.oreilly.com/product/0636920039846.do) focused on the crucial importance of “building a culture of collaboration, affinity, and tooling at scale,” SRE is much more than a collection of techniques and practices. The techniques and practices organically grow out of core cultural values. Here are those fundamental values:

- Keeping the site up
- Empowering dev teams to “do the right thing”/distributed decision making
- Approaching operations as an engineering problem
- Achieving business success through promises made, measured, and fulfilled

<a id="ref-site_up"></a>

### Keeping the Site Up

<a id="ref-ch22.html5"></a><a id="ref-ch22.html6"></a>For SRE teams, keeping the site (or website) “up” is the ultimate goal of all of their day-to-day work efforts. Although the use of the phrase “site up” and even the use of the term “site” within SRE hearkens back to the origins of the SRE practice, SRE work and skills are being employed on a growing basis to keep services, networks, internal and external-facing infrastructure, and products reliable. As “software is eating the world”<sup><a id="ref-idm45637751011000-marker"></a>[4](#ref-idm45637751011000)</sup> and capabilities that were once the province of custom silicon move to horizontally scaled general-purpose hardware complemented with the right software, SRE practices become more important than chipset design or assembling the right constellation of unique hardware. For the sake of terminology, I will stick with the term “site” (or “website”) in this chapter, but please read that term in a widely inclusive sense. Nothing constrains the value of SRE practices to the HTTP protocol.

As pointed out in “Gray Failure: The Achilles’ Heel of Cloud-Scale Systems”<sup><a id="ref-idm45637751000728-marker"></a>[5](#ref-idm45637751000728)</sup>, for modern websites, there can be a lot of nuance in what “up” means. Distributed systems can fail in catastrophic ways, such as the British Airways incident on May 27, 2017,<sup><a id="ref-idm45637751000360-marker"></a>[6](#ref-idm45637751000360)</sup> and further notes a week later,<sup><a id="ref-idm45637751009096-marker"></a>[7](#ref-idm45637751009096)</sup> but generally the influence of reliability engineering will serve to mitigate the impact into what might more appropriately be called “gray failures” or a “brown out” rather than a full “black out” outage. Some of the techniques that SREs use to keep as much as possible of the functionality operational include the following:

- Isolated failure domains
- Redundant systems
- Graduated degradation of service under load

<a id="ref-isolating_failure_domains"></a>

#### Isolated failure domains

<a id="ref-idm45637751004872"></a><a id="ref-idm45637751003752"></a><a id="ref-idm45637750994696"></a>If a site is built using a monolithic code base and with a single backing database, it will be vulnerable to a full “black-out” experience if any of those single points of failure experiences an outage. To guard against such a scenario, site reliability practices will segment the code (using either a microservice architecture or through functional segmentation across different failure domains) and also the underlying data store so that a failure in any critical component will not take everything down. Note that in this aspect, as in a variety of others, SRE is extending good software engineering practices to a “system” or more “macro” level. At each level, similar principles apply, but the tools that are available differ as the scale changes.

<a id="ref-idm45637750993176"></a>Highly reliable system design includes a constant awareness to avoid single points of failure. As the use of horizontally scaled services across commodity hardware became more economical and commonplace than investing in “big iron,” distributed system principles became much more important to the proper execution of systems. Perhaps foremost among those principles is the conclusion drawn from the [fallacies of distributed computing](https://en.wikipedia.org/wiki/Fallacies_of_distributed_computing) that anything can fail at any time, even things that used to be considered, in simpler environments, rock solid. Working at scale has another consequence, too: problems affect only “1 in a million” are painfully frequent when dealing with hundreds of millions or billions of events. In such an environment, minimizing the losses from expected failures becomes a critical design guideline. The goal has to shift away from failure <em>avoidance</em> toward reducing or containing failure <em>impact</em>.

<a id="ref-redundant_systems"></a>

#### Redundant systems

<a id="ref-idm45637750983832"></a><a id="ref-idm45637750981000"></a>Just like hardware teams have learned to employ multiple fallback redundancies, site reliability teams also employ redundancy to protect their sites. Redundancy can be through multiple locations, multiple copies of data, and multiple providers of services at every level of the stack, from Domain Name System (DNS) through Content Delivery Network (CDN).

<a id="ref-graduated_degradation"></a>

#### Graduated degradation

<a id="ref-idm45637750991368"></a><a id="ref-idm45637750990040"></a><a id="ref-idm45637750988888"></a>Not all features are equally important and not all users need to use the same sets of features. As part of engineering reliable performance, economic and business trade-offs can be made to ensure the most important features continue to operate while sacrificing less important features when there are problems within the environment. Ideally, well-designed boundaries exist between “sacrificial” systems and “essential” systems, and continuing to work with development teams to ensure that graceful degradation under failure conditions is a key function for site reliability teams.<a id="ref-idm45637750987464"></a><a id="ref-idm45637750976936"></a>

<a id="ref-empowering_teams_to_quotation_markdo_the"></a>

### Empowering Teams to “Do the Right Thing”

<a id="ref-idm45637750973816"></a><a id="ref-idm45637750972072"></a>SREs focus on the operation of distributed systems, and the best teams recognize that they themselves are also subject to the same stresses and failure modes that they work to manage in their sites. To achieve the “Holy Grail” of scaling their own teams and effectiveness, SREs need to strive toward both educating their development counterparts and empowering them to find the right information and make the right choices: fostering a shared ownership around the importance of “site up.” A lot of this happens by cultivating shared values as well as demonstrating the ongoing value that SRE teams bring to the table.

When a company grows to have distinct development teams, the individual development teams usually end up being highly focused on the particular portion of the whole site “stack” for which they are responsible to deliver features. The rest of the stack will fade into a peripheral awareness, but for the SRE, the way in which the individual pieces of the site fit together and interoperate is fundamental. This important perspective is stewarded by SREs as individual teams make design decisions.

By providing tooling frameworks to instrument and visualize site and individual (micro)service performance, SREs help the development teams to identify both good and bad aspects of their individual pieces of the website. With the right tools to facilitate observability as well as monitoring and alerting around the measurements, SREs enable developers to respond to how their code is performing in near real time with live user interactions. This enables rapid iteration toward the achievement of business goals for each component of the website or service.

Giving development teams the capability to understand the effect of their pieces in the context of the whole is both fundamental to the effectiveness of the SRE teams and to promoting a culture of self-responsibility in which problems are not “thrown over the wall” in an oppositional us-versus-them dynamic.

<a id="ref-approaching_operations_as_an_engineering"></a>

### Approaching Operations as an Engineering Problem

<a id="ref-ch22.html7"></a><a id="ref-ch22.html8"></a>Brian <a id="ref-idm45637750959400"></a>Koen describes engineering as follows:

> pursuing a strategy for causing the best change in a poorly understood or uncertain situation within the available resources.<sup><a id="ref-ch22fn3-marker"></a>[8](#ref-ch22fn3)</sup>

Site reliability as a role has emerged to handle the complexity of modern distributed systems along with the near-real-time feedback loops that are enabled by online service delivery. Computer systems and networks used to be within the realm of personal comprehensibility—as reflected in the naming patterns that would encompass the entire group of machines within the span of the “seven dwarves.” As systems in aggregate grew from being treated like pets to the scale where they need to be managed more like a [herd of cattle](http://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/), and now people are suggesting that they need to be considered even more transitory (or prolific) like [poultry](https://dzone.com/articles/cloud-computing-pets-cattle), the combinatorial complications have undertaken a phase change into being not just complicated, but complex.

<a id="ref-idm45637750955368"></a>Complex distributed systems do not necessarily respond in intuitive ways and require tooling to both expose inner state information as well as to exert control over the systems. Complex systems are also characterized by nonlinear effects, so tooling is critical for safe management of the larger systems. Only through this tooling can a team have any opportunity to handle the ever-expanding number of systems and software services that execute upon them, often coming into existence, performing activities for a short time, and then going away again while other services take their place.

This ever-shifting and growing landscape is why “engineering” is a key discipline for strategically working toward site reliability. <a id="ref-idm45637750945096"></a>As Dave Zwieback wrote in [<em>Beyond Blame</em>](http://shop.oreilly.com/product/0636920033981.do) (O’Reilly):

> The root cause for both the functioning and malfunctions in all complex systems is impermanence (i.e., the fact that all systems are changeable by nature). Knowing the root cause, we no longer seek it, and instead look for the many conditions that allowed a particular situation to manifest. We accept that not all conditions are knowable or fixable.

<a id="ref-idm45637750942504"></a>Mathias Lafeldt summarized this “single root cause” as: “All things are compounded objects in a continuous change of condition.”<sup><a id="ref-ch22fn4-marker"></a>[9](#ref-ch22fn4)</sup>

The daily task for an SRE team is to deal with the inconstant nature of the systems that they support: a point-in-time snapshot gives one an impression of a solid network of interrelated services, but the reality is that the relationships between the services and even the composition of the services themselves are an ever-shifting matrix of changeable components. These changeable components are further obscured from true understanding by the nature of the human–computer interface and even basic physics.<sup><a id="ref-ch22fn5-marker"></a>[10](#ref-ch22fn5)</sup>

As described in the [<em>Stella Report</em>](https://stella.report) and shown in [Figure 28-1](28-sre-cognitive-work.md#ref-schematic_drawing_of_a_system_including_e) (also from the <em>Stella Report</em>), people are critically dependent upon the tools that they build to represent information about their systems. <a id="ref-idm45637750935288"></a>Tim O’Reilly describes this in <em>What the Future?</em> as follows:

> Every Silicon Valley firm builds two intertwined systems: the application that serves users, and a hidden set of applications that they use to understand what is happening so that they can continually improve their service.

Building and maintaining the “hidden set of applications,” or tooling—which can ensure that an up-to-date mental model is readily available to everyone who needs it—is a significant function of the SRE team.<a id="ref-idm45637750931160"></a><a id="ref-idm45637750931992"></a>

<a id="ref-business_success_through_promises_left_pa"></a>

### Achieving Business Success Through Promises (Service Levels)

<a id="ref-idm45637750927976"></a>All of the work that goes into SRE must be oriented toward the fundamental core business objectives and the contributing enablers for the achievement of those objectives, or it will be wasted. As <a id="ref-idm45637750926392"></a>Peter Drucker wrote:

There is surely nothing quite so useless as doing with great efficiency something that should not be done at all.<sup><a id="ref-ch22fn6-marker"></a>[11](#ref-ch22fn6)</sup>

Successful SRE teams both understand the business metrics and have developed frameworks of measurement that can help achieve those goals, supporting both site performance and usage patterns. <a id="ref-idm45637750922600"></a>The treatment of Service-Level Agreements (SLAs), objectives, and indicators covered in [<em>Site Reliability Engineering</em>](https://landing.google.com/sre/book/index.html) is probably the canonical framing of these topics. The most important aspects of service levels (agreements, objectives, and indicators) have to do with the alignment of objectives between the development teams and their SREs. The goal is for both groups to work together to define the targets, achieve them, and maintain performance on a daily basis, in spite of the ongoing evolution in site components and user demand.

Setting these benchmarks and then developing and executing plans to achieve them distinguishes SRE from other related disciplines such as software engineering. It is also the mechanism within the mantra: “Hope is not a plan.”

<a id="ref-progression_in_service_level_execution"></a>

#### Progression in Service-Level Execution

<a id="ref-idm45637750917448"></a><a id="ref-idm45637750916008"></a>Initial efforts at service-level monitoring often start because of contractual obligations. At this level, the SLAs are extrinsically driven and often reflect only gross measures such as availability or some components of response times. The monitoring is often highly selective or ad hoc, generating contractually mandated reports on a periodic basis and motivated by the desire to avoid financial penalties. Neither insight nor understanding of the service execution is an objective at this level of execution.

As an organization progresses, it will begin to understand the limitations of ad hoc SLA reporting and the mandatory measurements that support the reports, and will develop internally motivated SLOs that will begin to provide some insights about the execution characteristics of its services. Usually these SLOs will start by measuring parameters that are relatively easy to determine or measure.

More advanced organizations will develop a set of “leading indicators” or KPIs that will enable them to proactively respond to threats that can endanger the achievement of their SLOs as well as provide more nuanced understandings of how their services operate and depend on related services (internal or external). Over time, the continuous monitoring of KPIs and SLOs will provide a baseline from which experienced SRE teams can make educated inferences about the services that they support and the relationships with adjacent services throughout the entirety of their stacks.<a id="ref-idm45637750905032"></a>

<a id="ref-critical_enabling_functions_of_sre"></a>

## Critical Enabling Functions of SRE

<a id="ref-ch22.html9"></a><a id="ref-ch22.html10"></a>The achievement of service levels is a difficult task for organizations that do not have them ingrained as a cultural tenet. To support a service-level-oriented practice, SRE teams work across five pillars of practice:

- Monitoring, metrics, and KPIs
- Incident management and emergency response
- Capacity planning and demand forecasting
- Performance analysis and optimization
- Provisioning, change management, and velocity

<a id="ref-monitoringcomma_metricscomma_and_kpis"></a>

### Monitoring, Metrics, and KPIs

<a id="ref-idm45637750898696"></a><a id="ref-idm45637750897240"></a><a id="ref-idm45637750896232"></a><a id="ref-idm45637750894776"></a><a id="ref-idm45637750893384"></a>As noted previously, if you can’t measure it, you really don’t understand whatever the “it” is. Having a robust set of metrics that relate to what really matters for the business (KPIs) is critical to developing service-level definitions and reporting against those definitions.

Because metrics are so fundamental to the practices of SRE, SRE teams will often be involved in the core enabling technologies within their companies or organizations that allow and encourage the larger development community to instrument their code in consistent reliable ways.

SREs are often also involved on the “export” end of the metrics pipelines in making the data visible and usable by whoever needs access to it, whether software engineers managing their own code or business executives needing high-level overviews.

<a id="ref-incident_management_and_emergency_respons"></a>

### Incident Management and Emergency Response

<a id="ref-idm45637750888072"></a><a id="ref-idm45637750890936"></a><a id="ref-idm45637750885832"></a><a id="ref-idm45637750884472"></a>Because SRE teams are often at the intersection of multiple software development teams and involved with the system-level dynamics between different services, they play a key role in incident response. Often SREs will be involved in incident command and coordination roles, and their system-wide perspectives can be key to effective learnings in postmortem analysis following incidents. SRE teams can also help with the meta-task of ensuring an effective on-call function within the engineering teams such as with the open sourced [Iris and Oncall tools](https://engineering.linkedin.com/blog/2017/06/open-sourcing-iris-and-oncall) from LinkedIn SRE organization and integrating code commit responsibilities into a distributed response framework, as detailed in [this blog post](https://engineering.linkedin.com/blog/2018/01/project-star-streamlining-our-on-call-process).

<a id="ref-capacity_planning_and_demand_forecasting"></a>

### Capacity Planning and Demand Forecasting

<a id="ref-idm45637750879960"></a><a id="ref-idm45637750878376"></a><a id="ref-idm45637750877224"></a><a id="ref-idm45637750875832"></a>Frequently, software engineers will not understand exactly how their software is being used in practice. The gap between the designed usage and the actual usage can have huge effects and impacts on <a id="ref-idm45637750874744"></a>capital expenditures (CapEx) and <a id="ref-idm45637750872840"></a>operational expenditures (OpEx) to implement and maintain a service. SRE teams are well positioned to measure, report, and forecast both what the system can deliver (capacity) and, when looped into business discussions and ongoing design strategy, a sense of what future usage requirements will be (demand).

<a id="ref-performance_analysis_and_optimization"></a>

### Performance Analysis and Optimization

<a id="ref-idm45637750869608"></a><a id="ref-idm45637750868168"></a><a id="ref-idm45637750867048"></a><a id="ref-idm45637750865384"></a>A big part of understanding capacity involves knowing how a service (or constellation of services) performs, both with and without stress (aka failure). With the measurement frameworks available to them, SREs are well equipped to assist their development partners to characterize the performance of services in aggregate and use their system-level point of view to suggest optimizations that can increase capacity or performance.

<a id="ref-provisioningcomma_change_managementcomma"></a>

### Provisioning, Change Management, and Velocity

<a id="ref-idm45637750862584"></a><a id="ref-idm45637750860584"></a><a id="ref-idm45637750859160"></a><a id="ref-idm45637750858040"></a><a id="ref-idm45637750856152"></a><a id="ref-idm45637750854760"></a>Although different organizations will have varying approaches to provisioning hardware and services and managing change within their environment, the SRE teams play a key role by improving automation whenever possible to maximize the velocity of change while preserving performance within the boundaries of the established service levels. Sometimes this means that SRE teams help to establish or strengthen CI/CD frameworks and pipelines or that they apply automation tooling ideas to “racking and stacking” or reliably operating warehouses and other logistical entities.

<a id="ref-idm45637750844552"></a>An equally important component of provisioning is tearing down (deprovisioning) obsolete services. Unfortunately, no one likes to plan for retirement (of their services) so the SRE teams, looking across the landscape of functions and services, are frequently the ones who have to push for the removal of the “walking dead”—zombie services with no effective engineering support that consume resources without contributing to the benefit of the business.<a id="ref-idm45637750843128"></a><a id="ref-idm45637750846200"></a>

<a id="ref-phases_of_sre_execution"></a>

## Phases of SRE Execution

<a id="ref-ch22.html11"></a><a id="ref-ch22.html12"></a>Many organizations will go through three or four major phases<sup><a id="ref-idm45637750841672-marker"></a>[12](#ref-idm45637750841672)</sup> as they implement the cultural shifts necessary to achieve a functional SRE practice that spans the full life cycle of the service. This progression follows a move from the reactive end of the value chain back toward the earlier phases of the service life cycle. As SRE teams become more effective along this spectrum, the quality of their interactions with corresponding development teams improves and their participation becomes more highly desired and sought after.

<a id="ref-phase_1_firefightingsolidusreactive"></a>

### Phase 1: Firefighting/Reactive

<a id="ref-idm45637750839384"></a><a id="ref-idm45637750838312"></a><a id="ref-idm45637750837128"></a>In the first phase, teams are starting from a reactive stance. Too many moving parts, overwhelming complexity, unexpected interactions that cascade in unanticipated ways lead the teams to feel like it will never again see the light of day, much less have a hope of being able to apply any “engineering” to a chaotic situation.

In this firefighting/reactive stage, teams have little recourse but to keep struggling to respond to each crisis while at the same time trying to reserve enough attention and energy to gain leverage within the untenable situation. Calling a halt to feature development so that teams can collectively focus on wrestling the bugs in the system down to a manageable level is one strategy for getting some relief. Teams can also be supplemented with extra personnel to help structure automation that can reduce the load of manual toil.

This phase can be the hardest one for a team to overcome because it requires a dual perspective: on one hand “keeping the lights on,” while at the same time building a new approach through automation and enabling adjacent teams.

Being reactive, this phase is also reflective of SRE teams that are engaged late in the process of releasing a new service. Perhaps they were called in to clean up the mess of a service that is already in production but performing badly, or perhaps the service is just about to go into production without having reliability engineered into it during the design phase.

<a id="ref-phase_2_gatekeepers"></a>

### Phase 2: Gatekeepers

<a id="ref-idm45637750834920"></a><a id="ref-idm45637750832376"></a>As the crisis-driven approach wanes, and the team gets past the worst of the reactive toil, the gatekeeping phase of team evolution can happen. The temptation for SRE teams in this phase is to set themselves up as a gatekeeper, a single choke point through which changes to production systems must pass and be approved. At small scales, this can be mostly functional, but as scale increases, teams will be under growing pressure to get out of the way and must cede control by empowering the development teams to do the right thing. SREs in this stage need to become partners, not doors.

The gatekeeping phase is also a common next step for teams that are looking to become engaged with their dev partners earlier in the process. It can be implemented as a “launch control,” “operational readiness review,” or “release to production” process. Even though those terms can reflect positive engagement with the development teams, they most often indicate a gatekeeper mentality that can lock teams in an us-versus-them struggle. If SREs position themselves as the gatekeepers, this sets them in opposition to the feature teams and incentivizes feature teams to circumvent the process (and the SREs) whenever they interfere with the feature priorities.

<a id="ref-phase_3_advocatessoliduspartners"></a>

### Phase 3: Advocates/Partners

<a id="ref-idm45637750826904"></a><a id="ref-idm45637750825640"></a><a id="ref-idm45637750816968"></a>By building jointly agreed-upon frameworks, such as the error budget concept explained in [<em>The SRE Book</em>,](https://landing.google.com/sre/book/index.html) [Chapter 3](https://landing.google.com/sre/book/chapters/embracing-risk.html), SREs are able to remove their teams from the critical path for service releases and rely on an objective measure. When everyone agrees on adhering to this measure, the SRE team is freed up to partner with the dev team(s) to help them achieve the agreed target and then to continue to meet it. The SRE team is also involved with continually evolving the components of the service measured to include all important aspects that impact the user experience.

The partner phase sees SRE teams involved much earlier in the development process for upcoming services. They work to ensure that the designs consider reliability in their architecture and build defenses against the most likely or expensive failures.

SRE teams become much more effective because the engagement is less antagonistic with the dev teams, and design changes that are introduced early are less expensive to implement and provide longer-term value. Teams often have much higher satisfaction among their members because they feel that their work is valued by their partners. The SRE team has become an important contributor rather than being viewed as the “cleanup crew” or a gatekeeping roadblock. SRE services become sought after by the dev teams who recognize this value.

<a id="ref-phase_4_catalytic"></a>

### Phase 4: Catalytic

<a id="ref-idm45637750812216"></a><a id="ref-idm45637750819976"></a>The final stage for SREs to operate within their organizations is in a catalytic role. Just as a chemical catalyst facilitates reactions and can guide the process of those reactions, SREs serve to consult with development teams, bringing a consistent mindfulness of the business goals, reliability, and security into the full life cycle of every service component. SREs should be involved from conception through decommissioning of every service and help to provide the right tools so that the development teams are intimately familiar with the effects that their code has on the overall site or service function.

Executing SRE at this level provides the greatest leverage for the SRE teams, enabling their influence to scale beyond their headcount increase. SRE engagement with the dev teams has moved fully into a “pull” model with dev teams seeking SRE input rather than the Phase 1 and 2 “push” model that is usually imposed by management. Voluntary, value-based engagement is more enjoyable for all of the participants and sustains a virtuous circle of ongoing benefit to the company both internally and externally.

<a id="ref-complications_of_differing_phases"></a>

### Complications of Differing Phases

<a id="ref-idm45637750822968"></a>Teams in different phases of execution have significantly different priorities and allocate their attention in very different ways. This can cause a lot of friction because teams will seem to be speaking different languages. It is important to understand a team’s context in order to avoid misunderstandings. If a Phase 4 team talks to a Phase 1 team about engaging during the design phase with their development counterparts, the Phase 1 team is likely to consider that completely unrealistic.

From discussions with a variety of people across the industry, it appears that there are few shortcuts that can enable a team to leap from the fires of Phase 1 to the bliss of Phase 4 without progressively growing through the various stages of engagement. With high-level management support, it is possible for SRE teams to engage only in Phase 3 and above engagements, but even then, it requires significant fortitude to withhold support from struggling development teams. This fortitude is usually only found in fairly mature SRE organizations who have experienced the benefits of engaging with willing development partners.<a id="ref-idm45637750806152"></a><a id="ref-idm45637750795896"></a>

<a id="ref-focus_on_the_details_of_success"></a>

## Focus on the Details of Success

<a id="ref-idm45637750800248"></a>Having a holistic view of each service as well as the overall site, understanding aspects of networking and system performance that are taken for granted by most feature-oriented developers, and being able to develop and execute on plans for mitigating risk to a site and its services are all daily aspects of SRE. The most effective SREs epitomize a growth mindset.<sup><a id="ref-ch22fn7-marker"></a>[13](#ref-ch22fn7)</sup> SREs need to be able to analyze problems in the context of the bigger picture of the business metrics that are relevant. Like rock climbers or alpinists, they need to be able to take issues that appear to be insurmountable and work to overcome them step by step. SREs also need to be able to uncover and solve the problems that turn up around the edges of all of the [leaky abstractions](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/) that most of the development teams don’t want to know or worry about—all in pursuit of site reliability. If the site is not “up,” nothing else much matters. Business success for an online service relies fundamentally on the effective work and the continual focus on site reliability through engineering attention and skill while features that delight the users are brought into being.<a id="ref-idm45637750803896"></a><a id="ref-idm45637750802536"></a>

<a id="ref-further_reading-id00008"></a>

## Further Reading

1. Victor Chircu, [“Understanding the 8 fallacies of Distributed Systems”](http://www.simpleorientedarchitecture.com/8-fallacies-of-distributed-systems/).
2. Carol Dweck at TEDxNorrkoping, [“The power of believing that you can improve”](https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve).
3. Carol Dweck, [“What Having a ‘Growth Mindset’ Actually Means”](https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means), Harvard Business Review.
4. Senge, Peter M. (1990) <em>The Fifth Discipline. The Art and Practice of the Learning Organization</em>. London: Random House.
5. McChrystal, Stanley (2015). <em>Team of Teams: New Rules of Engagement for a Complex World.</em> New York: Penguin Group.
6. The paradigm shift to view SRE as focused on success rather than failure parallels the change in other industries, such as air traffic management; see Erik Hollnagel et al. [“From Safety-I to Safety-II: A White Paper”](https://www.skybrary.aero/bookshelf/books/2437.pdf). EUROCONTROL 2013.

<a id="ref-idm45637750780104"></a>

## Contributor Bio

Kurt Andersen started his career dealing with big data at NASA’s Jet Propulsion Laboratory. He’s been involved with shared standards since the early ’90s instigating the PERL DBD/DBI specification and now works on various IETF standards. Kurt is currently the senior individual contributor for the Product SRE team at LinkedIn. He also works as one of the program committee chairs for the [Messaging, Malware, and Mobile Anti-Abuse Working Group](http://www.M3AAWG.org). He has spoken at M3AAWG, Velocity, SREcon, and SANOG on reliability, authentication, and security.

## Notes

<a id="ref-ch22fn1"></a><sup>[1](#ref-ch22fn1-marker)</sup> Senge, Peter M. (1990). <em>The Fifth Discipline: The Art and Practice of the Learning Organization</em>. London: Random House.

<a id="ref-idm45637751048936"></a><sup>[2](#ref-idm45637751048936-marker)</sup> Tim O’Reilly, [<em>WTF? What’s the Future and Why It’s Up to Us</em>](https://www.oreilly.com/tim/wtf-book.html)

<a id="ref-ch22fn2"></a><sup>[3](#ref-ch22fn2-marker)</sup> Lecture on “Electrical Units of Measurement” (May 3, 1883), published in [<em>Popular Lectures</em>](https://archive.org/stream/popularlecturesa01kelvuoft#page/73/mode/1up%7C)[, Vol. I, p. 73](https://archive.org/stream/popularlecturesa01kelvuoft#page/73/mode/1up%7C).

<a id="ref-idm45637751011000"></a><sup>[4](#ref-idm45637751011000-marker)</sup> Marc Andreessen \[paywall\], [“Why Software Is Eating The World”](https://www.wsj.com/articles/SB10001424053111903480904576512250915629460), republished at [Andreessen Horowitz](https://a16z.com/2016/08/20/why-software-is-eating-the-world/).

<a id="ref-idm45637751000728"></a><sup>[5](#ref-idm45637751000728-marker)</sup> Peng Huang, Chuanxiong Guo, Lidong Zhou, Jacob R. Lorch, Yingnong Dang, Murali Chintalapati, Randolph Yao, [“Gray Failure: The Achilles’ Heel of Cloud-Scale Systems”](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf)

<a id="ref-idm45637751000360"></a><sup>[6](#ref-idm45637751000360-marker)</sup> Jude Karabus, [“BA’s ‘global IT system failure’ was due to ‘power surge’”](http://www.theregister.co.uk/2017/05/27/ba_it_systems_failure_down_to_power_supply_issue/).

<a id="ref-idm45637751009096"></a><sup>[7](#ref-idm45637751009096-marker)</sup> Gareth Corfield, [“BA IT systems failure: Uninterruptible Power Supply was interrupted”](https://www.theregister.co.uk/2017/06/02/british_airways_data_centre_configuration/).

<a id="ref-ch22fn3"></a><sup>[8](#ref-ch22fn3-marker)</sup> [Cited by John Allspaw: Koen, Billy V. (1985). <em>Definition of the Engineering Method</em>. Washington, DC: American Society for Engineering Education, p. 5](https://www.kitchensoap.com/2017/08/12/multiple-perspectives-on-technical-problems-and-solutions/).

<a id="ref-ch22fn4"></a><sup>[9](#ref-ch22fn4-marker)</sup> Lafeldt, Mathias. (2017). [“Impermanence: The Single Root Cause”](https://medium.com/production-ready/impermanence-the-single-root-cause-bd9ebadf1e8e), Medium.com.

<a id="ref-ch22fn5"></a><sup>[10](#ref-ch22fn5-marker)</sup> [Watch Grace Hopper illustrate a nanosecond](https://www.youtube.com/watch?v=JEpsKnWZrJ8). <a id="ref-idm45637750934328"></a> Understanding the state of a computer system that executes multiple instructions per nanosecond when your view of that system is an indeterminate length of time removed from the real execution means that the interface through which you come to understand the system is, at best, seeing “through a glass darkly.”

<a id="ref-ch22fn6"></a><sup>[11](#ref-ch22fn6-marker)</sup> [Drucker, Peter F. (1963). “Managing for Business Effectiveness,” Harvard Business Review.](https://hbr.org/1963/05/managing-for-business-effectiveness)

<a id="ref-idm45637750841672"></a><sup>[12](#ref-idm45637750841672-marker)</sup> See Benjamin Purgason’s presentation, [“The Evolution of Site Reliability Engineering”](https://www.usenix.org/conference/srecon18asia/presentation/purgason) for more on the subject.

<a id="ref-ch22fn7"></a><sup>[13](#ref-ch22fn7-marker)</sup> Dweck, Carol. (2007). <em>Mindset: The New Psychology of Success</em>, updated edition. New York: Ballantine Books; [<em>https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means</em>](https://hbr.org/2016/01/what-having-a-growth-mindset-actually-means) or [<em>https://mindsetonline.com/</em>](https://mindsetonline.com/)
