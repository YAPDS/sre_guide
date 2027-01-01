{
  "title": "19. Do Docs Better: Integrating Documentation into the Engineering Workflow",
  "heading": "Chapter 19. Do Docs Better: Integrating Documentation into the Engineering Workflow",
  "weight": 27,
  "translationKey": "seeking-sre/19-do-docs-better-integrating-documentation-into-the-engineering-workflow",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch19.html",
  "previous": "19-00-part-iii-sre-best-practices-and-technologies",
  "following": "20-active-teaching-and-learning"
}

<a id="ref-do_docs_better"></a>

<em>Ríona MacNamara and Shylaja Nukala, with Stas Miasnikoŭ, Aaron Gillies, Jeremy Sharpe, Google, and Niall Richard Murphy, Microsoft</em>

<a id="ref-ch19.html0"></a><a id="ref-ch19.html1"></a><a id="ref-ch19.html2"></a><a id="ref-ch19.html3"></a><a id="ref-ch19.html4"></a><a id="ref-ch19.html5"></a><a id="ref-ch19.html6"></a>Across the software industry, confidence in engineering documentation is low. [Stack Overflow’s 2016 developer survey](https://insights.stackoverflow.com/survey/2016#work-challenges-at-work) ranked documentation as the number two challenge facing developers.

This is a problem. Missing, incomplete, or stale or inaccurate documentation hurts development velocity, software quality, and—critically for SREs—service reliability. And the frustration it creates can be a [major cause of job unhappiness for developers](https://arxiv.org/pdf/1703.04993.pdf).

Documentation takes time and effort, and this is especially challenging for SREs. SREs often spend 35% of their time on operational work, which leaves only 65% for development. Time spent on documentation needs to come out of the development budget, and this is challenging if there’s a perception that creating and maintaining documentation is grunge work that might not be recognized or rewarded during performance review and promotion processes.

How can this be changed? How do you make your organization understand the value of engineering documentation, encourage engineers to create and maintain it, and convince management and leadership that doing so is an activity worthy of recognition, funding, and reward?

<a id="ref-idm45637751649160"></a>At Google, we’re lucky to have a strong technical writing organization, but our writers tend to focus on high-impact, high-visibility projects. The truth is that most engineering and SRE teams need to create and maintain their own documentation, and they have not always found this easy or appealing. However, since 2015 we have made significant progress in improving the quality and availability of internal engineering information. In this chapter, we share what we’ve learned and provide recommendations in the hope that they will be useful to the SRE, SWE, or technical writer looking to do docs better. In particular, we focus on the following:

**<dfn>Defining documentation quality</dfn>**

We propose a framework and vocabulary for defining documentation quality and show (with a focus on SRE operations) how you can use these to define documentation requirements.

**<dfn>Integrating documentation into the engineering workflow</dfn>**

Documentation is a core part of engineering work. <em>In theory</em>! In practice, the creation and maintenance of documentation often requires expensive context switching and, as a result, tends to be neglected. We share our experience of integrating documentation with our code base and workflow tools.

**<dfn>Communicating the value of documentation</dfn>**

To drive change in an organization and to convince leadership that documentation is worth the investment, you need to be able to communicate the business impact of your documentation work.

It might be true that documentation is not fully integrated into engineering practices today. Luckily, there is a precedent we can look to for inspiration, vocabulary, and models: software testing. Ten years ago, testing was very much in the same situation that documentation is now: ad hoc, unstandardized, and unpredictable. Today at Google, unit testing, regression testing, and integration testing are all so deeply integrated into engineering processes and tooling that pushing untested code to production simply isn’t practical. Testing at Google is a rigorous, highly accepted practice that is fully integrated into the engineering workflow. We can do the same for documentation.

<a id="ref-defining_quality_what_do_good_docs_look_l"></a>

## Defining Quality: What Do Good Docs Look Like?

<a id="ref-ch19.html7"></a>The definition of documentation quality is, essentially, simple:

> A document is good <em>when it fulfills its purpose</em>.

But before we can measure or report on documentation quality, we need a vocabulary for describing it. In this section, we propose a vocabulary lifted directly from the field of software testing, where it is used to describe various aspects of software quality. Essentially, there are two aspects of documentation quality—<em>structural quality</em> and <em>functional quality</em>—that each contribute to the overall quality of a document.

<a id="ref-ch19.html8"></a>Structural quality is what usually comes to mind when one is describing technical documentation, and it’s definitely the quality that is being invoked when technical writers refer to themselves as “wordsmiths.” Structural quality describes <em>what the documentation should be like</em>. A document or document set has high structural quality if it meets the following criteria:

- Spelling and grammar are correct
- It complies with style and usage guidelines
- It uses proper voice and tone
- It’s well organized and easy to navigate

Structural quality can be relatively easy to determine: spelling is either correct or it isn’t; style is followed or it isn’t; links work or they don’t. This ease of measurement makes it tempting to use structural quality as the default measure of quality for your doc set. If you’re measured and evaluated on the basis of the structural quality of your docs, it’s tempting to overemphasize it at the expense of overall quality. Docs need only be good enough for their purpose, and internal-facing docs describing a system that is constantly in flux require a lower level of polish and style than customer-facing content.

<a id="ref-idm45637751622488"></a>Functional quality<em>,</em> on the other hand, describes the <em>effectiveness</em> of your docs<em>.</em> A document with high functional quality is one that satisfies its stated requirements. These requirements generally reflect business goals. For example, outages cost money and erode customer experience, so they need to be resolved quickly. Therefore, playbooks relied on by SREs need to be complete and up to date; service overviews need to cover the basic information required to understand a service; and postmortems need to include information needed to understand what happened and provide a list of action items for reducing the possibility of recurrence and/or make recovery more straightforward.

For example, for a playbook, we can ask whether it provides all the information an SRE needs to handle an emergency or outage:

- Does the playbook provide 100% coverage of alerts?
- Can the team rely on the playbook to perform on-call duties?
- Is the playbook reliable (highly available)?
- Is it easy to create and update entries?
- Is each alert description accurate and complete?
- Does each entry give enough information to understand and resolve the alert?
- Does the entry give guidance on escalation?

Now, it’s definitely true that functional quality often depends on structural quality. The most effective instructions in the world won’t be useful if SREs can’t navigate to them, or their links are broken, or the language is unintelligible. But the truth is that functional quality is <em>always</em> more important:

- High structural quality + low functional quality = poor overall quality
- OK structural quality + good functional quality = good overall quality

Of course, high functional quality + high structural quality is ideal. But it might not be worth the effort. SRE doesn’t strive for 100% reliability in production, and we shouldn’t strive for perfection in documentation. Perfection costs too much, and its pursuit comes at the cost of work that could improve other documentation or even your service itself. What’s important, especially for internal documentation, is that critical information exists and is clearly conveyed.<a id="ref-idm45637751613864"></a>

Because it’s so tightly tied to business and product goals, functional quality has a much stronger relationship to what we perceive as <em>value</em>. We believe that to meet the goals of our business, functional quality must be our primary goal.

<a id="ref-functional_requirements_for_sre_documenta"></a>

### Functional Requirements for SRE Documentation

<a id="ref-ch19.html9"></a>In this section, we look at what SRE documentation must deliver to support the core SRE functions, including the following:

**<dfn>Monitoring and metrics</dfn>**

Establishing desired service behavior, measuring how the service is actually behaving, and correcting discrepancies

**<dfn>Emergency response</dfn>**

Noticing and responding effectively to service failures in order to preserve the service’s conformance to the Service-Level Agreement (SLA)

**<dfn>Capacity planning</dfn>**

Projecting future demand and ensuring that a service has enough capacity in appropriate locations to satisfy that demand

**<dfn>Service turnup and turndown</dfn>**

Instantiating and deleting service capacity in a predictable fashion, often as a consequence of capacity planning

**<dfn>Change management</dfn>**

Altering the behavior of a service while preserving desired service behavior

**<dfn>Performance</dfn>**

Design, development, and engineering related to scalability, isolation, latency, throughput, and efficiency

To do their job, SREs need to be effective across two domains (development and operations), and they need documentation to understand and run services in production. However, in this section we limit ourselves to discussing examples of the core documents SREs rely on to run production services. These include <em>service overviews</em>, <em>playbooks</em> and <em>procedures</em>, <em>postmortems</em>, <em>policies</em>, and <em>SLAs</em>. A comprehensive discussion of all types of SRE documentation is unfortunately beyond the scope of this chapter—as are the general requirements for project developer documentation—but you can apply the principles we describe to all technical documentation.

<a id="ref-service_overviews"></a>

#### Service overviews

<a id="ref-idm45637751585416"></a><a id="ref-idm45637751588312"></a>These are critical for SRE understanding of the services they support. SREs need to understand the system architecture, components and dependencies, and service contacts and owners. Service overviews are a collaborative effort between the development team and the SRE team. They are designed to guide and prioritize SRE engagement and uncover areas for further investigation. These overviews are often an output of the [production readiness review](https://landing.google.com/sre/book/chapters/evolving-sre-engagement-model.html) process.

A basic service overview provides SREs with enough information about the service to dig deeper, which is particularly important for onboarding new SREs. A complete service overview provides a thorough description of the service and how it reacts with the world around it as well as links to dashboards, metrics, and related information that SREs need to solve unexpected issues.

<a id="ref-playbooks"></a>

#### Playbooks

<a id="ref-idm45637751582024"></a><a id="ref-idm45637751580312"></a>Playbooks are quintessential operational docs, and they enable on-call engineers to respond to alerts generated by service monitoring. Playbooks contain instructions for verification, troubleshooting, and escalation for each alert generated from monitoring processes. Playbooks typically match alert names generated from monitoring systems. They contain commands and steps that need to be tested and reviewed for accuracy. They often require updates when new troubleshooting processes become available, and when new failure modes are uncovered or dependencies are added.

Playbooks are not exclusive to alerts and can also include <em>production procedures</em> for pushing releases, monitoring, and troubleshooting. Other examples of production procedures include service turnup and turndown, service maintenance, and emergency/escalation.

<a id="ref-postmortems"></a>

#### Postmortems

<a id="ref-idm45637751575656"></a><a id="ref-idm45637751573576"></a>SREs work with large-scale, complex, distributed systems, and they also enhance services with new features and addition of new systems. Therefore, incidents and outages are inevitable given the velocity of change. Postmortems are an essential tool for SRE, and they represent SRE’s formalized process of learning from incidents.

A postmortem describes a production outage or paging event, including (at minimum): a timeline, description of user impact, root cause, and action items and lessons learned. The postmortem is written by a member of the group that experienced the outage, preferably someone who was involved and can take responsibility for the follow-up. [A postmortem needs to be written in a blameless manner](https://landing.google.com/sre/book/chapters/postmortem-culture.html). It should include the information needed to understand what happened, and a list of action items that would significantly reduce the possibility of recurrence, reduce the impact, and/or make recovery more straightforward.

<a id="ref-policies"></a>

#### Policies

<a id="ref-idm45637751567272"></a><a id="ref-idm45637751571944"></a>These are documents that mandate specific technical and nontechnical policies for production.

Technical policies can apply to areas such as production change logging, logs retention, internal service naming (naming conventions engineers should adopt as they implement services), and use of protocols governing emergency access.

Policies can also apply to process. Escalation policies help engineers to classify production issues as emergencies and nonemergencies, and provide recommendations on the appropriate action for each category. On-call expectations policies outline the structure and responsibilities of team members.

<a id="ref-slas"></a>

#### SLAs

<a id="ref-idm45637751559432"></a><a id="ref-idm45637751562488"></a>SRE teams document their service(s) SLA for availability and latency, and monitor service performance relative to the SLA.

Documenting and publishing an SLA and rigorously measuring the end-user experience and comparing it to the SLA allows SRE teams to innovate more quickly. This also results in less friction between SRE and SWE teams because they can negotiate targets and results objectively and avoid subjective discussions of risk.

<a id="ref-defining_success_metrics"></a>

#### Defining success metrics

As you define your documentation requirements, it’s also important to define how you will <em>measure</em> the functional quality of your docs. This is important both for ongoing maintenance and improvement for your docs, but it’s also essential if you want to be able to communicate the value of your work to the rest of your organization.

For example, a playbook should enable an on-call SRE to respond to an alert or complete a procedure. A playbook has high functional quality if an SRE was able to handle an alert without the need for escalation, and if the postmortem did not identify documentation as a contributing factor to the incident. A service overview has high functional quality if it provides the SRE the context needed to handle an outage<a id="ref-idm45637751551528"></a>.<a id="ref-idm45637751555816"></a>

<a id="ref-integrating_docs_into_the_engineering_wor"></a>

## Integrating Docs into the Engineering Workflow

Based on our experience, we strongly recommend that SWE and SRE keep documentation in source control, alongside its associated code. We discuss this in more detail in the rest of this chapter, but in summary: when documentation is written in a simple format and stored in source control next to the code it describes, engineers can create and update that documentation as part of their regular engineering workflow, using their existing tools. In addition, this approach enables integration with the engineering toolchain, such as code search and review tools, and IDEs; and because the relationship between code and docs is explicit, it supports automation and better discovery of content.

<a id="ref-google_experience_g3doc_and_engplay"></a>

### The Google Experience: g3doc and EngPlay

<a id="ref-ch19.html10"></a><a id="ref-ch19.html11"></a><a id="ref-ch19.html12"></a>Back in the spring of 2014, a couple of Google technical writers with some time on their hands decided to do something unprecedented: talk to their customers (internal engineers) and understand the challenges that they faced with respect to documentation. As expected, they found most engineers were deeply unhappy with the state of internal engineering docs. But almost universally they felt bad about feeling bad. They <em>understood</em> docs were important, they <em>knew</em> it wasn’t possible for every team to have a technical writer, and they <em>wished</em> they could do a better job.

Some of the issues came from mismatched expectations. For users, documentation is <em>urgent</em>: they need answers now. But for creators, documentation is often low-priority, especially given the obstacles to its creation. At Google, almost all of these obstacles stemmed from fragmentation: documentation was scattered across multiple repositories, including our internal wiki, Google Docs, our intranet, and internal [Google Sites](http://sites.google.com). This meant that in order to create or edit docs, engineers had to leave their development environment, find the right doc location, and spend time on formatting, layout, and other issues. Context switching like this is expensive. A 20-minute interruption while working on a project entails two context switches; realistically, this interruption results in a loss of a couple hours of truly productive work.

Given limited time and tough requirements, how could you justify work on documentation, especially when you weren’t confident that this work would be rewarded at performance review, and particularly when it stole focus from your primary task, coding? Something had to give. Generally, it was the docs.

Granted, Google is an extreme case. Our code base, google3, is described as having more than [2 billion lines of code](https://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/), and might be the biggest code base in the world. Many tens of thousands of engineers work with it and Piper (the version control system that sits on top of the code base), submitting tens of thousands of changes every day, modifying millions of lines of code each week. The workflow tools engineers used every day were deeply integrated with google3 and with Piper. Coding, building, testing, and releasing software in a system like this provides extraordinary efficiencies. But these efficiencies had no impact on documentation, which lived pretty much anywhere you wanted it to and had <em>no</em> explicit connection to the project code or standard engineering workflow and tools.

What would be possible if documentation was written in a simple portable format called <a id="ref-idm45637751539032"></a>Markdown and stored next to its associated code? After all, GitHub’s documentation model—in which docs were written in Markdown and stored with the code—worked well. Why couldn’t we do the same at Google? Our initial idea was very simple: enable engineers to find, create, and maintain docs by keeping documentation in a <em>simple portable format</em> (Markdown), <em>next to its associated code</em>, and <em>rendering it at a URL that reflected its location in the code base</em>. This strategy had some obvious benefits:

- Markdown is easy to learn and easily readable in source. Its simplicity also means that it’s portable: If what we designed didn’t work, it would be simple to take our Markdown content and move it somewhere else.
- SWEs and SREs could edit their docs, send them for review, and submit them to source control using the exact same tools they used to create and edit code.
- Keeping the docs with their associated code would make it much easier for engineers to find them. Instead of leaving their IDE and hunting around in Sites, wiki, or Docs, engineers could just edit a Markdown file in their regular IDE and send it for review along with the code that triggered its update.
- It created the very powerful possibility of integrating rendering into our internal IDEs, generating a default expectation that at least a minimal document—a README—would be present.
- Rendering the page at a URL that reflected the location of the doc in Piper would make the association between the doc and the project clear to users searching for information on our intranet.

Our original prototype did very little other than render plain Markdown. We tested it with a couple of teams. “Wow, that’s ugly,” they said. “But the idea? It’s…interesting.” Give us a better look and feel, they said, and some navigation, and better formatting for things like code blocks, and we might use it.

The g3doc team went away and began adding these basic features as well as theming that removed the need for authors to think about formatting and look and feel. Quietly, we began working with a small number of teams to help migrate their content to the new platform. Slowly, word began spreading. As interest grew, several things happened:

- The g3doc team was joined by engineers and writers from across Google who found that g3doc was missing features crucial to their teams and who volunteered to build those features. This grass-roots, bottom-up model of development was, we believe, critical to ensuring that the platform reflected the requirements of a very broad set of users.
- Other engineering tools, such as our internal code search and review tools, and our internal IDEs added g3doc-based features such as the ability to preview a file before it was submitted to the depot. These changes were small in and of themselves, but they removed friction from the workflow and made it far more seamless to create and edit files with regular engineering workflow tools.
- The platform acquired champions: highly visible engineers and leaders who promoted its usage to their teams and organizations posted on internal social media and began requiring their teams to use g3doc.

For the first few months, adoption was slow, but about six months in, interest exploded. Adoption was largely viral: teams discovered g3doc and chose to migrate to it. Three years later (October 2017), almost all engineering documentation at Google (thousands of projects) use g3doc and its less engineering-centric cousin, CompanyDoc. As a result, Google deprecated its internal wiki, resulting in less fragmentation of engineering knowledge across the company.

But even though adoption figures like these are gratifying, anybody can create documentation; what’s important is that the documentation is maintained up to date, and that requires a change in developer behavior. Our theory was that if you made it as simple as possible for engineers to create and maintain documentation, and if you enabled them to do that as part of their regular workflow, and if you created a cultural expectation that docs existed, the quality of engineering documentation would improve. And it appears to be working. About 75% of all Google engineers submit doc changes monthly; an average doc file is updated several times a month; and, crucially, around a third of all changelists containing code also contain documentation files. These metrics indicate that developer behavior is changing and that documentation is in fact becoming a standard part of internal engineering practice at Google.

<a id="ref-ch19.html13"></a>We also launched EngPlay, a version of g3doc intended for SRE playbooks. EngPlay provides centralized hosting for playbooks within Google. EngPlay is more resilient than g3doc, to ensure that content is available in case of outages. EngPlay also has additional features to ensure that playbooks are complete and reflect the current state of the system:

- Each alert has its own documentation page. A tool automatically compares alerts from the monitoring configs to the playbook entries and throws a warning if an alert is undocumented <em>or</em> documentation exists for a missing alert.
- If a page is not found at its expected URL, a minimalistic mechanism checks likely variants of that URL, increasing discoverability.
- Support for variables allows EngPlay to adjust alert documentation pages with information from our monitoring, such as the ID of the job that generated the alert, the ID of the affected cluster, and even live graphs that reflect the current state of the system.

Both g3doc and EngPlay use the same (EngDoc) server as a backend. EngPlay hosts playbooks with the sole focus of being extremely reliable, while g3doc is meant for general documentation. Therefore, the core differences between g3doc’s capabilities and EngPlay’s capabilities are conceptual.

EngPlay’s reliability was a top priority from its beginning. It can survive almost all outages and is available if and when there is an emergency. Due to this need for extreme reliability, which requires EngPlay to be a separate job and have its own dedicated path in Piper to serve, its features are limited in comparison to g3doc.

<a id="ref-what_we_learned"></a>

### What We Learned

This section outlines some of our core principles around documentation, based on our experience with g3doc and EngPlay.

<a id="ref-where_possiblecomma_documentation_should"></a>

#### <a id="ref-idm45637751509016"></a><a id="ref-idm45637751505400"></a>Where possible, documentation should live in source control, alongside its associated code

This enables SWEs and SREs to edit their docs, send for review, and submit to source control using the same tools they use to create and edit code. As a result, engineers are far more likely to maintain the docs they do create. In addition, a predictable location for docs makes those docs more discoverable by humans and systems.

But we also discovered that keeping documentation alongside its associated code enabled new features and functionality that removed much of the toil from creating and maintaining documentation. For example:

- A Markdown linter and a formatter, eventually integrated into our IDEs and into the presubmit pipeline, removes the need to manually tinker with Markdown
- The ability to expose project metadata (such as project code locations and key contacts) from code configuration files on documentation sites
- The ability to automatically detect broken links in the documentation corpus and notify owners
- The ability to include live code in documentation instead of relying on static code blocks that are destined to decay as the underlying code changes

Our experience tells us that the best solution is for docs to live alongside code; however, we realize it’s not always possible. If this g3doc-style system doesn’t work for your project, the most critical step is to <em>choose a canonical repository for your documents</em>.

<a id="ref-pick_the_simplest_markup_language_that_su"></a>

#### Pick the simplest markup language that supports your needs

<a id="ref-idm45637751495656"></a><a id="ref-idm45637751493128"></a><a id="ref-idm45637751492008"></a>The two core principles behind g3doc’s decision to use Markdown are that <em>content must be easy to edit and read in source</em>, and that <em>content should be separated from display</em>. In our system, the g3doc server handles rendering and formatting. It should always be possible to ditch the renderer and read the content in source, and, in fact, in the case of certain outages, it might be essential that SRE playbooks are readable in source. Raw HTML is allowed but not encouraged for reasons of readability.

However, depending on your requirements, you might have different guiding principles. [DocBook](https://en.wikipedia.org/wiki/DocBook) is a nightmare to read in source, but it supports a lot of flexible output. Not everyone shares our love of Markdown. People often choose it because GitHub supports it, but GitHub also supports an awful lot of other formats such as reStructured Text (RST) and ASCIIdoc. There are a lot of different flavors of Markdown (g3doc uses GitHub-flavor with some added customizations, and our renderer is based on Hoedown). Just remember that your goal is to remove as much friction as possible from the task of creating and editing documentation. Any complexity in your choice of markup language must be justified by the real benefit you get from it.

<a id="ref-integrations_are_key_to_adoption"></a>

#### Integrations are key to adoption

<a id="ref-idm45637751487160"></a><a id="ref-idm45637751485944"></a>Our first integration was extremely simple: the ability to preview a rendered version of a document before it was submitted to source control. Yet adding this link to our code review tool was critical to adoption, and g3doc usage surged immediately after its launch. Similarly, we made it easy to view a rendered version of a doc directly from our code search and browse tool. Many smaller integrations (such as support for short links for internal URLs and syntax highlighting) followed; none of them was critical in itself, but each removed a small piece of friction from the documentation process and made the platform far more attractive as a result. Newer integrations have focused on removing much of the toil from the process of writing documentation. For example, a linter checks files for style and formatting issues, and a formatter automatically formats Markdown files so that they comply with the g3doc style guide. Both of these tools can be invoked from all IDEs used internally.<a id="ref-idm45637751477128"></a>

Essentially, the most important lesson we learned is that <em>engineers will create and maintain documentation if you make it as simple as possible for them to do so</em><a id="ref-idm45637751480408"></a><a id="ref-idm45637751481480"></a><a id="ref-idm45637751479576"></a>.

<a id="ref-doing_docs_better_best_practices"></a>

## Doing Docs Better: Best Practices

<a id="ref-ch19.html14"></a>In this section, we cover recommendations for documentation practices to improve the quality of the documentation for your organization.

<a id="ref-create_templates_for_each_documentation_t"></a>

### Create Templates for Each Documentation Type

<a id="ref-idm45637751472088"></a>After you’ve determined the functional requirements and quality indicators for each document your service delivers, codify those requirements by building them into a set of templates.

Templates make documentation easier to create and far easier to use.

- <em>They make it easy for authors to create documentation</em> by providing a clear structure that they can populate quickly with relevant information. With a good template, creating a simple document can be as easy as filling out a form.
- <em>They ensure that documentation is complete</em> by including sections for all required pieces of documentation. If a certain piece of information is not yet available or doesn’t apply, it’s fine to mark these as “TBD” or “N/A,” but each section should be addressed.
- <em>They make it easy for readers</em> to quickly understand the topic of the doc, the type of information it’s likely to contain, and how it’s organized. In addition, your template should ensure that the reader knows when the doc was last updated and by whom.

[The <em>Site Reliability Engineering</em> book](https://landing.google.com/sre/book/index.html) contains several examples of documentation templates. Here’s a sample Playbook template that provides structure and guidance for engineers filling in the content:

~~~
Title
The title should be the name of the alert (e.g., Generic Alert_AlertTooGeneric).
Author:
Last updated:

Overview
Address the following:
What does this alert mean?
Is it a paging or an email-only alert?
What factors contributed to the alert?
What parts of the service are affected?
What other alerts accompany this alert?
Who should be notified?

Alert Severity
Indicate the reason for the severity (email or paging) of the alert 
and the impact of the alerted condition on the system or service.

Verification
Provide specific instructions on how to verify that the condition is ongoing.

Troubleshooting
List and describe debugging techniques and related information sources here.
Include links to relevant dashboards. Include warnings. Address the following:
What shows up in the logs when this alert fires?
What debug handlers are available?
What are some useful scripts or commands? What sort of output do they generate?
What are some additional tasks that need to be done after the alert is resolved?

Solution
List and describe possible solutions for addressing this alert. 
Address the following:
How do I fix the problem and stop this alert?
What commands should be run to reset things?
Who should be contacted if this alert happened due to user behavior?
Who has expertise at debugging this issue?

Escalation
List and describe paths of escalation. Identify whom to notify (person or team) 
and when. If there is no need to escalate, indicate that.

Related Links
Provide links to relevant related alerts, procedures, and overview documentation.
~~~

<a id="ref-better_greater_than_best_set_realistic_st"></a>

### Better > Best: Set Realistic Standards for Quality

<a id="ref-idm45637751452152"></a>A core SRE principle is that Google strives to make our systems reliable enough to keep our users happy, but no more reliable than that. Increasing reliability comes at a cost: maximizing stability limits how fast new features can be developed and how quickly products can be delivered to users, and it dramatically increases their cost, which in turn reduces the numbers of features that a team can afford to offer.

Requiring high standards of writing can be counterproductive, intimidating engineers from creating docs. Similarly, polishing a document past the point where key information is up to date, discoverable, and clearly conveyed is a waste of time that could be spent improving other parts of the documentation (or your service itself). Just as code is an iterative process, so too is documentation.

Learn to embrace what <a id="ref-idm45637751442552"></a>Anne Lamott describes as the “shitty first draft”: an imperfect document is infinitely more useful than a perfect one that does not yet exist. Ask yourself this: Does this doc meet its functional requirements and is the required information present and clearly conveyed? If the answer is yes, hold the doc changes to the minimum reasonable standard. After a document has met that quality bar, <em>move on</em>. Good writing is <em>great</em> to see, but don’t block changelists because the author used the passive voice in a doc. Don’t be that engineer.

<a id="ref-require_docs_as_part_of_code_review"></a>

### Require Docs as Part of Code Review

<a id="ref-idm45637751464008"></a><a id="ref-idm45637751448200"></a>Documentation is like testing: nobody really wants to do it. But in other cases, code reviewers have power: we can withhold approval until the docs are sufficient. Do this!

Not all changes require doc updates, of course. Here’s a good rule of thumb:

> If a developer, SRE, or user of your project needs to change their behavior after this change, the changelist should include doc changes.

On the other hand, if a change doesn’t require tests, it probably <em>doesn’t</em> require documents either. Examples include refactors and experiment tweaks. Use your judgment.

As always, simplify and automate this process as much as possible. At Google, teams can enforce a presubmit check that either looks for a flag that indicates a doc update isn’t necessary (presubmit checks for style issues can prevent a lot of arguments, too). We also allow owners of a file to submit changes without a review.

If your team balks at the requirement, remind members that simple project documentation is about saving the information in your head so that others can access it later <em>without bothering you</em><em>.</em> And doc updates aren’t usually onerous; generally, the size of your documentation change scales with the size of your CL. If your CL contains a thousand lines of code, you might need to write a few hundred lines of documentation. If it contains a one-line change, you might just need to change only a word or two.

Finally, remember that docs don’t need to be perfect; they need merely be <em>good enough</em>. What’s important is that key information is conveyed clearly.

<a id="ref-ruthlessly_prune_your_docs"></a>

### Ruthlessly Prune Your Docs

<a id="ref-idm45637751436744"></a>A small set of fresh and accurate docs is better than a large assembly of “documentation” in various states of disrepair.

Every line of documentation, just like every line of code, should serve a purpose. When documentation isn’t serving a useful purpose, it should—like code—be archived or deleted. Unnecessary or unhelpful documentation is a tax; it’s a kind of technical debt, adding complexity and uncertainty and often obscuring or even contradicting useful information.

At Google, we encourage SWEs and SREs to fearlessly delete no-longer-useful documentation. The magic of source control means that we can easily restore them if the need occurs, but it rarely does.

If you don’t have a way to restore deleted documents, for the love of all that’s holy move them to an “Archived” directory, mark them as “Deprecated” (possibly the only legitimate use of `<blink>`), and ideally provide a link to the new version.

<a id="ref-recognize_and_reward_documentation"></a>

### Recognize and Reward Documentation

<a id="ref-idm45637751427368"></a>Documentation, as we have already noted, takes time and effort. One of the barriers to better documentation is that it has often been perceived as toil: drudge work that is not recognized or rewarded at performance review or in the promotion process. But documentation is [core engineering work that reduces toil](https://landing.google.com/sre/book/chapters/eliminating-toil.html) and improves the reliability of a service. If SREs are to do docs right, that work needs to come out of the 50% time they have budgeted for development.

This is a reality that needs to be faced. It requires managers and leads to rigorously identify documentation requirements, establish baseline standards for quality, and ensure that this work is budgeted for in the project schedule and recognized during performance review and promotion time.

Because leadership support is so important to driving change, the next section focuses on how to best communicate the value and impact of documentation work in your organization.<a id="ref-idm45637751426392"></a>

<a id="ref-communicating_the_value_of_documentation"></a>

## Communicating the Value of Documentation

<a id="ref-ch19.html15"></a>If you want to convince fellow engineers and leadership to invest time and resources in documentation, it’s essential that you gather data that accurately demonstrates the <em>quality</em>, <em>effectiveness</em>, and <em>value</em> of your documentation.

Avoid the temptation to rely on structural quality data. Such data can be easy to collect, but it’s uncompelling and provides a weak statement of impact that is unlikely to support your case; for example:

- “I submitted 90 changelists that updated the documentation.”
- “I wrote 37 pages of a service overview.”
- “Everything was spelled correctly.”
- “My style and usage conform to our style guide.”
- “My documentation was mostly task based.”

Sure, those stats are a bad way to evaluate the work of a very junior writer who is just beginning to learn the craft of technical writing. But they’re a <em>terrible</em> way to demonstrate the value and impact of the noble work you have undertaken to improve documentation in your organization.

Remember, when you talk about the impact of your doc work, you’re talking about the <em>business value of your output</em>. While structural data is unpersuasive, functional data is convincing.

Although structural quality is generally pretty easy to measure, functional data has a different shape and can be trickier to gather. It typically falls into three buckets:

**<dfn>Measurable success</dfn>**

If an alert was successfully handled using your documentation, and no documentation-related issues are revealed in the postmortem, your documentation has high functional quality.

**<dfn>User behavior</dfn>**

Your product team wants people to try out a new feature. If you can test how many users read the docs and try the feature, you can measure how well you satisfied this requirement.

**<dfn>Sentiment data</dfn>**

This is trickier, is prone to misunderstanding, and can be too easily dismissed. “Not statistically significant!” “It’s just someone’s opinion!” But sentiment data is real data, and it can sometimes be the only data you can get. When a user tells you that they like your doc, they are explicitly telling you that the doc met their requirements. When a team adopts your documentation platform or uses your documentation templates, they are telling you that the platform or templates are useful to them. You can gather sentiment data via surveys, bug and issue tracking, feedback mechanisms on the page itself, or by talking to the teams you support.

Functional quality data enables you to build a compelling story around documentation, like this:

- Our SRE team had a goal to decrease the time it takes for a new engineer to go on call.
- I pitched a proposal to create a playbook with complete documentation for all alerts.
- The team accepted the proposal. I worked with the engineers to revamp the playbook so that each entry clearly conveyed what the alert meant and provided ways to immediately address and mitigate any negative effect.
- As the result of the document effort, the revamped playbook received five times more visits.
- Engineers reported that they could rely on the playbook during on-call.
- A follow-up study indicated that there was an <em>x</em>% decrease in the time it takes for a new engineer to go for on-call.

Here’s another example, demonstrating how Stas communicated the value of moving SRE playbooks to EngPlay:

> With EngPlay, I developed an improved version of our playbook service, but the adoption wasn’t great. People preferred to stay with the old clunky but battle-tested implementation. After six months, only 10% moved onto the new version. Moreover, I was constantly dragged into explaining to people why I’ve done what I’ve done, why and how they should move onto a new version. I started feeling like I increased fragmentation instead of cleaning the mess. At that point, I wrote a <em>very</em> basic set of documents outlining the most common questions:
>
> - Why the new platform for playbooks?
> - What are the benefits?
> - How to migrate to it?
>
> As a result:
>
> - The stream of private conversations almost entirely drained. In the rare case that someone would ask, I could just send them a link to a document. I finally could concentrate on improving the platform itself.
> - When the documentation was available, new adopters began contributing to it. This created a chain reaction of more users → more improvements to the documentation → more users.
> - In the next three months, 30% more projects migrated to EngPlay—a six-fold increase in the adoption rate.
> - Six months later, almost all services had adopted EngPlay for their playbooks.

This is a story we can communicate in all sorts of ways:

- With other SREs and with technical writers, who might be interested in learning from your experiences and adopting your processes.
- With our managers, who need to be able to understand why we’re spending our time on documentation.
- At performance review and promotion time, when you need to be able to build a case for recognition.
- With the other teams we work with and collaborate with on documentation.

Functional data is compelling. Gather it and use it to state a case for impact and convince your team, your organization, and your leadership that investing in documentation is worth doing.

Because it is<a id="ref-idm45637751380408"></a>.<a id="ref-idm45637751379256"></a><a id="ref-idm45637751378008"></a><a id="ref-idm45637751376392"></a><a id="ref-idm45637751375176"></a><a id="ref-idm45637751373960"></a><a id="ref-idm45637751372744"></a><a id="ref-idm45637751371528"></a>

<a id="ref-related_reading"></a>

## Further Reading

- ZWISCHENZUGS, [“Things I Learned Managing Site Reliability for Some of the World’s Busiest Gambling Sites”](https://zwischenzugs.com/2017/04/04/things-i-learned-managing-site-reliability-for-some-of-the-worlds-busiest-gambling-sites/).

<a id="ref-idm45637751366904"></a>

## Contributor Bios

Ríona MacNamara is a senior staff technical writer at Google who has focused extensively on internal engineering documentation and process, and believes that documentation is as fundamental to the discipline of software engineering as testing.

Shylaja Nukala is a technical writing lead for Google Site Reliability Engineering, where she has worked for 12 years. She leads the documentation, information management, and select training efforts for SRE, Cloud, and Google engineers. Prior to Google, she was a staff technical writer at Epiphany and Sony Electronics. She holds a PhD in communication studies from Rutgers University.

Stas Miasnikoŭ is a site reliability engineer at Google.

Aaron Gillies manages a software documentation group in Google Cloud in New York City.

Jeremy Sharpe is a senior software engineer at Google. Over six years with Google, he’s worked on ads, shopping, and cloud, but some of his favorite contributions have been to engineering documentation tools and education as part of his 20% time.

Niall Richard Murphy has been working in internet infrastructure for over 20 years, and is currently Director of Software Engineering for Azure Production Infrastructure Engineering in Microsoft’s Dublin office. He is a company founder, an author, and a photographer, and holds degrees in computer science and mathematics and poetry studies. He is the instigator, coauthor, and editor of <em>Site Reliability Engineering</em> and <em>The Site Reliability Workbook</em> (both O’Reilly).
