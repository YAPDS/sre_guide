{
  "title": "11. SRE Patterns Loved by DevOps People Everywhere",
  "heading": "Chapter 11. SRE Patterns Loved by DevOps People Everywhere",
  "weight": 17,
  "translationKey": "seeking-sre/11-sre-patterns-loved-by-devops-people-everywhere",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch11.html",
  "previous": "10-clearing-the-way-for-sre-in-the-enterprise",
  "following": "12-devops-and-sre-voices-from-the-community"
}

<a id="ref-sre_patterns_loved_by_devops_people_every"></a>

<em>Gene Kim, IT Revolution</em>

> This is an edited excerpt from [<em>The DevOps Handbook</em>](http://shop.oreilly.com/product/9781942788003.do) by Gene Kim, Jez Humble, John Willis, and Patrick Debois (O’Reilly, 2016).

<a id="ref-ch11.html0"></a><a id="ref-ch11.html1"></a><a id="ref-ch11.html2"></a><a id="ref-ch11.html3"></a><a id="ref-ch11.html4"></a><a id="ref-ch11.html5"></a><a id="ref-ch11.html6"></a>When David Blank-Edelman asked me to contribute a chapter on the SRE body of knowledge and the impact it has had on the DevOps community, I gave a very enthusiastic “Yes!”

Although some might argue that SRE and DevOps are mutually exclusive, I argue the opposite. In my opinion, it is difficult to overstate the impact that SRE has had on framing how the operations community can best contribute to organizational goals and improving the productivity of developers. <a id="ref-idm45637753571368"></a>As Ben Treynor Sloss, VP of SRE at Google, famously said in his 2014 SREcon presentation: “I define SRE as what happens when software engineers create an operations group.”

In that famous presentation, Treynor Sloss introduces the breathtaking concept of a truly self-balancing system, where an organization first decides on an acceptable error budget, which then guides the prioritization of nonfunctional requirements and gates the decision to deploy and release.

During the research and writing of <em>The DevOps Handbook</em> (along with my coauthors Jez Humble, John Willis, and Patrick Debois), I couldn’t help but notice how many of the DevOps patterns that we love and now can take for granted were pioneered at Google.

Here are three of my favorite patterns, excerpted from <em>The DevOps Handbook</em>, that can be traced to the SRE body of knowledge. Almost any organization can integrate them into its daily work.

<a id="ref-pattern_1_birth_of_automated_testing_at_g"></a>

## Pattern 1: Birth of Automated Testing at Google

<a id="ref-ch11.html7"></a><a id="ref-ch11.html8"></a><a id="ref-ch11.html9"></a><a id="ref-ch11.html10"></a><a id="ref-ch11.html11"></a>Automated testing addresses a truly significant and unsettling problem. Gary Gruver observes that “without automated testing, the more code we write, the more time and money is required to test our code—in most cases, this is a totally unscalable business model for any technology organization.”

Although Google now undoubtedly exemplifies a culture that values automated testing at scale, this wasn’t always the case. <a id="ref-idm45637753551400"></a>In 2005, when Mike Bland joined the organization, deploying to <em>Google.com</em> was often extremely problematic, especially for the Google Web Server (GWS) team. As Bland explains:

> The GWS team had gotten into a position in the mid-2000s where it was extremely difficult to make changes to the web server, a C++ application that handled all requests to Google’s home page and many other Google web pages. As important and prominent as [Google.com](http://Google.com) was, being on the GWS team was not a glamorous assignment—it was often the dumping ground for all the different teams who were creating various search functionality, all of whom were developing code independently of each other. They had problems such as builds and tests taking too long, code being put into production without being tested, and teams checking in large, infrequent changes that conflicted with those from other teams.

The consequences of this were large—search results could have errors or become unacceptably slow, affecting thousands of search queries on [<em>google.com</em>](https://google.com). The potential result was loss not only of revenue, but customer trust.

Bland describes how it affected developers deploying changes: “Fear became the mind-killer. Fear stopped new team members from changing things because they didn’t understand the system. But fear also stopped experienced people from changing things because they understood it all too well.”<sup><a id="ref-ch12fn01-marker"></a>[1](#ref-ch12fn01)</sup> Bland was part of the group that was determined to solve this problem.

<a id="ref-idm45637753552824"></a>GWS team lead Bharat Mediratta believed automated testing would help. As Bland describes:

> They created a hard line: no changes would be accepted into GWS without accompanying automated tests. They set up a continuous build and religiously kept it passing. They set up test coverage monitoring and ensured that their level of test coverage went up over time. They wrote up policy and testing guides and insisted that contributors both inside and outside the team follow them.

The results were startling. As Bland notes:

> GWS quickly became one of the most productive teams in the company, integrating large numbers of changes from different teams every week while maintaining a rapid release schedule. New team members were able to make productive contributions to this complex system quickly, thanks to good test coverage and code health. Ultimately, their radical policy enabled the [Google.com](http://Google.com) home page to quickly expand its capabilities and thrive in an amazingly fast-moving and competitive technology landscape.

But GWS was still a relatively small team in a large and growing company. The team wanted to expand these practices across the entire organization. Thus, the Testing Grouplet was born, an informal group of engineers who wanted to elevate automated testing practices across the entire organization. Over the next five years, they helped replicate this culture of automated testing across all of Google.<sup><a id="ref-ch12fn02-marker"></a>[2](#ref-ch12fn02)</sup>

Now when any Google developer commits code, it is automatically run against a suite of hundreds of thousands of automated tests. If the code passes, it is automatically merged into trunk, ready to be deployed into production. Many Google properties build hourly or daily, then pick which builds to release; others adopt a continuous “Push on Green” delivery philosophy.

The stakes are higher than ever—a single code deployment error at Google can take down every property, all at the same time (such as a global infrastructure change or when a defect is introduced into a core library that every property depends upon).

<a id="ref-idm45637753530920"></a>Eran Messeri, an engineer in the Google Developer Infrastructure group, notes, “Large failures happen occasionally. You’ll get a ton of instant messages and engineers knocking on your door. \[When the deployment pipeline is broken,\] we need to fix it right away, because developers can no longer commit code. Consequently, we want to make it very easy to roll back.”

What enables this system to work at Google is engineering professionalism and a high-trust culture that assumes everyone wants to do a good job as well as the ability to detect and correct issues quickly. Messeri explains:

> There are no hard policies at Google, such as, “If you break production for more than 10 projects, you have an SLA to fix the issue within 10 minutes.” Instead, there is mutual respect between teams and an implicit agreement that everyone does whatever it takes to keep the deployment pipeline running. We all know that one day, I’ll break your project by accident; the next day, you may break mine.

<a id="ref-idm45637753533368"></a>What Mike Bland and the Testing Grouplet team achieved has made Google one of the most productive technology organizations in the world. By 2013, automated testing and continuous integration at Google enabled more than 4,000 small teams to work together and stay productive, all simultaneously developing, integrating, testing, and deploying their code into production. All their code is in a single, shared repository, made up of billions of files, all being continuously built and integrated, with 50% of their code being changed each month. Some other impressive statistics on their performance include the following:

- 40,000 code commits/day
- 50,000 builds/day (on weekdays, this can exceed 90,000)
- 120,000 automated test suites
- 75 million test cases run daily
- 100-plus engineers working on the test engineering, continuous integration, and release engineering tooling to increase developer productivity (making up 0.5% of the R&amp;D workforce)<a id="ref-idm45637753526584"></a><a id="ref-idm45637753540456"></a><a id="ref-idm45637753527320"></a><a id="ref-idm45637753524088"></a><a id="ref-idm45637753522712"></a>

<a id="ref-pattern_2_launch_and_handoff_readiness_re"></a>

## Pattern 2: Launch and Handoff Readiness Review at Google

<a id="ref-ch11.html13"></a><a id="ref-ch11.html14"></a><a id="ref-ch11.html15"></a><a id="ref-ch11.html16"></a>Even when developers are writing and running their code in production-like environments in their daily work, operations can still experience disastrous production releases because it is the first time we actually see how our code behaves during a release and under true production conditions. This result occurs because operational learnings often happen too late in the software life cycle.

When this is left unaddressed, the result is often production software that is difficult to operate. As an anonymous ops engineer once said, “In our group, most system administrators lasted only six months. Things were always breaking in production, the hours were insane, and application deployments were painful beyond belief—the worst part was pairing the application server clusters, which would take us six hours. During each moment, we all felt like the developers personally hated us.”

This can be an outcome of not having enough ops engineers to support all the product teams and the services we already have in production, which can happen in both functionally and market-oriented teams.

One potential countermeasure is to do what Google does, which is have development groups self-manage their services in production before they become eligible for a centralized ops group to manage. By having developers be responsible for deployment and production support, we are far more likely to have a smooth transition to operations.

To prevent the possibility of problematic, self-managed services going into production and creating organizational risk, we can define launch requirements that must be met in order for services to interact with real customers and be exposed to real production traffic. Furthermore, to help the product teams, ops engineers should act as consultants to help them make their services production-ready.

By creating launch guidance, we help ensure that every product team benefits from the cumulative and collective experience of the entire organization, especially operations. Launch guidance and requirements will likely include the following:

**<dfn>Defect counts and severity</dfn>**

Does the application actually perform as designed?

**<dfn>Type/frequency of pager alerts</dfn>**

Is the application generating an unsupportable number of alerts in production?

**<dfn>Monitoring coverage</dfn>**

Is the coverage of monitoring sufficient to restore service when things go wrong?

**<dfn>System architecture</dfn>**

Is the service loosely coupled enough to support a high rate of changes and deployments in production?

**<dfn>Deployment process</dfn>**

Is there a predictable, deterministic, and sufficiently automated process to deploy code into production?

**<dfn>Production hygiene</dfn>**

Is there evidence of enough good production habits that would allow production support to be managed by anyone else?

Superficially, these requirements might appear similar to traditional production checklists we have used in the past. However, the key differences are that we require effective monitoring to be in place, deployments to be reliable and deterministic, and an architecture that supports fast and frequent deployments.

If any deficiencies are found during the review, the assigned ops engineer should help the feature team resolve the issues or even help re-engineer the service if necessary so that it can be easily deployed and managed in production.

At this time, we might also want to learn whether this service is subject to any regulatory compliance objectives or if it is likely to be in the future:

- Does the service generate a significant amount of revenue? (For example, if it is more than 5% of total revenue of a publicly held US corporation, it is a “significant account” and in-scope for compliance with Section 404 of the Sarbanes-Oxley Act of 2002 \[SOX\].)
- Does the service have high user traffic or have high outage/impairment costs (i.e., do operational issues risk creating availability or reputational risk)?
- Does the service store payment cardholder information such as credit card numbers, or personally identifiable information such as Social Security numbers or patient care records? Are there other security issues that could create regulatory, contractual obligation, privacy, or reputation risk?
- Does the service have other regulatory or contractual compliance requirements associated with it, such as US export regulations, PCI-DSS, HIPAA, and so forth?

This information helps ensure that we effectively manage not only the technical risks associated with this service, but also potential security and compliance risks. It also provides essential input into the design of the production control environment. See examples of the launch and handoff readiness reviews in Figures [11-1](#ref-fig1101) and [11-2](#ref-quotation_marklaunch_readiness_review_and).

<a id="ref-fig1101"></a>

![The launch readiness review” at Google](assets/ssre_1101.png)

<em>Figure 11-1. The launch readiness review at Google (source: [“SRE@Google: Thousands of DevOps Since 2004”](https://www.youtube.com/watch?v=iIuTnhdTzK0), YouTube video, 45:57, posted by USENIX, January 12, 2012)</em>

<a id="ref-quotation_marklaunch_readiness_review_and"></a>

![The handoffs readiness review” at Google](assets/ssre_1102.png)

<em>Figure 11-2. The handoffs readiness review at Google (source: [“SRE@Google: Thousands of DevOps Since 2004”](https://www.youtube.com/watch?v=iIuTnhdTzK0), YouTube video, 45:57, posted by USENIX, January 12, 2012)</em>

<a id="ref-idm45637753485400"></a>As Tom Limoncelli, coauthor of <em>The Practice of Cloud System Administration</em> (Addison-Wesley, 2002) and a former site reliability engineer at Google, mentions in one of his talks, “In the best case, product teams have been using the LRR checklist as a guideline, working on fulfilling it in parallel with developing their service, and reaching out to SREs to get help when they need it.” Furthermore, Limoncelli once told me in 2016:

> The teams that have the fastest HRR production approval are the ones that worked with SREs earliest, from the early design stages up until launch. And the great thing is, it’s always easy to get an SRE to volunteer to help with your project. Every SRE sees value in giving advice to project teams early and will likely volunteer a few hours or days to do just that.

The practice of SREs helping product teams early is an important cultural norm that is continually reinforced at Google. Limoncelli explained, “Helping product teams is a long-term investment that will pay off many months later when it comes time to launch. It is a form of ‘good citizenship’ and ‘community service’ that is valued; it is routinely considered when evaluating engineers for SRE promotions.”<a id="ref-idm45637753482168"></a><a id="ref-idm45637753476888"></a><a id="ref-idm45637753473912"></a><a id="ref-idm45637753472488"></a>

<a id="ref-pattern_3_create_a_shared_source_code_rep"></a>

## Pattern 3: Create a Shared Source Code Repository

<a id="ref-ch11.html17"></a><a id="ref-ch11.html18"></a><a id="ref-ch11.html19"></a><a id="ref-ch11.html20"></a>A firm-wide, shared source-code repository is one of the most powerful mechanisms used to integrate local discoveries across the entire organization. When engineers update anything in the source code repository (e.g., a shared library), it rapidly and automatically propagates to every other service that uses that library, and it is integrated through each team’s deployment pipeline.

Google is one of the largest examples of using an organization-wide shared source-code repository. By 2015, Google had a single shared source-code repository with more than 1 billion files and more than 2 billion lines of code. This repository is used by every one of its 25,000 engineers and spans every Google property, including Google Search, Google Maps, Google Docs, Google+, Google Calendar, Gmail, and YouTube.<sup><a id="ref-ch12fn03-marker"></a>[3](#ref-ch12fn03)</sup>

One of the valuable results of this is that engineers can leverage the diverse expertise of everyone in the organization. <a id="ref-idm45637753459992"></a>Rachel Potvin, a Google engineering manager overseeing the Developer Infrastructure group, told [<em>Wired</em>](https://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/) that every Google engineer can access “a wealth of libraries” because “almost everything has already been done.”

<a id="ref-idm45637753464872"></a>Furthermore, as Eran Messeri explains, one of the advantages of using a single repository is that it allows users to easily access all of the code in its most up-to-date form, without the need for coordination.

We put into our shared source-code repository not only source code, but also other artifacts that encode knowledge and learning, including the following:

- Configuration standards for our libraries, infrastructure, and environments (Chef recipes, Puppet manifests, etc.)
- Deployment tools
- Testing standards and tools, including security
- Deployment pipeline tools
- Monitoring and analysis tools
- Tutorials and standards

Encoding knowledge and sharing it through this repository is one of the most powerful mechanisms we have for propagating knowledge. <a id="ref-idm45637753454392"></a>As Randy Shoup told me in 2014:

> The most powerful mechanism for preventing failures at Google is the single code repository. Whenever someone checks in anything into the repo, it results in a new build, which always uses the latest version of everything. Everything is built from source rather than dynamically linked at runtime—there is always a single version of a library that is the current one in use, which is what gets statically linked during the build process.

<a id="ref-idm45637753452328"></a>In his book, Tom Limoncelli states that the value of having a single repository for an entire organization is so powerful, it is difficult to even explain.

> You can write a tool exactly once and have it be usable for all projects. You have 100% accurate knowledge of who depends on a library; therefore, you can refactor it and be 100% sure of who will be affected and who needs to test for breakage. I could probably list a hundred more examples. I can’t express in words how much of a competitive advantage this is for Google.

At Google, every library (e.g., libc, OpenSSL, as well as internally developed libraries such as Java threading libraries) has an owner who is responsible for ensuring that the library not only compiles, but also successfully passes the tests for all projects that depend upon it, much like a real-world librarian. That owner is also responsible for migrating each project from one version to the next.

Consider the real-life example of an organization that runs 81 different versions of the Java Struts framework library in production—all but one of those versions have critical security vulnerabilities, and maintaining all of those versions, each with its own quirks and idiosyncrasies, creates significant operational burden and stress. Furthermore, all of this variance makes upgrading versions risky and unsafe, which in turn discourages developers from upgrading. And the cycle continues.

The single source repository solves much of this problem, as well as having automated tests that allow teams to migrate to new versions safely and confidently.

If we are not able to build everything off a single source tree, we must find another means to maintain known good versions of the libraries and their dependencies. For instance, we might have an organization-wide repository such as Nexus, Artifactory, or a Debian or RPM repository, which we must then update where there are known vulnerabilities, both in these repositories and in production systems.<a id="ref-idm45637753438936"></a><a id="ref-idm45637753443192"></a><a id="ref-idm45637753439704"></a><a id="ref-idm45637753451528"></a>

<a id="ref-conclusion_ch11"></a>

## Conclusion

I hope these patterns show a glimpse of the obvious bridges between SRE and DevOps—they have far more in common than most would imagine and are certainly grounded in similar principles and goals.<a id="ref-idm45637753435112"></a><a id="ref-idm45637753435800"></a><a id="ref-idm45637753437048"></a><a id="ref-idm45637753434056"></a><a id="ref-idm45637753432680"></a><a id="ref-idm45637753431304"></a><a id="ref-idm45637753429928"></a>

<a id="ref-further_reading_and_source_material"></a>

## Further Reading and Source Material

- DevOps Enterprise Summit 2015 talk by Mike Bland: [“Pain Is Over, If You Want It”](http://www.slideshare.net/ITRevolution/does15-mike-bland-pain-is-over-if-you-want-it-55236521), Slideshare.net, posted by Gene Kim, November 18, 2015.
- GOTO Conference talk by Eran Messeri, “What Goes Wrong When Thousands of Engineers Share the Same Continuous Build?” Aarhus, Denmark, October 2, 2013.
- Tom Limoncelli, [“SRE@Google: Thousands Of DevOps Since 2004”](http://www.youtube.com/watch?v=iIuTnhdTzK0), YouTube video of USENIX Association Talk, NYC, posted by USENIX, 45:57, posted January 12, 2012.
- Ben Treynor, [“Keys to SRE”](https://www.usenix.org/conference/srecon14/technical-sessions/presentation/keys-sre) (presentation, Usenix SREcon14, Santa Clara, CA, May 30, 2014).
- Cade Metz, [“Google Is 2 Billion Lines of Code—and It’s All in One Place”](http://www.wired.com/2015/09/google-2-billion-lines-codeand-one-place/), <em>Wired</em>, September 16, 2015.
- Eran Messeri, [“What Goes Wrong When Thousands of Engineers Share the Same Continuous Build?”](http://scribes.tweetscriber.com/realgenekim/206) (2013).
- Tom Limoncelli, [“Yes, you can really work from HEAD”](http://everythingsysadmin.com/2014/03/yes-you-really-can-work-from-head.html), EverythingSysAdmin.com, March 15, 2014.
- Tom Limoncelli, [“Python is better than Perl6”](https://everythingsysadmin.com/2011/01/python-is-better-than-perl6.html), [EverythingSysAdmin.com](http://EverythingSysAdmin.com), January 10, 2011.
- “Which programming languages does Google use internally?,” [Quora.com](http://Quora.com) forum, accessed May 29, 2016; [“When will Google permit languages other than Python, C++, Java and Go to be used for internal projects?”](https://www.quora.com/When-will-Google-permit-languages-other-than-Python-C-Java-and-Go-to-be-used-for-internal-projects/answer/Neil-Kandalgaonkar), [Quora.com](http://Quora.com) forum, accessed May 29, 2016.
- Tom Limoncelli, Strata Chalup, and Christina Hogan, <em>The Practice of Cloud System Administration</em> (Addison-Wesley: 2002).

<a id="ref-idm45637753426536"></a>

## Contributor Bio

Gene Kim is a multiple award-winning CTO, researcher, and coauthor of <em>The Phoenix Project</em>, <em>The DevOps Handbook</em>, and <em>Accelerate</em> (IT Revolution). He is the organizer of the DevOps Enterprise Summit conferences.

## Notes

<a id="ref-ch12fn01"></a><sup>[1](#ref-ch12fn01-marker)</sup> Bland described that at Google, one of the consequences of having so many talented developers was that it created “imposter syndrome,” a term coined by psychologists to informally describe people who are unable to internalize their accomplishments. Wikipedia states that “despite external evidence of their competence, those exhibiting the syndrome remain convinced that they are frauds and do not deserve the success they have achieved. Proof of success is dismissed as luck, timing, or a result of deceiving others into thinking they are more intelligent and competent than they believe themselves to be.”

<a id="ref-ch12fn02"></a><sup>[2](#ref-ch12fn02-marker)</sup> They created training programs, pushed the famous Testing on the Toilet newsletter (which they posted in the bathrooms), developed the Test Certified roadmap and certification program, and led multiple “fix-it” days (i.e., improvement blitzes), which helped teams improve their automated testing processes so that they could replicate the amazing outcomes that the GWS team was able to achieve.

<a id="ref-ch12fn03"></a><sup>[3](#ref-ch12fn03-marker)</sup> The Chrome and Android projects reside in a separate source-code repository, and certain algorithms that are kept secret, such as PageRank, are available only to certain teams.
