{
  "title": "16. Database Reliability Engineering",
  "heading": "Chapter 16. Database Reliability Engineering",
  "weight": 23,
  "translationKey": "seeking-sre/16-database-reliability-engineering",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch16.html",
  "previous": "15-the-intersection-of-reliability-and-privacy",
  "following": "17-engineering-for-data-durability"
}

<a id="ref-database_reliability_engineering"></a>

<em>Laine Campbell, Fastly</em>

> This is an edited excerpt from [<em>Database Reliability Engineering</em>](http://shop.oreilly.com/product/0636920039761.do) by Laine Campbell and Charity Majors (O’Reilly, 2017).

<a id="ref-ch16.html0"></a><a id="ref-ch16.html1"></a>In this chapter, I talk about the craft of database reliability engineering as a subset of SRE. The database tier is the tier with the least tolerance for risk and is thus one of the greatest opportunities for growth through a culture of reliability engineering. Traditionally, DBAs were in the business of crafting silos and snowflakes. Their tools were different, their hardware was different, their languages were different. DBAs were writing SQL, systems engineers were writing Perl, software engineers were writing C++, web developers were writing PHP, and network engineers were crafting their own perfect appliances. Only half of the teams were using version control in any kind of way, and they certainly didn’t talk or step on one another’s turf. How could they? It was like entering a foreign land.

The days for which this model can prove itself to be effective and sustainable are numbered. This chapter is a view of reliability engineering as seen through a pair of database engineering glasses. I do not plan on covering everything possible here. Instead, I am describing what I do see as important, through the lens of the SRE experience. You can then apply this framework to multiple datastores, architectures, and organizations.

<a id="ref-guiding_principles_of_the_database_reliab"></a>

## Guiding Principles of the Database Reliability Engineer

<a id="ref-ch16.html2"></a>I have spent a considerable amount of time considering how the paradigm of reliability engineering fits in the world of database engineering. One of the first questions I asked myself was what were the principles underlying this new iteration of the database profession? If the way people approached datastore design and management was changing, a definition for the foundations of this new world was required. Thus, here are the guiding principles of the database reliability engineer (DBRE).

<a id="ref-protect_the_data"></a>

### Protect the Data

<a id="ref-idm45637752687896"></a>Traditionally, this always has been a foundational principle of the database professional, and still is. The generally accepted approach has been attempted via the following:

- A strict separation of duties between the software and the database engineer
- Rigorous backup and recovery processes, regularly tested
- Well-regulated security procedures, regularly audited
- Expensive database software with strong durability guarantees
- Underlying expensive storage with redundancy of all components
- Extensive controls on changes and administrative tasks

For teams with collaborative cultures, the strict separation of duties can become not only burdensome, but restrictive of innovation and velocity. There are ways to create safety nets and reduce the need for separation of duties without impacting reliability.

The new approach to data protection might look more like this:

- Responsibility of the data shared by cross-functional teams
- Standardized and automated backup and recovery processes blessed by DBRE
- Standardized security policies and procedures blessed by DBRE and security teams
- All policies enforced via automated provisioning and deployment
- Data requirements dictate the datastore, with evaluation of durability needs becoming part of the decision-making process
- Reliance on automated processes, redundancy, and well-practiced procedures rather than expensive, complicated hardware
- Changes incorporated into deployment and infrastructure automation, with focus on testing, fallback, and impact mitigation

<a id="ref-self-service_for_scale"></a>

### Self-Service for Scale

<a id="ref-idm45637752672872"></a><a id="ref-idm45637752669880"></a>A talented DBRE is a rare commodity. Most companies cannot justify or retain more than one or two of these specialists. So, we must create the most value possible, which comes from creating self-service platforms for teams to use. By setting standards and providing tools, teams are able to deploy new services and make appropriate changes at the required pace without serializing on an overworked database engineer.

Following are some examples of these kinds of self-service methods:

- Ensuring the appropriate metrics are being collected from data stores by providing the correct plug-ins
- Building backup and recovery utilities that can be deployed for new data stores
- Defining reference architectures and configurations for data stores that are approved for operations and can be deployed by teams
- Working with Security to define standards for data store deployments
- Building safe deployment methods and test scripts for database migrations to be applied

In other words, the effective DBRE functions by empowering others and guiding them, not functioning as a gatekeeper.

<a id="ref-databases_are_not_special"></a>

### Databases Are Not Special

<a id="ref-idm45637752662760"></a><a id="ref-idm45637752660408"></a>Databases are often critical components of an organization’s infrastructure. They tend to generate the most risk in terms of needs for them to be available and complexity of recovering from failure and corruption. We must strive for standardization, automation, and resilience. Critical to this is the idea that the components of database clusters are not sacred. We should be able to lose any component, and efficiently replace it without worry. Fragile data stores in glass rooms should, and can, be a thing of the past.

The metaphor of pets versus cattle is often used to show the difference between a special snowflake and a commodity service component.<sup><a id="ref-ch17fn01-marker"></a>[1](#ref-ch17fn01)</sup> A pet server is one that you feed, care for, and nurture back to health when it is sick. It has a name—at Travelocity in 2000, our servers were Simpsons characters. Our two SGI servers running Oracle were named Patty and Selma. I spent so many hours with those gals on late nights. They were high maintenance!

Cattle servers have numbers, not names. You don’t spend time customizing servers, much less logging on to individual hosts. When they show signs of sickness, you cull them from the herd. You should, of course, keep those culled cattle around for forensics if you are seeing unusual amounts of sickness. But I’ll refrain from mangling this metaphor any further.

Data stores are some of the last holdouts of “pethood.” After all, they hold “The Data” and simply cannot be treated as replaceable cattle with short lifespans and complete standardizations. What about the special replication rules for our reporting replica? What about the different configuration for the primary’s redundant standby?

<a id="ref-why_guiding_principlesquestion_mark"></a>

> ### Why Guiding Principles?
>
> Every day in our jobs, we find ourselves faced with an incredible number of decisions. Guiding principles reduce the cognitive overhead of these decisions, helping us to be consistent in our choices. Over time, each of these incremental decisions adds up to hopefully contribute to a coherent culture.<a id="ref-idm45637752651976"></a>

<a id="ref-culture_of_database_reliability_engineeri"></a>

## A Culture of Database Reliability Engineering

<a id="ref-idm45637752655400"></a>The reason I feel there a real need for an emphasis on reliability in not just the job title of the DBRE, but in everything they do, is because the database is one of those places where risk and chaos simply has no place. A lot of what is now commonplace in our day-to-day work came about from innovation in areas of computing where risk could be tolerated. Now that these paradigms are ubiquitous, it is up to the stewards of one of the organization’s most precious resources, the data, to find paths to bring databases into the fold.

Much of the work to make persistent data stores a first-class citizen of the world of reliability engineering is still in its early phases. There is only so much risk that an organization can tolerate when data comes into play. Thus, how we introduce these concepts to the rest of the organization or how we respond to others doing so becomes an actual discipline and job function for us. It is not enough to have the vision and the intent; we must simultaneously find ways to introduce this vision in such a way as to be successful.

What does a culture of database reliability look like and how can you promote it? There are many items that people think of when they think of reliability culture that are not specific to the database world, including the following:

- Blameless postmortems
- Automating away repetitive work
- Structured and rational decision making

This all makes sense, and everyone within an operations or SRE organization should constantly be working toward this. In this chapter, I look at two specific database engineering functions that an SRE can focus on to ensure that their database infrastructure and the supporting organization gains the benefits of reliability culture. These functions are data integrity and durability, and Continuous Delivery (CD).

While these functions are only part of the work that must be accomplished by the DBRE in the world of SRE, they encompass an excellent cross-section of the approach to operations and engineering expected.

<a id="ref-recoverability"></a>

## Recoverability

<a id="ref-ch16.html3"></a><a id="ref-ch16.html4"></a>Let’s face it. Everyone considers backup and recovery to be dull and tedious. They think of it as the epitome of toil. It is often relegated to junior engineers, outside contractors, and third-party tooling with which the team is loath to interact. I’ve worked with some pretty horrible backup software before. Trust me, I empathize.

Still, this is one of the most crucial processes in your operations toolkit. Moving your precious data between nodes, across data centers, and into long-term archives is the constant movement of your business’s most precious commodity: its data. Rather than relegating this to a second-class citizen of ops, we strongly suggest you treat it as a VIP. Everyone should not only understand the recovery targets, but be intimately familiar with operating and monitoring the processes. Many DevOps philosophies propose that everyone should have an opportunity to write and push code to production. We propose that every engineer should participate at least once in the recovery processes of critical data.

We create and store copies of data, otherwise known as backups and archives, as a means to accomplish the real need: recovery. Sometimes, this recovery is something nice and leisurely, such as building an environment for auditors or building an alternate environment. More often, though, the recovery is the need to rapidly replace failed nodes or to add capacity to existing clusters.

Today, in distributed environments, we face new challenges in the backup and recovery realm. Now, as before, most local datasets are distributed to reasonable sizes, of up to a few terabytes at most. The difference is that those local datasets are only one fraction of a larger distributed dataset. Recovering a node is a relatively manageable task, but keeping state across the cluster becomes more challenging.

<a id="ref-considerations_for_recovery"></a>

### Considerations for Recovery

<a id="ref-idm45637752639208"></a><a id="ref-idm45637752624184"></a><a id="ref-idm45637752635560"></a>When first evaluating an effective strategy, you should look back to your Service-Level Objectives (SLOs). Specifically, you need to consider availability and durability indicators. Any strategy that you choose will require you to be able to recover data within the uptime constraints you have set. And you need to get data backed up fast enough to ensure that you meet the necessary parameters for durability. If you back up every day, and your transaction logs between backups remain on node-level storage, you might very well lose those transactions before the next backup.

Additionally, you need to consider how the dataset functions within the holistic ecosystem. For instance, your orders might be stored in a relational system where everything is committed in transactions and is thus easily recovered in relation to the rest of the data within that database. However, after an order is set, a workflow might be triggered via an event stored in a queuing system or a key-value store. Those systems might be eventually consistent, or even ephemeral, relying on the relational system for reference or recoverability. How do you account for those workflows when recovering?

If you are in an environment with rapid development, you might also find that data stored in a backup was written and utilized by a different version of the application than the one running after the restore is done. How will the application interact with that older data? Hopefully the data is versioned to allow for that, but you must be aware of this and prepared for such eventualities. Otherwise, the application could logically corrupt that data and create even larger issues down the road.

You must take into account each of these, and many other variables that you cannot plan for, when planning for data recovery. You simply can’t prepare for every eventuality. But this is a critical service. Data recoverability is one of the most significant responsibilities of the DBRE. So, your plan for data recoverability must be able to be as broad as possible, taking into account as many potential issues as possible.

<a id="ref-anatomy_of_a_recovery_strategy"></a>

### Anatomy of a Recovery Strategy

<a id="ref-ch16.html5"></a>There is a reason why I say recovery strategy, rather than a backup strategy. Data recovery is the entire reason we do backups. Backups are simply a means to the end and thus are dependent on the true requirement: recovery within parameters. The simple question “Is your database backed up?” is a question that should be followed with the response “Yes, in multiple ways, depending on the recovery scenario.” A simple yes is naive and promotes a false sense of security that is irresponsible and dangerous.

An effective database recovery strategy not only approaches multiple scenarios with the most effective strategies, but also includes the detection of data loss/corruption, recovery testing, and recovery validation.

<a id="ref-building_block_1_detection"></a>

### Building Block 1: Detection

<a id="ref-ch16.html6"></a><a id="ref-ch16.html7"></a>Early detection of potential data loss or corruption is crucial. This means that backups might even be aged out by the time the need for them is noticed. Thus, detection must be a high priority for all of engineering. In addition to building early detection around data loss or corruption, ensuring that there is as long of a window as possible in place to recover in case early detection fails is also critical. Let’s look at the different failure scenarios discussed and identify some real-world approaches to detection and lengthened recovery windows.

<a id="ref-user_error"></a>

#### User error

<a id="ref-idm45637752613032"></a><a id="ref-idm45637752610792"></a>One of the biggest impacts in reducing time to identifying data loss is through not allowing manual or ad hoc changes to be executed in production creating wrappers for scripts, or even API-level abstractions; engineers can be guided through effective steps for ensuring all changes are as safe as possible, tested, logged, and pushed up to the appropriate teams.

An effective wrapper or API will be able to do the following:

- Execute in multiple environments via parameterization
- A dry-run stage, where execution results can be estimated and validated
- A test suite for the code execution
- Validation post-execution to verify changes met expectations
- Soft-deletion or easy rollback via the same API
- Logging by ID of all data modified, for identification and recovery

By removing the ad hoc and manual components of these processes, you can increase the likelihood that all changes will be trackable by troubleshooting engineers. All changes will be logged so that there is traceability and the change cannot simply disappear into the day-to-day noise.

Similarly, you can coach software developers to change how they think about the removal, or deletion, of data from their environments. Instead of deleting data, or irrevocably changing data (also known as DELETE or UPDATE operations), developers can record a continuous timeline of actions (INSERT, NEW VERSION, DELETE). This allows an application to have a full history of an object, which allows for software-level recovery and auditing, as opposed to expensive and error-prone human recoveries. This is not a guarantee; after all, manual processes can be extremely well logged, and people can forget to set up logging in automated processes, or they can bypass them.

<a id="ref-application_errors"></a>

#### Application errors

<a id="ref-idm45637752601464"></a><a id="ref-idm45637752600296"></a>When engineers introduce new objects and attributes, DBREs should work with them to identify data validation that can be done downstream, outside of the application itself. Initial work should focus on quick tests that provide fast feedback loops on critical data components, such as external pointers to files, relationship mapping to enforce referential integrity, and personal identification information (PII). As data and applications grow, this validation becomes more expensive and more valuable. Building a culture that holds engineers accountable for data quality and integrity rather than the storage engines pays dividends in terms not only of flexibility to use different databases, but also of helping people feel more confident about experimenting and moving fast on application features. Validation functions as a guardrail, helping everyone feel braver and more confident.

<a id="ref-infrastructure_services"></a>

#### Infrastructure services

<a id="ref-idm45637752597064"></a><a id="ref-idm45637752595240"></a>Any catastrophic infrastructure impacts that require recovery should be caught rapidly by monitoring in the operational visibility stack. But there are changes that can cause silent data loss, data corruption, or availability. Using golden images and comparing them regularly to your infrastructure components can help identify straying from the test images quickly. Similarly, versioned infrastructure can help identify straying infrastructure and alert the appropriate engineers or automation.

<a id="ref-operating_system_and_hardware_errors"></a>

#### Operating system and hardware errors

<a id="ref-idm45637752582712"></a><a id="ref-idm45637752593176"></a><a id="ref-idm45637752592056"></a>As with infrastructure services, the majority of these problems should be rapidly caught by monitoring of logs and metrics. Edge cases that are not standard will require some thought and experience to identify and add to monitoring for early detection. Checksums on disk blocks is an example of this. Not all filesystems will do this, and teams working with critical data need to take the time to consider the appropriate filesystems that can identify silent corruption via checksumming.<a id="ref-idm45637752591048"></a><a id="ref-idm45637752581112"></a>

<a id="ref-building_block_2_diverse_storage"></a>

### Building Block 2: Diverse Storage

<a id="ref-idm45637752588920"></a><a id="ref-idm45637752587384"></a>An effective recovery strategy relies on data being placed on diverse areas of storage with different operating characteristics. Different recovery needs can be served by different storage areas, which not only ensures the right performance, but also the right cost and the right durability for any number of scenarios.

<a id="ref-onlinecomma_high-performance_storage"></a>

#### Online, high-performance storage

<a id="ref-idm45637752577208"></a>This is the storage pool most of your production data stores will run on. It is characterized by a high amount of throughput, low latency, and, thus, a high price point. When recovery time is of the utmost importance, putting recent copies of the datastore and associated incremental backups on this tier is paramount. This allows for rapid recovery for common and critical recovery scenarios, including full dataset copies after host failures or adding nodes rapidly for additional capacity. These pools often also have snapshots available.

<a id="ref-onlinecomma_low-performance_storage"></a>

#### Online, low-performance storage

<a id="ref-idm45637752574056"></a>This storage pool is often utilized for data that is not sensitive to latency. Larger disks have low throughput and latency profiles, and a lower price point. These storage pools are often much larger, holding more copies of data from further back in time. Relatively infrequent, low-impact, or long-running recovery scenarios utilize these older backups. Typical use cases include finding and repairing application or user errors that slipped by early detection.

<a id="ref-offline_storage"></a>

#### Offline storage

<a id="ref-idm45637752564216"></a><a id="ref-idm45637752571400"></a>Snapshots, <a id="ref-idm45637752570312"></a><a id="ref-idm45637752568984"></a>tape storage, or even something like Amazon Glacier are examples of this kind of storage. Snapshots store only Input/Output (I/O) blocks that have changed, allowing for even more copies to be retained at some level of resource overhead. Snapshots, if available via your volume manager or filesystem, can allow for rapid point-in-time recovery.

Tape or Glacier is typically off-site, requiring movement via vehicle or slow pipelines to bring it to an area where it can be made available for recovery. This type of storage can support business continuity and audit requirements but does not have a place in day-to-day recovery scenarios. Still, due to the size and cost, vast amounts of storage are available here, allowing for the potential of storing all data for the life of the business, or at least for a full legal compliance term.

<a id="ref-object_storage"></a>

#### Object storage

<a id="ref-idm45637752557560"></a>Object storage is a storage architecture that manages data as objects rather than files or blocks. Object storage gives features not available through traditional storage architectures, such as APIs, object versioning, and high degrees of availability via replication and distribution. This enables easy recovery of specific objects. Amazon Simple Storage Service (Amazon S3) is a classic example of an inexpensive, scalable, and reliable object-level storage tier.

Each of these tiers plays a part in a comprehensive strategy for recoverability across multiple potential scenarios. Without being able to predict every possible scenario, it is this level of breadth that is required. Next, we discuss the tools that utilize these storage tiers to provide recoverability.

<a id="ref-building_block_3_a_varied_toolbox"></a>

### Building Block 3: A Varied Toolbox

<a id="ref-idm45637752562328"></a>You will note that nowhere do I discuss replication as a way to effectively back up data for recovery. Replication is blind, and can cascade user errors, application errors, and corruption. You must look at replication as a necessary tool for data movement and synchronization, but not for creating useful recovery artifacts. Similarly, Redundant Array of Independent Disks (RAID) is not a backup; rather, it is a redundancy.

<a id="ref-full_physical_backups"></a>

#### Full physical backups

<a id="ref-idm45637752558920"></a><a id="ref-idm45637752552328"></a><a id="ref-idm45637752550456"></a>We know that we will need to do full restores at each level of scope: node level, cluster level and data center level. Rapid, portable full restores are incredibly powerful and mandatory in dynamic environments. A full backup can be done via full data copies over the network or via volumes that you can easily attach and detach from specific hosts or instances. To do this, you need full backups.

A full backup using online, high-performance storage is for immediate replacement into an online cluster. These backups are typically uncompressed because decompressing them takes a lot of time. Full backups using online, low-performance storage are utilized for building different environments, such as test, or for analytics and data forensics. Compression is an effective tool to allow for longer timelines of full backups on limited storage pools.

<a id="ref-incremental_physical_backups"></a>

#### Incremental physical backups

<a id="ref-idm45637752548632"></a>Incremental backups bridge the gap between the last full backup and a place in time after it. Physical incremental backups are generally done via data blocks that have a changed piece of data within it. Because full backups can be expensive, both in terms of performance impact during the backup as well as storage, incremental backups allow you to quickly bring up to date a full backup that might be older, for use in the cluster.

<a id="ref-full_and_incremental_logical_backups"></a>

#### Full and incremental logical backups

<a id="ref-idm45637752537976"></a><a id="ref-idm45637752546248"></a><a id="ref-idm45637752545064"></a>A full logical backup provides for portability and simpler extraction of subsets of data. They will not be used for rapid recovery of nodes, but instead are perfect tools for use in forensics, moving data between data stores and recovering specific subsets of data from large datasets.

<a id="ref-object_stores"></a>

#### Object stores

<a id="ref-idm45637752542488"></a><a id="ref-idm45637752534760"></a>Object stores, like logical backups, can provide for easy recovery of specific objects. In fact, object storage is optimized for this specific use case, and APIs can easily use it to programmatically recover objects as needed.

<a id="ref-building_block_4_testing"></a>

### Building Block 4: Testing

<a id="ref-idm45637752531416"></a>For such an essential infrastructure process as recovery, it is astonishing how often testing tends to fall by the wayside. Testing is an essential process to ensure that your backups are usable for recovery. Testing is often set up as an occasional process, to be run on an intermittent basis such as monthly or quarterly. Although this is better than nothing, it allows for large periods of time between tests during which backups can stop working.

There are two effective approaches to adding testing into ongoing processes. The first one is incorporating recovery into everyday processes. This way, recovery is constantly tested, allowing for rapid identification of bugs and failures. Additionally, constant recovery creates data about how long your recovery takes, which is essential in calibrating your recovery processes to meet Service-Level Agreements (SLAs). Examples of constant integration of recovery into daily processes include the following:

- Building integration environments
- Building testing environments
- Regularly replacing nodes in production clusters

If your environment does not allow for enough opportunities to rebuild data stores, you can also create a continuous testing process, whereby recovery of the most recent backup is a constant process, followed by verification of the success of that restore. Regardless of the presence of automation, even off-site backup tiers do require occasional testing.

With these building blocks, you can create a defense in depth for different recovery scenarios. By mapping out the scenarios and tools used to recover them, you can then begin evaluating your needs in terms of development and resources.

<a id="ref-championing_recovery_reliability"></a>

### Championing Recovery Reliability

<a id="ref-idm45637752522952"></a>Much of this section has been about creating infrastructure and focusing on enabling development teams to make better choices about how they store, change, and recover their data. This is the heart of reliability: leveraging the entire organization to do the right thing and giving them the best range of tools with which to do it. Next, let’s discuss the function of continuous delivery<a id="ref-idm45637752526984"></a>.<a id="ref-idm45637752525432"></a><a id="ref-idm45637752518184"></a>

<a id="ref-continuous_delivery_from_development_to_p"></a>

## Continuous Delivery: From Development to Production

<a id="ref-ch16.html8"></a><a id="ref-ch16.html9"></a>One of the highest-value activities the SRE can do is working with software engineers to build, test, and deploy application features. The traditional DBA was a gatekeeper, reviewing each database migration, database object, and query accessing the database. When satisfied, the DBA would plan an appropriate hand-crafted change and shepherd it through into production. A gatekeeper can rapidly become a bottleneck, however, leading to burnout on the part of the DBA and frustrations in software engineering.

My goal in this section is to look at how to effectively utilize your time, skills, and experience to effectively support a software engineering process that utilizes Continuous Integration (CI) and even Continuous Deployment without becoming a bottleneck.

<a id="ref-education_and_collaboration"></a>

### Education and Collaboration

<a id="ref-ch16.html10"></a>One of the first steps is educating the developer population. If a software engineer can make better choices about their data structures, their SQL, and the overall interaction strategies, there will be fewer needs for your direct intervention. By taking on the role of educator, you can have greater impact on the organization while fostering better relationships, trust, and communication.

I am suggesting that regular interactions and strategic efforts enable teams to have access to resources and autonomy for most decisions around the database. Remember to keep everything you do specific, measurable, and actionable. Define key metrics for your team’s success in this, and as you implement strategies and changes, see how they help the team.

This requires cross-functional interactions between people of different backgrounds, skill levels, and professional contexts to collaborate closely. Education and collaboration is a huge part of this process; it’s a great opportunity to shift out of the legacy “DBA” mode and become an integrated part of your technical organization.

<a id="ref-architecture"></a>

#### Architecture

<a id="ref-idm45637752510328"></a><a id="ref-idm45637752500456"></a>I am not a fan of static documentation separate from the processes that build and deploy architecture. With configuration management and orchestration systems, you get a lot of documentation for free. Putting tools on top of these to allow for easy discovery, borrowing, and, of course, annotation of notes and comments creates a living document for teams.

Your job is to make knowledge, context, and history available to engineers who are making decisions daily while working on features without your oversight. Building a knowledge base of design documents creates the structure necessary to build context and history around the architecture. These documents might apply to full projects that require new architectural components, or they might relate to smaller incremental changes or subprojects.

<a id="ref-data_model"></a>

#### Data model

<a id="ref-idm45637752493208"></a>Knowledge of the organization’s data is also critical. Knowing what is stored and where you can find it can eliminate a significant amount of redundancy and investigative time from the development process. This is also the opportunity to give best practices for which data stores are not appropriate for certain kinds of data.

<a id="ref-best_practices_and_standards"></a>

#### Best practices and standards

<a id="ref-idm45637752489144"></a>Giving engineers standards for the activities they engage in regularly is another effective method for optimizing the amount of value you are able to generate. You can do this incrementally as you help engineers and make decisions. If your organization regularly hires new engineers with no domain expertise, you can also converge these incremental decisions into an onboarding and training program. Here are some examples of this:

- Datatype standards
- Indexing
- Metadata attributes
- Datastores to use
- Metrics to expose
- Design patterns
- Migration and database change patterns

Publishing these as you work with engineers allows for [a self-service knowledge base](https://martinfowler.com/articles/evodb.html), which teams can access at any time rather than being forced to bottleneck on you.

<a id="ref-tools"></a>

#### Tools

<a id="ref-idm45637752483800"></a>Giving software engineers effective tools for their development process is the ultimate enabler. You might be helping them with benchmarking tools and scripts, data consistency evaluators, templates, or even configurators for new data stores. What you are doing is enabling greater velocity in the development process while simultaneously freeing up your time for higher-value efforts<a id="ref-idm45637752482168"></a>.<a id="ref-idm45637752480648"></a><a id="ref-idm45637752479144"></a>

<a id="ref-collaboration"></a>

## Collaboration

<a id="ref-idm45637752476264"></a>If you’re regularly educating, creating tools, and empowering engineers, you will naturally create good relationships. Any engineer should be empowered to reach out to you to ask for information or for the chance to pair while they work. This gives great value bidirectionally, as the SWEs learn more about how the SRE team works and what they look for, and the SRE team learns more about the software development process.

You can facilitate this further by proactively reaching out to engineers. There are features that have a large dependency and reliance on database development and refactoring. This is where the DBRE should be focusing their efforts to help guarantee success and efficiency. Ask to pair or be part of a team on these stories. Similarly, keeping an eye on migrations being committed into mainline will help the DBRE team cherry-pick where it needs to perform reviews.

Next, I discuss how to effectively support the various components of the delivery pipeline. While Continuous Delivery is not a new concept by any means, organizations have struggled to incorporate databases into the process. In each of the following sections, I will discuss how to effectively introduce the database layers into the full delivery cycle.

<a id="ref-deployment"></a>

## Deployment

<a id="ref-ch16.html11"></a><a id="ref-ch16.html12"></a>It makes sense to decompose data migrations in such a way that engineers can easily and incrementally modify environments with a minimum of risk. Your goal should be to empower engineers to recognize when their database changes require analysis and management by experts in order to be effectively introduced into production. Additionally, you would be able to give those engineers the tools to safely and reliably introduce most changes into production themselves. Optimally, you would give them the ability to push changes at any time rather than during restrictive maintenance windows.

<a id="ref-migrations_and_versioning"></a>

### Migrations and Versioning

<a id="ref-idm45637752471560"></a>Each change set that is applied to the database should be given a numeric version. You generally do this by using incrementing integers that are stored in the database after a change set is applied. This way, your deployment system can easily look at the database and discover the current version. This allows you to easily apply changes when preparing to push code. If a code deployment is certified for database version 456, and the current database version is 455, the deployment team knows that it must apply the change set for 456 prior to pushing code.

So, a software engineer has committed change set 456 into the code base, and integration has been successfully run with no breaking changes. What comes next?

<a id="ref-impact_analysis"></a>

### Impact Analysis

<a id="ref-idm45637752455352"></a><a id="ref-idm45637752463352"></a>We discussed impact analysis in the previous section under post-commit testing. Some impacts, such as the invalidation of stored code in the database, or violation of security controls, are gates that cannot be passed. The software engineer must go back and modify their changes until these impacts have been mitigated.

Some impacts can include the following:

- Locking of shared objects
- Saturation of resources
- Data integrity issues
- Broken or stalled replication

<a id="ref-migration_patterns"></a>

### Migration Patterns

<a id="ref-ch16.html13"></a><a id="ref-ch16.html14"></a>After impact analysis, the software engineer should be able to make a decision on the appropriate way to deploy the migration. For many migrations, there is no reason to need to go through a lot of incremental changes and extensive review work to execute. New objects, data inserts and other operations can be easily pushed through to production.

After data is in the system, however, changes or removal of existing data, and modification or removal of objects with data in them, can create opportunities for your migration to impact service levels, as discussed earlier. It is at this time that the engineer should bring the DBRE in. Luckily, there is a finite set of changes that can be planned for. As you work with engineers to plan and execute migrations, you build a repository of patterns for changes. At some point, if these migrations happen frequently and painlessly enough, you can automate them.

The more flags and safeguards you put in place to enable safety in production for everyone, the more confidence you create in all teams. This results in development velocity. Now, assume that our intrepid software engineer who has checked in change set 456 has had their change flagged due to an alter that is deemed to be impactful. At this point, the engineer can use a migration pattern for that operation if it has been applied and documented. Otherwise, one should be created in collaboration with the DBRE team.

<a id="ref-migration_testing"></a>

#### Migration testing

<a id="ref-idm45637752441592"></a>Even though it might seem self-evident, it is imperative to recognize that if a change set’s implementation details are modified, the revised migration must be committed and fully integrated before deployment in post-integration environments, including production.

<a id="ref-rollback_testing"></a>

#### Rollback testing

<a id="ref-idm45637752445448"></a><a id="ref-idm45637752447032"></a>In addition to testing migrations and their impact, the DBRE and their supported teams must consider the failure of migrations or deploys and the rolling back of partial or full change sets. Database change scripts should be checked in at the same time as migrations. There can be autogenerated defaults for some migrations such as table creations, but there must be an accounting for data that comes in. Therefore, I don’t recommend reverting by simply dropping an object. Renaming tables allows them to still be accessible in case data was written and must be recovered.

Migration patterns also enable ease in the process of defining rollbacks. The lack of an effective rollback script can be a gating factor in the integration and deployment process. To validate that the scripts work, you can use the following deployment and testing pattern:

- Apply change set
- Quick integration tests
- Apply rollback change set
- Quick integration tests
- Apply change set
- Quick integration tests
- Longer and periodic testing

Much like testing recoveries, testing fallbacks is critical and you must incorporate it into every build and deploy process.<a id="ref-idm45637752433016"></a><a id="ref-idm45637752431496"></a>

<a id="ref-championing_cd"></a>

### Championing CD

<a id="ref-idm45637752427432"></a>Database changes are inevitably the last blocker for truly continuous delivery. The more you enable rapid, safe, and predictable changes to the database tier, the greater the organization’s ability to be competitive in the marketplace. Additionally, this is the greatest opportunity for building trust and rapport between teams. It must be a priority!<a id="ref-idm45637752426008"></a><a id="ref-idm45637752424600"></a>

<a id="ref-making_the_case_for_dbre"></a>

## Making the Case for DBRE

<a id="ref-idm45637752421640"></a>Throughout this chapter, I have attempted to show how the landscape of database engineering has shifted. I’d like to thank you for taking the time to read this. I am so very passionate about helping one of the most burdensome and byzantine of technical careers to evolve. I believe that the DBRE movement is one that can drive so much value to data-driven services and organizations.

My hope is that you are inspired to explore these shifts in your organization and that you are eager to learn more. But, most important, I hope I’ve helped you see that there is opportunity to bring the time-honored role of DBA into the modern world and into the future. The role of DBA isn’t going away, and whether you are new to this career or a tried-and-scarred veteran, I want you to have a long career ahead of you as you drive value to every organization of which you are a part. Should you be inspired to dig more into this topic, I recommend the following readings.<a id="ref-idm45637752419992"></a><a id="ref-idm45637752411288"></a>

<a id="ref-further_readings-id00015"></a>

## Further Reading

- Campbell, Laine and Charity Majors. [<em>Database Reliability Engineering</em>](https://bit.ly/database-reliability-engineering) (O’Reilly, 2017).
- Kleppman, Martin. [<em>Designing Data Intensive Applications</em>](http://shop.oreilly.com/product/0636920032175.do) (O’Reilly, 2017).
- Morris, Kief. [<em>Infrastructure as Code</em>](http://shop.oreilly.com/product/0636920039297.do) (O’Reilly, 2015).
- Humble, Jez and David Farley. <em>Continuous Delivery</em> (Addison-Wesley).

<a id="ref-idm45637752406744"></a>

## Contributor Bio

Laine Campbell works as Senior Vice President of Engineering at Fastly. She was also founder and CEO of PalominoDB/Blackbird, a consultancy servicing the database needs of companies including Obama for America, Activision Call of Duty, Adobe Echosign, Technorati, Livejournal, and Zendesk.

## Notes

<a id="ref-ch17fn01"></a><sup>[1](#ref-ch17fn01-marker)</sup> Original attribution for this goes to Bill Baker, Microsoft Distinguished Engineer.
