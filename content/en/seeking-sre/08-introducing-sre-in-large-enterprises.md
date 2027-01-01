{
  "title": "8. Introducing SRE in Large Enterprises",
  "heading": "Chapter 8. Introducing SRE in Large Enterprises",
  "weight": 14,
  "translationKey": "seeking-sre/08-introducing-sre-in-large-enterprises",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch08.html",
  "previous": "07-sre-without-sre-the-spotify-case-study",
  "following": "09-from-sysadmin-to-sre-in-8-963-words"
}

<a id="ref-introducing_sre_in_large_enterprises"></a>

<em>Sriram Gollapalli, Agilent Technologies</em>

<a id="ref-ch08.html0"></a><a id="ref-ch08.html1"></a><a id="ref-ch08.html2"></a>This chapter describes my story of how an acquired Software as a Service (SaaS) startup (founded in 2006) introduced SRE into a large enterprise (originally founded in the 1930s), including the challenges and opportunities of traditional IT, operations, support/quality teams, and distinct product engineering divisions working in concert with one another. This is intended for managers who understand that SRE is what their organization and products need but they are struggling to determine how to implement these ideas. This was adapted from a talk I gave at SRECon17 Europe in the summer of 2017 in Dublin, Ireland.

> <em><a id="ref-idm45637754440248"></a>Quality means doing it right when no one is looking.</em>
>
> Henry Ford

<a id="ref-background"></a>

## Background

As a cofounder of a small SaaS startup, joining a large organization was a thrilling experience for me. Our team was excited to share our knowledge and take advantage of the resources and infrastructure this larger company could provide to expand our business. Our startup learned that the matrixed structure—in which groups have dual reporting relationships, by function and also to the product lines—can be both flexible as well as challenging when it comes to introducing new paradigms.

Our organization, Agilent Technologies, has deep Silicon Valley roots from the late 1930s. As a large instrument manufacturer with primarily shrink-wrapped software products, we traditionally have delivered software by burning CDs and DVDs and mailing them, with major releases every 12 to 24 months. As our customers are starting to accept more electronic delivery of their products, we’ve introduced downloadable patches and upgrades, but size limitations still make shipping sometimes more efficient.

As Agilent acquires SaaS companies and introduces SaaS products, continuous integration and deployment pipelines offer evolving conduits for delivery, which challenge traditional processes and organizational structures and roles. Organizations such as the United States Postal Service and FedEx used to be the sole source for the reliability of our software product releases. As cloud delivery becomes more ubiquitous, we have to be that source. It becomes an integral component of our brand promise and customer experience.

<a id="ref-introducing_sre"></a>

## Introducing SRE

<a id="ref-ch08.html3"></a>It’s important to understand that fundamentally SRE is a vehicle to maintain and improve the health of customer-facing products while increasing software engineering velocity. This message resonates with executives and helps to advocate for dedicated SRE resources. In order to introduce SRE, we used the following approach, which you can see in [Figure 8-1](#ref-steps_to_implementing_sre_in_an_enterpris).

<a id="ref-steps_to_implementing_sre_in_an_enterpris"></a>

![Steps to implementing SRE in an enterprise.](assets/ssre_0801.png)

<em>Figure 8-1. Steps to implementing SRE in an enterprise.</em>

<a id="ref-defining_current_state"></a>

### Defining Current State

<a id="ref-ch08.html4"></a>To determine where SRE will fit in the future and how to present the business case to your leadership, you have to start by understanding the organizational structure. There are many components to consider when evaluating current capabilities and potential gaps.

<a id="ref-start_by_defining_the_roles_and_responsib"></a>

#### Start by defining the roles and responsibilities of traditional functions in the organization to understand the landscape

Typical enterprises will have central functions such as the following:

- Information technology/central IT/information systems/help desk
- Product support and services
- Global operations

Given the unique combination of skill sets needed that span multiple groups, the cross-functional nature of SRE will present an initial challenge to determining where to position SRE in the organization. We conducted informal surveys with our peers at similar large enterprises—there isn’t always a clear home for the group. To determine the best organizational structure, <em>identify leaders and/or executives</em> in leadership positions to gauge their operational experience and appetite for embracing a new approach to operations. This will later be important for SRE education and sharing the business case. Example roles could include the CIO, VP of operations, VP of support, VP of cloud, or VP of engineering. It’s possible that one of these groups will be a logical fit under which your SRE team can incubate.

> To help us identify who to work with, we looked at an established SaaS product. We imagined it becoming suddenly unavailable and followed an incident to see which roles and groups would be affected. This took us to traditional product support, and IT support, and, more importantly, revealed gaps where there was neither a clear owner nor established process to comprehensively manage and monitor the product.

<a id="ref-prepare_the_business_case_personalize_and"></a>

#### Prepare the business case: personalize and evaluate the cost of having engineering resources responsible for reliability

<a id="ref-idm45637754416728"></a><a id="ref-idm45637754411592"></a>Imagine this scenario: your sprint has well-planned stories with consistent definitions of done, groomed backlog, acceptance tests approved—it’s a sprint planned to within striking distance of completion with ample buffer for unplanned incidents. It’s Tuesday afternoon, you’re getting ready to dive into another focused coding session, and you get pinged from your support team: “Hey, I’m getting some customer tickets that they can’t add items to their shopping cart, could you take a look?”

Poof! Any hope of hitting your sprint goals and velocity is out the window while you focus on trying to figure out what happened.

Sound familiar?

Context switching increasingly reduces the efficiency in task delivery. The first element of your business case can focus on the fact that without SRE resources, <em>traditional engineering resources cannot focus on the business-prioritized product enhancements and improvements</em>.

Gather stories from your support, sales, marketing, and other customer-facing teams of how engineering could have completed products more efficiently and high-level estimates of time wasted looking at outages or incidents.

<a id="ref-prepare_the_business_case_calculate_cost"></a>

#### Prepare the business case: calculate cost of similar resources doing duplicate work

In large organizations with multiple products (cloud and otherwise), there will likely be multiple resources or even teams with SRE-like responsibilities. Collaborating across these resources can result in knowledge sharing and cost savings by focusing these efforts in a centralized manner. <em>Disparate resources across the organization could be defining and developing similar processes and tools</em>. Identify these resources and estimate the cost of redundant work efforts.

<a id="ref-to_establish_a_roadmap_for_what_products"></a>

#### To establish a roadmap for what products SRE will be responsible for, survey the current infrastructure landscape

As we started to identify the kinds of products that would benefit from an SRE engagement, we gathered information about the technology footprints the products were built on. We saw a wide variety, from a ready-to-release-to-cloud product with [snowflake servers](https://martinfowler.com/bliki/SnowflakeServer.html) spread out, to a product with a complex Windows architecture and dependencies that had a history of failures and fragile ecosystem (unsupported operating system versions, limited vendor support, etc.). <em>Don’t underestimate the complexity of operationalizing an existing environment</em> and include that in your assessment.<a id="ref-idm45637754396328"></a>

<a id="ref-identifying_and_educating_stakeholders"></a>

### Identifying and Educating Stakeholders

<a id="ref-idm45637754397208"></a><a id="ref-idm45637754394584"></a>Once you understand the current environment, start to have conversations and build the story of what SRE will mean to your organization and the impact it can have.

<a id="ref-start_having_conversations_with_leaders_a"></a>

#### Start having conversations with leaders and champions in the organization

<a id="ref-idm45637754391864"></a><a id="ref-idm45637754390120"></a>As identified in the previous section, leaders can include the CIO, VP of operations, VP of support, and VP of engineering. We started with one-on-one conversations to understand current responsibilities and pain points that each group was experiencing. We used this time to identify and tailor the story of how SRE could improve each of their functional areas.

Because we did our homework and understood our product footprint, we started these conversations sharing a high-level analysis of our current state and disparate product delivery models (see [Figure 8-2](#ref-kinds_of_software_products_and_their_deli)). We used this opportunity to introduce cloud delivery concepts and how they differ from the traditional shrink-wrapped software.

<a id="ref-kinds_of_software_products_and_their_deli"></a>

![Kinds of software products and their delivery method (the dots represent a unique product).](assets/ssre_0802.png)

<em>Figure 8-2. Kinds of software products and their delivery method (the dots represent a unique product).</em>

With that context, we discussed the evolution of the delivery and operating models, which started with traditional system administrators that were usually in a central IT department. Even though our organization wasn’t aspiring to be the next SaaS unicorn or hyped social media product, using examples from Google, Netflix, and so on helped to provide the background to show how the delivery models in the industry were shifting to being more integrated with the engineering organizations (see [Figure 8-3](#ref-evolution_of_software_delivery_models)). We used this to highlight the differences among traditional operating paradigms and the lack of an obvious home in an organization.

<a id="ref-evolution_of_software_delivery_models"></a>

![Evolution of software delivery models.](assets/ssre_0803.png)

<em>Figure 8-3. Evolution of software delivery models.</em>

<a id="ref-defining_sre"></a>

#### Defining SRE

<a id="ref-ch08.html6"></a><a id="ref-ch08.html7"></a>This brought us to defining the key tenets of SRE as adapted for Agilent:

- The SRE team runs production services—a set of related systems, <em>operated for our customers</em>, who can be internal or external—and this team is ultimately responsible for the <em>health of these services</em>.
- Successfully operating a service entails a wide range of activities:

  - Developing and implementing monitoring systems for performance, availability, latency, and efficiency
  - Capacity planning, server management, disaster recovery
  - Emergency incident response, ensuring the root causes of outages are addressed
  - Working closely with the product team on release management
  - Setting and meeting availability targets
- When SREs engage with a service, the aim is to improve the service along these elements (improved incident response resolution time, increased availability, etc.), which makes managing production environments for the service easier.
- SREs represent the user’s interest that the software product is always available and running.
- SRE’s goal is to let traditional engineering resources focus on the product and <em>increase velocity.</em>

At first, some of these seemed counterintuitive and overlapping with our existing functions (i.e., IT infrastructure support or product support). However, upon further conversations, it became clearer that SRE is a unique function that interacts with software engineering groups and resources much more closely than traditional enterprise support groups have done in the past.

> During these conversations, everyone agreed that engineering resources were filling this role to keep the products afloat. We also agreed that was a distraction for those resources and also prevented them from working on business-prioritized features. The initial inclination was to expand the scope of the operations team to include these SRE responsibilities. However, as we defined the technical skills required and the emerging similar needs for other products in the portfolio, it became clearer that this needed dedicated product engineering experience with an operations mindset, while staying close to the product groups.

In addition, current roles did not have the capacity or technical knowledge to take on disparate products with the level of detail necessary to support a healthy experience.

Arming ourselves with these definitions and summary, we scheduled one-on-one meetings with each of the previously identified leaders and walked them through the SRE concepts and fundamentals. This education proved to be key to allowing us to present a business case to fund a team and move forward.<a id="ref-idm45637754358376"></a><a id="ref-idm45637754366808"></a>

<a id="ref-presenting_the_business_case"></a>

### Presenting the Business Case

<a id="ref-idm45637754361400"></a><a id="ref-idm45637754359880"></a>Because we had spent a few months preparing with stakeholders, we concluded this phase by having a large group meeting during which we summarized the opportunity and presented it as a business case. In that meeting, we presented the following story:

- The current challenges/business problem we were facing
- Current effort/costs spent in similar but noncohesive functions
- Description of the approach of incubating SRE function under our technical leadership
- Potential positive impact on operations/reliability
- Proposed timeline and milestones to achieve return on the investment

<a id="ref-implementing_the_sre_team"></a>

### Implementing the SRE Team

<a id="ref-ch08.html8"></a><a id="ref-ch08.html9"></a>By this point, the business case and the “why” we are doing SRE should be answered. Now comes the “how.” Start with setting goals and staffing the team. Identify the kinds of resources that are doing this kind of work already for the product(s) you’re responsible for, and try to separate them into a distinct group apart from their engineering obligations so that they can now focus on SRE responsibilities.

<a id="ref-setting_goals_and_defining_metrics_of_suc"></a>

#### Setting goals and defining metrics of success

<a id="ref-idm45637754344664"></a><a id="ref-idm45637754343128"></a><a id="ref-idm45637754342008"></a>Given this will likely be a unique team in the organization, consistent metrics and updates are important to define, measure, and report out to your stakeholders. A good starting point to measure the success of your SRE implementation is Google’s [Four Golden Signals](https://landing.google.com/sre/book/chapters/monitoring-distributed-systems.html#xref_monitoring_golden-signals): traffic (number of requests per minute), errors (number of incidents/errors per day, per product), saturation (number of web workers active), and latency (number of timeouts or page-load duration). Monitoring these can influence an overall product uptime metric.

<a id="ref-growing_the_team_insource_or_outsourceque"></a>

#### Growing the team: insource or outsource?

<a id="ref-idm45637754336392"></a><a id="ref-idm45637754339992"></a><a id="ref-idm45637754334200"></a><a id="ref-idm45637754332824"></a>It could be tempting to hire contractors to focus on your product’s reliability and delivery (this might be the case in your organization already, in fact) to add more global coverage, redundant knowledge, support, and so on. This is a “supporting role” after all, right? Generally speaking, this wouldn’t be prudent.

Although it might seem expedient and lower risk at first, we found that one of our products became too reliant on contractors for a similar supporting function. One day, the contractor had some internal turnover and it tried to manage knowledge transfer among its staff with a replacement. The contractor’s transition was challenging for us because it was out of our control and the replacement didn’t have the in-depth knowledge that the prior resource had about our products. More important, we realized that <em>we didn’t even</em> have the details to take over the support—our product-specific knowledge had been completely outsourced.

When you’re just starting to implement the SRE function, investing in a set of dedicated employees with specific product domain expertise will prove to be invaluable. Contractor turnover, and time for knowledge transfer for production systems are two reasons that using contractors as key members of your team can be challenging in the long term. When you’re just starting out, <em>contractors could add cost and time</em> to have a consistent, reliable SRE function. You want to focus your efforts on building in-house capabilities and expertise, not worrying about managing an outsourcing operation.

Instances for which contractors could work include when you’re looking to scale up the SRE operations, after processes are well documented and you need to add first-level triage for additional capacity.

<a id="ref-insourcing_experienced_talent_rotating_en"></a>

#### Insourcing experienced talent: rotating engineering team members

<a id="ref-idm45637754329928"></a>One attribute of successful SRE team members is that they’re closely tied to the engineering and development process. This kind of experience and in-depth product architecture knowledge makes current engineering team members a great funnel for resources. One way to softly recruit while spreading the SRE mindset throughout the organization is to work with engineering management to <em>rotate engineering team members onto the SRE team</em>. Find a timeframe that works for your organization; two to three months generally works well. You’ll be surprised to find that sometimes resources already exist for doing this work in the product software divisions. When you bring them onto a central team, they become more exposed to the broader product portfolio and will benefit from all of the knowledge sharing.

<a id="ref-sre_throughout_the_development_cycle"></a>

#### SRE throughout the development cycle

<a id="ref-idm45637754328264"></a>After the team is established, it’s important to start engaging with product teams during all parts of the product development life cycle, as described in [Figure 8-4](#ref-responsibilitiescomma_sample_activitiesco). The SRE function will be more effective the earlier you can involve it in each product. Informing and educating engineering, product marketing, and support teams will result in more successful relationships and implementation of the SRE function.

<a id="ref-responsibilitiescomma_sample_activitiesco"></a>

![Responsibilities, sample activities, and benefits of engaging SRE at each stage of the product development life cycle](assets/ssre_0804.png)

<em>Figure 8-4. Responsibilities, sample activities, and benefits of engaging SRE at each stage of the product development life cycle</em>

<a id="ref-idm45637754318296"></a>As Matt Klein, software engineer at Lyft, says, “SREs should be embedded into product teams, while not reporting to the product team engineering manager. This allows the SREs to scrum with their team, gain mutual trust, and still have appropriate checks and balances in place such that a real conversation can take place when attempting to weigh reliability versus feature.”<sup><a id="ref-ch08fn1-marker"></a>[1](#ref-ch08fn1)</sup>

<a id="ref-defining_the_role_of_supporting_divisions"></a>

#### Defining the role of supporting divisions

<a id="ref-idm45637754312600"></a>A final component of the successful implementation will be to understand how SRE will leverage, depend on, and enhance existing divisions and functions in the enterprise. Here are some example interactions and relationships to build that could work:

- Information technology/central IT/information systems/help desk

  - These groups are likely responsible for infrastructure layers (i.e., network, data centers, corporate security) as well as running enterprise security operations centers and network operation centers. Ensure that you have <em>key points of contacts</em> and responsibilities defined to avoid duplicative effort.
- Product support and services

  - This group will usually have the front line of user-facing support, calls, and defined-incident management processes. Similarly, invest time in introducing the SRE team and its capabilities. Use it when setting up an escalation process and seamless handoff to minimize confusion. This group might also be great for handling customer-facing communications in the middle of incidents. It will be a strong partner in your successful implementation.
- Global operations

  - This group could have centralized dashboards that executives already are attuned to reviewing. Partner with them to incorporate SRE metrics and statistics of the products you’re monitoring into their communications.

You will constantly be interacting with these kinds of divisions; don’t replicate effort and institutional knowledge. By leveraging these existing resources and functions, you’ll have an opportunity to jumpstart your SRE function. Take the time to understand these capabilities and look for the intersection points.<a id="ref-idm45637754299480"></a><a id="ref-idm45637754295688"></a>

<a id="ref-lessons_learned"></a>

### Lessons Learned

<a id="ref-idm45637754301672"></a>Following are some lessons we learned during our process of introducing SRE into our organization:

**Challenge the status quo**

It might not be immediately apparent that SRE is the right answer for your organization. Don’t be afraid to introduce SRE as a methodology to tackle the problems you’re facing. The unique blend that combines engineering, operations, IT, and support skills into a cohesive offering for next-generation products can be complex to communicate. We were fortunate to engage with leadership that had a forward-looking mindset that embraced new models of product delivery. Don’t be complacent and try to slot SRE responsibilities across existing functions—use industry examples and continue to make your case.

**Invest time in understanding your organizational structures**

Whether you’re in a small division or sit next to the CIO, take a moment to place yourself in leadership’s shoes and define where you believe an SRE function would fit. If it’s not immediately apparent, work with leadership to introduce the concept as described. Change is possible; after you align executive support and prove the business case, you should have the green light to incubate an SRE group. In addition, network with key leadership roles. You will need their support to introduce SRE.

**Frame the SRE introduction around a business case structure**

The business case will resonate with executives and provide a natural approach to the conversation with the organization’s leadership. It imperative for you to have the technical knowledge to support why SRE is what your organization needs, but distilling into a business case can be effective.

**Setting boundaries and focus**

After you’ve established your group, it’s imperative to set limits of what your group can deliver. Start small and focus on the reliability of a few production systems. After you’re successful, you can scale and build a shared center of excellence. We were thought of as the “new kid on the block,” and different groups came to us asking for assistance in improving the reliability of their systems. It was tempting to add more products to our scope; however, we realized that we needed to focus on our original set of priorities first. After you have a good infrastructure and proven set of processes in place, the next natural step will be to scale up and add more products to the SRE group’s responsibilities.

<a id="ref-sample_implementation_roadmap"></a>

### Sample Implementation Roadmap

<a id="ref-idm45637754282648"></a>After you have established and funded your team, here are some sample activities for starting with a single product:

- Quarter 1

  - Plan overall dashboard
  - Decide on availability monitoring and error monitoring tools
  - Decide on incident management tools
  - Decide on customer-facing status site
  - Identify on-call rotation plan
  - Reduce noise from any existing monitoring tools in place (N/A if no monitoring currently in place)
  - Define the SLOs that you want to monitor
  - Investigate Continuous Improvement/Continuous Deployment tools
  - Implement 12×5 on-call rotation
- Quarter 2

  - Build/go live with dashboard
  - Implement availability monitoring tool in production environments
  - Implement 18×5 on-call rotation
  - Standardize environments configurations
  - Autodeploy to environments
  - Self-service deploy of production systems via user interface
  - Implement error monitoring across all environments
  - Monitor and manage error budgets—coordinate with product marketing teams
  - Integrate customer-facing status site to monitoring and internal chat (Slack, Stride, etc.)
- Quarter 3

  - Conduct Disaster Recovery/Business Continuity Planning test (make sure to document and test Recovery Time Objectives and Recovery Point Objectives)
  - Experiment with container management and container orchestration (as products become more complex with microservices, containers will be important to understand as a delivery vehicle)
  - Research technologies and prepare for microservice deployments by piloting test application deployments
  - Confirm the environment has met resiliency and high-availability goals for key infrastructure components
  - Formalize sign-off in product development life cycle process as described in [Figure 8-4](#ref-responsibilitiescomma_sample_activitiesco)
- Quarter 4

  - Investigate and test tools for predictive analytics from logging analysis
  - Implement 24/7 on-call rotation

<a id="ref-closing_thoughts-id00004"></a>

## Closing Thoughts

Good luck on introducing SRE into your enterprise. SRE has an exciting future in small and large organizations alike<a id="ref-idm45637754262104"></a>.<a id="ref-idm45637754261144"></a><a id="ref-idm45637754259224"></a><a id="ref-idm45637754257944"></a>

<a id="ref-further_reading_ch08"></a>

## Further Reading

1. <em>Accelerate: The Science of Lean Software and DevOps: Building and Scaling High Performing Technology Organizations</em>, by Nicole Forsgren, Jez Humble, and Gene Kim (IT Revolution Press, 2018)
2. <em>Increment On-Call</em>
3. <em>Starting and Scaling DevOps in the Enterprise</em>, by Gary Gruver (BookBaby, 2016)
4. Ideas on metrics
5. [Skill sets for successful SRE team members](https://www.atlassian.com/it-unplugged/devops/site-reliability-engineering-sre)
6. [Templates for incident management](https://response.pagerduty.com)

<a id="ref-idm45637754254856"></a>

## Contributor Bio

Sriram Gollapalli has spent over 15 years designing, developing, and implementing enterprise SaaS product and solutions. He was the cofounder and COO/CTO of iLab Solutions, an enterprise SaaS focused on the healthcare market that Agilent acquired in the summer of 2016. Prior to that, he spent several years as a consultant at Deloitte Consulting focusing on strategic technology enterprise solutions and at Intel as a system engineer. Sriram has a B.S. in Computer Science and masters in information systems management from Carnegie Mellon University.

## Notes

<a id="ref-ch08fn1"></a><sup>[1](#ref-ch08fn1-marker)</sup> Matt Klein, [“The human scalability of DevOps”](https://medium.com/@mattklein123/the-human-scalability-of-devops-e36c37d3db6a).
