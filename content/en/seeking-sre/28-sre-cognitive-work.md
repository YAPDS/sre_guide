{
  "title": "28. SRE Cognitive Work",
  "heading": "Chapter 28. SRE Cognitive Work",
  "weight": 37,
  "translationKey": "seeking-sre/28-sre-cognitive-work",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch28.html",
  "previous": "27-psychological-safety-in-sre",
  "following": "29-beyond-burnout"
}

<a id="ref-sre_cognitive_work"></a>

<em>John Allspaw and Richard Cook, Adaptive Capacity Labs</em>

> <em><a id="ref-idm45637749739032"></a>…</em><em>irony that the more advanced a control system is, so the more crucial may be the contribution of the human operator.</em>
>
> Bainbridge, 1983.

<a id="ref-introduction-id00009"></a>

## Introduction

<a id="ref-ch28.html0"></a><a id="ref-ch28.html1"></a><a id="ref-ch28.html2"></a><a id="ref-ch28.html3"></a><a id="ref-ch28.html4"></a>The modern “system” is a constantly changing melange of hardware and software embedded in a variable world. Together, the hyperdistribution, fluctuant composition, constantly varying workload, and continuous modification of modern technology assemblies comprises a unique challenge to those who design, maintain, diagnose, and repair them. We are involved in exploring this challenge and trying to understand how people are able to keep our systems working and, in particular, how they make sense out of what is happening around them. What we find is both inspiring and worrisome. Inspiring because the studies reveal highly refined expertise in people and groups along with novel mechanisms for bringing that expertise to bear. Worrisome because the technology and organization are so often poorly configured to make this expertise effective.

Together with our colleagues, we have studied people doing SRE work, the problems they face, the approaches they take, and the issues that arise in the middle. From a distance this work is often imagined as narrowly technical, even mundane. Examining the work as done, in contrast, reveals that SRE work is often stormy and sometimes dangerous.

This chapter gives a brief overview of what we think we now know about modern technology and the work of people who design, maintain, diagnose, and repair it. There are similarities between groups doing SRE work and those in working in other high-consequence domains. We conclude with some general suggestions about ways to better support the work and more specific suggestions about how to better characterize work in this demanding, conflicted environment.

<a id="ref-what_do_sre_people_doquestion_mark"></a>

## What Do SRE People <em>Do</em>?

<a id="ref-idm45637749721800"></a><a id="ref-idm45637749720168"></a>The names given to physical and virtual places where people congregate to confront incidents<sup><a id="ref-ch28fn1-marker"></a>[1](#ref-ch28fn1)</sup> (e.g., “war room” and “command center”) suggest that incidents sometimes have existential qualities that merit comparison to being at the center of a cyclone. Yet, even in the midst of the cyclone, we find people acting deliberately, thoughtfully, and (at least outwardly) calmly to cope with what is happening. These people are <em>working</em>—doing purposeful things that employ a specific type of expertise and doing them because that is their job. [Table 28-1](#ref-some_activities_of_sres_during_incidents) shows some of the duties of SREs around the time of an incident.

<table id="ref-some_activities_of_sres_during_incidents">
<caption><span>Table 28-1. </span>Some activities of SREs during incidents</caption>
<thead>
<tr>
<th><strong>Activity</strong></th>
<th><strong>Example</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Decoding reports and observed behaviors into meaningful patterns that “explain” the event and its consequences</td>
<td>Some (but not all) locations reporting outage could mean a networking problem or a software version problem</td>
</tr>
<tr>
<td>Acting to keep the technologies working</td>
<td>Adding more compute instances to reduce pressure on connected subsystems or components</td>
</tr>
<tr>
<td>Weighing available courses of action, <em>many of which cannot be rolled back</em></td>
<td>Bouncing the server</td>
</tr>
<tr>
<td>Making decisions to protect the system, often decisions involving sacrifice of one or more goals</td>
<td>Forcing a network partition to allow recovery; killing slow-running database queries until they can be fixed in code</td>
</tr>
<tr>
<td>Gathering and directing resources that are needed or might be needed</td>
<td>Coordinating with SaaS vendor technical staff; traffic shedding or rerouting during a DDOS attack</td>
</tr>
<tr>
<td>Anticipating and avoiding future bottlenecks in the response</td>
<td>Planning on-call shift handoff to rest the working team</td>
</tr>
<tr>
<td>Providing assessments of the immediate situation and its likely and possible future trajectories</td>
<td>Conference call with CIO; public-facing web page updates about the incident</td>
</tr>
</tbody>
</table>

Like cyclones, incidents in complex systems reverberate, sometimes for long periods. Repairing the damage, restoring the capacity, and making changes to avoid future incidents can take weeks or even months to complete. Understanding the deep sources of an incident is frequently impossible while the cyclone is raging. Many organizations have both formal and informal methods for incident review intended to surface and identify these deep sources. SREs have duties here as well. Engagement with postmortems and the assignment of action items are examples.

The activities shown in [Table 28-1](#ref-some_activities_of_sres_during_incidents) are <em>cognitive</em> activities. The work is taking place inside the heads of SREs and expressed by their words and actions. To understand the work that they do requires understanding the <em>cognition</em> of the SREs. Understanding human cognition in complex work domains is challenging but possible.

Useful techniques have been developed in other fields such as aviation, nuclear power, and other intrinsically hazardous domains. It is interesting to note that, although the examples on the right side of [Table 28-1](#ref-some_activities_of_sres_during_incidents) are specific to the network-connected information technology, the left-side activities are more generic. We find similar activities going on in a host of other high-consequence domains, from air traffic control to intensive care units (Nemeth et al., 2004) There are groups of people doing SRE-like cognitive work across a variety of domains.

<a id="ref-why_should_we_care_about_practitioner_cog"></a>

## Why Should We Care About Practitioner Cognition?

<a id="ref-ch28.html5"></a>It was once thought that systems could be designed and built so that their operation, maintenance, and repair could be reduced to well-defined tasks, capable of being specified in all important aspects. The notion that work can be reduced to a narrowly specified best way was popularized by <a id="ref-idm45637749687128"></a>Fredrick Winslow Taylor (1856–1915). The idea of a well-structured, carefully regulated workplace was best exemplified by the automobile assembly lines of <a id="ref-idm45637749686120"></a>Henry Ford (1863–1947).

Experience during the second World War, especially with airplanes, began to undermine deterministic views of human performance. Although some assembly processes might be completely specified, <em>operational</em> situations brought humans into contact with diverse situations and settings that demanded expertise that went beyond written procedure following. In retrospect it is clear that there were very few situations where work could be reduced to a set of unambiguous rules.

The expertise needed to make things work, to fix them when they are broken, and to manage the consequences of failure is often arcane, subtle, and tacit. Understanding where this expertise comes from, how it is deployed, and how it is sustained in communities of practice (Lave and Wenger, 1991) is inherently the study of cognition in the wild (Hutchins, 1995). As <a id="ref-idm45637749679480"></a>Bainbridge (1986) observed, one of the ironies of automation is that increasing its sophistication and power does not reduce the need for expertise but instead increases it. Building a thorough, grounded understanding of how practitioner cognition works is critical to the operation of modern systems and will only become more so as the complexity and reach of those systems expand.

<a id="ref-critical_decisions_made_under_uncertainty"></a>

### Critical Decisions Made Under Uncertainty and Time Pressure Cannot Be Scripted

<a id="ref-idm45637749677720"></a><a id="ref-idm45637749673144"></a>The modern view of human engagement with complex systems arose from a confluence of ideas and research threads in the 1970s and broke into the open following the nuclear accident at <a id="ref-idm45637749674296"></a>Three Mile Island (TMI) on March 28, 1979. Prior to TMI, it was widely believed that nuclear power plants had invested so heavily in safety that major accidents were virtually impossible. Safety was encoded in design, the automated systems, and the procedures. Plant operations were regarded as simply a matter of following those procedures, which were thought to be objective and completely specified. TMI showed that this idea was fundamentally flawed. Complexity and circumstance could and would combine to create novel situations for which procedures were underspecified and inadequate. These challenging situations would require operators to build understandings of the specific situation, to weigh the risks of different approaches, to track the evolving condition of the plant and revise their understandings, and redirect attention and effort.

The 15-year period after TMI was one of rich and rancorous debate about safety complexity, automation, and human performance. It spawned multiple, productive research threads that continue to bear fruit today. And the idea of “error” as a discrete type of human performance that could be counted, channeled, and trained away simply collapsed. The approaches we use to study SREs at work were developed in large part because of TMI.

What TMI made clear is that engineers, operators, and others involved in the moment-by-moment workings of complex systems need to have the means and opportunity to understand how those systems are working and to predict how actions taken will play out—especially when the systems are breaking or broken. Achieving this depends on being able to understand their cognition in the real world of work.

<a id="ref-human_performance_in_modern_complex_syste"></a>

### Human Performance in Modern Complex Systems: The Main Themes

<a id="ref-idm45637749662632"></a><a id="ref-idm45637749675000"></a>There is an extensive literature about human performance in complex systems, the analysis of such systems, and the sources of successful and unsuccessful operations of these systems. There are several main themes that come from this work (see [Table 28-2](#ref-themes_in_human_performance_in_complex_sy)). Some of these have obvious application to SRE work, but even the most promising among them require careful preparation if they are to be made truly useful.

<table id="ref-themes_in_human_performance_in_complex_sy">
<caption><span>Table 28-2. </span>Themes in human performance in complex systems</caption>
<thead>
<tr>
<th><strong>Theme</strong></th>
<th><strong>Examples</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Critical decision</td>
<td>
<ul>
<li>
<p>How does combining uncertainty, high-stakes, and time pressure influence decisions?</p>
</li>
<li>
<p>How do decision makers evaluate alternatives?</p>
</li>
<li>
<p>What makes work hard?</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Sense making</td>
<td>
<ul>
<li>
<p>How are anomalies recognized?</p>
</li>
<li>
<p>How does troubleshooting work?</p>
</li>
<li>
<p>How do experts keep track of evolving situations?</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Coordination across multiple agents</td>
<td>
<ul>
<li>
<p>How does cooperation happen?</p>
</li>
<li>
<p>How do people and machines interact?</p>
</li>
<li>
<p>How are the costs of coordination managed?</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Resilience</td>
<td>
<ul>
<li>
<p>What is needed for adaptation to novel situations?</p>
</li>
<li>
<p>What trade-offs are available?</p>
</li>
<li>
<p>What degrees of freedom are worth sustaining?</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>

Although there are general results associated with each theme, these comprise mostly a guide for the further examination of specific work areas. Each work domain is different in ways that matter. An approach that is useful in one domain might be useful in another but will always need careful tailoring to the specifics of the new domain if it is to be helpful. Simply mimicking across domains seldom produces the desired result.

Instead, the research is useful in framing explorations of a new domain and interpreting the results of empirical studies in that domain. The situation is somewhat analogous to the way that “patterns” are useful in software. Patterns are not solutions but frames that allow solutions to be developed.<a id="ref-idm45637749635752"></a>

<a id="ref-observations_on_sre_cognitive_work_around"></a>

## Observations on SRE Cognitive Work Around Incidents

<a id="ref-ch28.html6"></a><a id="ref-ch28.html7"></a>Incidents are complex system failures (Cook, 1998; Cook, 2010). They result from the combination of multiple, individually innocuous flaws, each individually incapable of producing an overt failure but, in combination, sufficient to do so. But the theory of complex system failure is too narrow to encompass SRE work, which includes managing the descent into failure, the repair and reassembly of a (sometimes partly) functional system, channeling the immediate aftermath response to limit collateral damage, and constructing meaningful, useful descriptions of what has just happened.

<a id="ref-every_incident_could_have_been_worse"></a>

### Every Incident Could Have Been Worse

<a id="ref-idm45637749631304"></a><a id="ref-idm45637749629672"></a>Even when an incident seems to have begun abruptly, a review of its evolution will show many forks. Even when the outcome is terrible, a cursory review will show it might have been worse. Even if they cannot forestall a breakdown, from their vantage point inside the center of the cyclone, SREs might have opportunities to shift the trajectory of the failure so as to preserve useful elements or cushion the blow.

Especially for cascading failures, where component failures multiply to expand the area of damage, it is sometimes possible to, for example, disconnect portions of the distributed system to avoid extending the failure. Simply warning those (people and machines) using the system that it is failing can give those agents time to achieve safe shutdown in anticipation of a loss of service.

Guiding a failing system toward a less painful outcome depends on the expertise of SREs and also on the design and implementation of the technology. These events often happen quickly and the window of opportunity might be small, putting additional pressure on those trying to limit the damage.

Only the most public, high-profile incidents are reviewed in sufficient depth to reveal how the intra-incident choices made things better or worse. Two historical examples are relevant, both involving the nuclear power industry.

> <a id="ref-tmi"></a>
>
> ### TMI
>
> <a id="ref-idm45637749621240"></a>During the accident at Three Mile Island, the operators became concerned that the extra cooling water flowing into the reactor would fill the pressurizer and cause the reactor to “go solid”—a catastrophic condition that would result in loss of control. This led them to reduce the water flow, which exposed the reactor core and stopped cooling it, resulting in a meltdown of the core.

> <a id="ref-fukushima"></a>
>
> ### Fukushima
>
> <a id="ref-idm45637749627496"></a>Reactor cooling water is highly purified to prevent corrosion of the reactor piping and parts. During the accident at Fukushima, the power failure stopped cooling water flow over the reactors. An option available to the operators was to pump unpurified water into the reactor, making the reactor forever unusable but avoiding core damage. Operators for one reactor took this option early, bring the reactor to a safe shutdown. Operators of another reactor continued efforts to restart the pure water cooling but were unsuccessful. That reactor core melted, resulting in a major leak of radiation to the environment.

<a id="ref-sacrifice_decisions_take_place_under_unce"></a>

### Sacrifice Decisions Take Place Under Uncertainty

<a id="ref-idm45637749618472"></a><a id="ref-idm45637749616808"></a><a id="ref-idm45637749613928"></a>Rarely do incidents arise with clear-cut boundaries, obvious solution pathways, and predictable repair times. In most cases—and in <em>all interesting</em> cases!—the primary feature of an incident is uncertainty. The normal operating system is complex; the breaking or broken one is doubly so. Systemic complexity and uncertainty are closely linked; as complexity increases, uncertainty increases.

SREs frequently face situations in which there are only bad alternatives. Losses have already been sustained, more losses are accumulating, and cascade to enormous or even catastrophic loss is a real possibility. Although there might be temporizing measures that can reduce or defer consequences (“let’s spin up another instance and see if that helps”), it’s common to confront rather stark, painful sacrifice choices.

A sacrifice decision occurs when the decision is made to accept one loss in order to avoid another, more significant one. Typically, sacrifice decisions accept a well-defined loss in order to reduce the possibility of a more severe loss. In almost all cases, the loss that is accepted is better characterized than the loss that is being avoided (Woods, 2006).

Post-incident reviews are good for clarifying sacrifice decisions, but not as good at capturing the uncertainties, pressures, and conflicting data that commonly swirl around such decisions. Ironically, when a sacrifice decision is successful—that is, the bigger, more threatening loss is avoided—there is a strong tendency to be critical of the sacrifice decision. After it is avoided, the bigger loss seems less likely and the decision to accept the sacrifice seems ill-considered. Symmetrically, after a catastrophic failure, the inability to perceive an available sacrifice decision or unwillingness to make it can evoke similar criticism. Let’s take a look at two more examples that demonstrate choosing the sacrifice.

> <a id="ref-new_york_stock_exchange_outage"></a>
>
> ### New York Stock Exchange Outage
>
> <a id="ref-idm45637749609752"></a>On July 8, 2015, the New York Stock Exchange (NYSE) stopped trading for three hours because automated stock quotation processes failed. Although most of the automated exchange was working at the time of the shutdown, NYSE management decided to halt all trading. “It’s not a good day, and I don’t feel good for our customers who are having to deal with the fallout,” NYSE President <a id="ref-idm45637749608904"></a>Thomas Farley said, according to Reuters. NYSE later paid a penalty of &#36;14 million to the Securities and Exchange Commission for this and “similar computer-related problems.”

> <a id="ref-knight_capital_collapse"></a>
>
> ### Knight Capital Collapse
>
> <a id="ref-idm45637749611352"></a>On August 1, 2012, the trading firm Knight Capital lost &#36;440 million when newly installed software interacted with testing code already in the system. Initial sudden losses were recognized and concern was raised about the system, but it was allowed to continue running until it had accumulated crippling losses. The company was sold a few weeks later, effectively going out of business.

<a id="ref-repairs_to_functional_systems"></a>

### Repairs to Functional Systems

<a id="ref-idm45637749596632"></a><a id="ref-idm45637749601480"></a>SRE work in failed and failing systems produces a narrow but deep understanding of how the sources of the failure are related. This understanding is especially important as plans to repair the system are developed. Broken but still-functional systems have properties different than the “nominally working” system. New vulnerabilities and dependencies arise, often with implications for approaches to repair.

The complicated problem of rollback illustrates this clearly. Large, highly regulated systems with tight change controls (e.g., financial processors) often implement a group of changes together. When one of these changes breaks some part of the system, there are sometimes debates about the wisdom of reverting that change package. Because the entire change package was subjected to testing, the consequence of reverting a single change puts the system in an untested state. Some organizations require that any rollback include all the changes in the package. What if some changes in a package are urgently needed? More discussion and debate.

Untangling the skein of changes and effects in large systems can be challenging, especially when an incident has just demonstrated how flawed and incomplete understandings of the system are. We have observed quite vigorous discussions about how the system works \[!\] and about how to proceed with repairs.

Because these issues can have important and even existential consequences, SREs rarely decide them alone. Unlike the situations described in the sections [“Every Incident Could Have Been Worse”](#ref-every_incident_could_have_been_worse) and [“Sacrifice Decisions Take Place Under Uncertainty”](#ref-sacrifice_decisions_take_place_under_unce) earlier in the chapter, repairs have a distinctly lower tempo and broader engagement of stakeholders. SREs are often called upon to examine proposed repair schemes, to critique them, and to explain the workings of the system to stakeholders with authority but who lack the deep technical knowledge of SREs.

We note that the concept of <em>rollback</em> is becoming difficult to sustain. As distributed systems include more external services and elaborate patterns of usage, the possibility of reverting to a “known state” becomes less feasible. Modern distributed system design emphasizes the need to build systems that do not depend on maintaining state. The result is that we now have systems that lack unique state. In such a world, reverting a software change can make the system take on a more familiar appearance, but it might not restore the world to the way it once was.

<a id="ref-special_knowledge_about_complex_systems"></a>

### Special Knowledge About Complex Systems

<a id="ref-idm45637749579448"></a><a id="ref-idm45637749586440"></a><a id="ref-idm45637749581272"></a>The situation facing SREs is seldom simple. The fault-tolerance mechanisms built into the design of distributed systems and related automation handle most problems that arise. Because of this, incidents represent situations that fall outside of the “most problems” boundary. Reasoning about cause and effect here is often challenging.

For example, simply observing that a process is failing does not necessarily mean that fixing that process will resolve the incident. Processes might simply be unable to handle the extreme conditions produced by the failure of other processes. In other cases, actions intended to mitigate or break further propagation of issues can return with results that do more to shed new light on the issues than containing them as intended. Terms like “back pressure”<sup><a id="ref-ch28fn2-marker"></a>[2](#ref-ch28fn2)</sup> strongly suggest that SREs have special, conditional knowledge about system behaviors.

<a id="ref-managing_the_costs_of_coordination"></a>

### Managing the Costs of Coordination

<a id="ref-idm45637749573944"></a><a id="ref-idm45637749592408"></a><a id="ref-idm45637749585176"></a>SREs seldom work alone. Operating and supporting large distributed systems involves many people and activities that have diverse and shifting connections. The course of an incident might engage a handful or hundreds of people acting as information contributors, troubleshooters, consequence limiters, and liaisons (internally, with customers, with regulators, etc.). Garnering and directing resources, coordinating them, tracking the progression of the incident, and coping with the consequences—often while the genesis and further progression of the event remain uncertain—are themselves demanding tasks. Many organizations have sought to “manage” the dense, noisy, intra-incident situation with varying degrees of success.

Two popular methods of managing the costs of coordination are the use of classification schemes to parcel out resources and the assignment of formal roles for personnel during the incident.

<a id="ref-classification_schemes"></a>

#### Classification schemes

<a id="ref-idm45637749570104"></a><a id="ref-idm45637749568664"></a>Many incidents have only minor impact on customers or business process. Fewer incidents have major impact. Addressing incidents can be expensive and disruptive. By classifying incidents, organizations seek to manage resource consumption: more important incidents get more resources, while less important ones get fewer. It is sometimes quite difficult, however, to understand the significance of an incident in progress. Severe incidents might initially manifest as mild disturbances. Cascades can propel a minor event into a major one. Ordinal scales (e.g., a 1 to 5 severity scale) are difficult to apply, especially early in the event evolution when resources are being gathered and assigned. A classification scheme based on immediate customer impact might not reflect the importance or difficulty posed by an event.

<a id="ref-formal_role_assignments"></a>

#### Formal role assignments

<a id="ref-idm45637749564872"></a><a id="ref-idm45637749562616"></a>Some organizations now use formal assignment of intra-incident roles. Examples are “incident commander,” “communications manager,” and so on. These expedients are intended to delineate authority and responsibility within the group addressing an incident and to allow for smooth coordination across the resources being brought to bear. We have seen this approach work well and also not so well. Experienced groups work well while inexperienced ones struggle, and we note that the success of leaders depends critically on the composition of the work group. One important function of the leader is to be accountable for critical decisions that have operational consequences.

These methods of managing the costs of coordination have appeared because incident management is challenging. Very little research has been done to validate their use. The actual effects of these methods is an area ripe for study.

<a id="ref-sres_are_cognitive_agents_working_in_a_jo"></a>

### SREs Are Cognitive Agents Working in a Joint Cognitive System

<a id="ref-idm45637749548104"></a><a id="ref-idm45637749549128"></a><a id="ref-idm45637749559304"></a>SREs’ work is never accomplished without interaction with other people and machines. All these actors—human and machine—function as <em>cognitive agents</em>. It is impossible to adequately describe one actor’s work in isolation. Their interactions are based on each other’s capability, intention, and understanding of the situation. They coordinate, cooperate, and reason about others intentions. Together they form a <em>joint cognitive system</em> (JCS) (Hollnagel and Woods, 2006).

Much of SRE work during incidents requires reasoning about automation. What is the automation doing? What will it do next? How does it understand the situation? What will happen if we tell it to do <em>this</em> or <em>that</em>? Typically, automation is strong, silent, and hard to direct (Woods, 1997). Efforts to make automation a more useful cognitive “team player” have focused mainly on safety critical systems, such as airplane cockpits (e.g., Billings, 1996) or medical devices (e.g., Nemeth et al., 2005). The growing importance of internet-facing business systems has raised the stakes around automation in this realm.

SRE stories are filled with examples of automation-related troubles. Anyone who has deployed to production when they meant to deploy to test will have experienced this firsthand! Ironically, people are so used both to balky, awkward automation and to making up for it that they regard it as normal.<sup><a id="ref-ch28fn3-marker"></a>[3](#ref-ch28fn3)</sup>

When automation is a poor team player, human cognitive agents must make up the deficiency by doing extra cognitive work. When this work is required at already busy times, the automation is “clumsy” (Cook et al., 1991). A lot of automation presently deployed for use during incidents has this quality.

Although we know how to make automation a team player (Klein et al., 2004), the effort required and the rapid change of technology make it difficult to accomplish for all but the most critical systems. It is clear, however, that the improving overall performance of a JCS depends on making all the cognitive agents better team players (Klein et al., 2004).<a id="ref-idm45637749545608"></a><a id="ref-idm45637749553192"></a>

<a id="ref-calibration_problem"></a>

## The Calibration Problem

<a id="ref-ch28.html8"></a><a id="ref-ch28.html9"></a><a id="ref-ch28.html10"></a>SRE work depends on knowledge of how things work, how they don’t work, what interventions are available, and the consequences (likely and possible) of these interventions. This will include general knowledge (e.g., about a particular operating system feature), specific knowledge (e.g., how this particular system’s Redis is configured), and quite diverse knowledge (e.g., the code “freeze” scheduled for tomorrow will encourage people to deploy in advance and so today might be more challenging than usual).

How do people know whether this knowledge is current or stale? What triggers a reassessment? In a fast-changing, complex world, no person can have a complete and detailed understanding. How can someone know that their current view is adequate for the immediate work they’re performing? What investments in improving that view are worthwhile?

<a id="ref-mental_models"></a>

### Mental Models

<a id="ref-idm45637749537240"></a><a id="ref-idm45637749532664"></a>Researchers often use the term <em>mental model</em> to describe the collected knowledge about how a system works (Gentner and Stevens, 1983; for a discussion, see Cook, 2018). Although general knowledge can age gracefully, rapid change ensures more specific knowledge will quickly become stale. Engineers know this and update their mental models. They compare their understanding of how components, subsystems, networks, and applications connect and interact, and so on, with evidence from a multitude of sources.

But this raises an important problem: how do engineers know when their mental models are stale <em>in ways that matter</em>? Modern systems change continuously. New code is deployed, new users stress the system in new ways, outside services stop working as expected, subtle factors combine to generate new interactions. It is impossible for any individual to keep up with all these changes—indeed, the agile paradigm reflects this. Given that so much change is happening and so much of it is taking place out of view, when should an engineer decide to spend time and effort to update their mental model and how should an engineer decide where to focus that attention? This is <em>the calibration problem</em>.

<a id="ref-idm45637749523176"></a>Woods’ Theorem states: “As the complexity of a system increases, the accuracy of any single agent’s own model of that system decreases rapidly.” No amount of effort will be sufficient to make a mental model accurate and precise for the whole system. Even a partial system model that is “good enough” at one moment becomes stale as the system changes. The best that an individual can do is to attempt to maintain a mental model that is <em>sufficiently</em> accurate and <em>sufficiently</em> precise for the needs of the moment.

Each person has a unique mental model, often quite different from the models of others. This is both an asset and a problem. It is an asset because the many different mental models present in an organization provide coverage of more aspects of the system than a single model could possibly give. It is a problem because the models are likely, where they overlap, to be incongruent. It is quite possible for individual mental models to disagree, which, in turn, creates a need to identify and resolve discrepancies across mental models.

This situation is shown schematically in [Figure 28-1](#ref-schematic_drawing_of_a_system_including_e) (see Woods 2018, section 2.3). Significantly, all the interaction with computing technology takes place through display artifacts. Together these create a “line of representation” that provides access and shows images of that technology. We cannot directly perceive the technology itself—the computers, programs, APIs, networks, and so on. Instead, the technology is represented by text and images displayed on screens. People take action on the underlying technology using keyboards, mice, and so forth and assess their impact via the representations. They interpret the responses via their mental models, inferring the composition and function of the underlying technology from these interactions.

Broadly, people work “above the line” of representation, while the technology that they work on is “below the line.”

<a id="ref-schematic_drawing_of_a_system_including_e"></a>

![Schematic drawing of a system including elements above and below the line of representation. (© 2016 by Richard Cook, used by permission)](assets/ssre_2801.png)

<em>Figure 28-1. Schematic drawing of a system including elements above and below the line of representation. (copyright © 2016 by Richard Cook, used by permission)</em>

<a id="ref-incidents_trigger_individual_recalibratio"></a>

### Incidents Trigger Individual Recalibration

<a id="ref-idm45637749529720"></a><a id="ref-idm45637749529016"></a>An incident begins when an individual encounters anomalous behavior and begins exploring its sources and consequences. Incidents are first and foremost <em>anomalies</em>. The difference between what is expected and what is observed is the driver for what happens next. This difference is a signal that the observer’s mental model is out of calibration with <em>this part</em> of the system. That mental model can be either coarse or highly precise, but the anomaly is evidence that it is not accurate.

Incident response is, in a large sense, a process of recalibrating the observer’s mental model for <em>this part</em> of the system. Searching for a “cause” of the anomaly is driven by the mental model and serves to update it. Note particularly the emphasis on <em>this part</em> of the system. Complexity and change will foil any attempt at broad mental model updating. An observer’s recalibration of their mental model is bounded by the incident and focused by the process of inquiry.

We hypothesize that experts have fine-grained, accurate mental models of specific parts of the system that they understand are critical or likely to fail. They can exploit these mental models to solve problems quickly and, in solving them, update their mental models in ways that are likely to serve their future needs. Even though novices and less expert practitioners begin with coarser, less accurate mental models, the experience of an incident can allow them to enhance their mental models of <em>this part</em> of the system.

Incidents also serve as platforms for developing expertise. Significant incident responses are rarely carried out by solo practitioners. Involvement of novices in incident response appears to promote development of expertise. Observing exploration of the anomaly provides novices with opportunities to refine their mental models in tandem with the expert. Incident handling has sharp focus and takes on the complexity of the real world in ways that are seldom matched by more formal training activities.

<a id="ref-incidents_are_opportunities_for_collectiv"></a>

### Incidents Are Opportunities for Collective Recalibration

<a id="ref-idm45637749499048"></a><a id="ref-idm45637749509128"></a><a id="ref-idm45637749505896"></a>The problem facing the individual practitioner has a parallel in the larger organization: <em>how can an organization know when its collective understanding of a complex system needs updating?</em> Given the limited resources available, how should an organization devote time and effort to maintaining people’s appreciation for the way that the system really works, what its vulnerabilities are, and what to expect in the future?

We can use incidents to focus attention here as well. Incidents are messages from the underlying system about where trouble lies. Examining these events more broadly can provide useful insights into how the system really works, allowing the individuals involved to update their mental models. Incidents point to parts of the system where trouble has occurred. They are the most relevant indicators of what part of the system is <em>this part</em>.

The idea that incidents might be broadly useful to the organization is not new. Accident research has long emphasized the value of incidents as pointers (cf. Woods et al., 2010) and quality theory encourages the use of incidents and windows into processes and problems (cf. Deming, 1982). The use of postmortems (Allspaw, 2012) can provide insights into systems and their operations that would not be otherwise available.

The key idea here is that complexity and change make broad, generic efforts at “understanding” existing systems relatively inefficient. In contrast, incidents point to specific places where mental models of the system are in need of recalibration. Incidents are timely, relevant information about where effort and attention should go.

We acknowledge that this view is diametrically opposed to the approaches most often used to manage incidents. In many organizations, incidents are collected, reduced to a database entry, and quickly forgotten. Management “by the numbers” demands swift resolution of incidents and rewards their reduction to a set of categories. This has the effect of ignoring (or at least diminishing) the value of incidents as starting points for deeper and more thorough investigation. It is ironic that such expensively purchased data is so quickly discarded.<a id="ref-idm45637749502328"></a><a id="ref-idm45637749503192"></a><a id="ref-idm45637749494904"></a>

<a id="ref-what_are_the_implications_of_all_thisques"></a>

## What Are the Implications of All This?

Incidents are remarkably frequent. For many systems the organizationally acknowledged incident rate is one or two <em>per day</em>. We know of some places where the rate is much higher. In many firms, coping with incidents is a constant struggle that consumes resources and attention. It is clear that this will continue and that, as the complexity and significance of systems increase, the consequences of incidents are likely to increase. Because the systems and environment are continuously changing, the loci, character, and impact of incidents will change. However, it’s equally true that incidents are valuable sources of information that can—under the right conditions and with effort—be harvested.

<a id="ref-incidents_will_continue"></a>

### Incidents Will Continue

<a id="ref-idm45637749479752"></a><a id="ref-idm45637749492856"></a>This situation is not going to get better. Instead it is likely that the problem will become even more difficult. The stakes for system operations are rising as more business functions are embedded into systems and daily business operations become more dependent on them. The complexity of these systems continues to grow. Attempts to tame this complexity have sometimes shifted the locus of human operator attention but have not and will not eliminate the need for operators to make sense of what is happening.

As in other industries, technological progress appears to simultaneously reduce the number of major incidents while also <em>increasing</em> their consequences. The result is that major events occur less frequently but, when they do happen, have greater effects than in the past. The connectedness and responsiveness of modern systems makes disturbance propagation faster and more widespread than in the past.

We note that much of the industry dialog around development of large systems implicitly assumes that future systems will be, practically speaking, “incident free.” This is a dangerous technofantasy, an <em>idée fixe</em>. The history of systems of all sorts, and especially that of information technology, does not support this idea. Incidents will continue to occur, to threaten, and to demand attention. Failure to build systems—technical and organizational—with features suitable to incident management is malpractice.

<a id="ref-incidents_will_impose_costs"></a>

### Incidents Will Impose Costs

<a id="ref-ch28.html11"></a><a id="ref-ch28.html12"></a>The cost of incidents is difficult to measure but certainly may be large. Back-of-the-envelope calculations suggest that a day’s outage for a major airline can generate losses in excess of &#36;200 million. It is practically impossible to calculate cost of existential events such as the Knight Capital collapse in 2012.

The direct costs of incidents include their immediate effects on revenue, costs of response, and so on. [Table 28-3](#ref-some_direct_costs_of_incidents) lists some of these.

<table id="ref-some_direct_costs_of_incidents">
<caption><span>Table 28-3. </span>Some direct costs of incidents</caption>
<thead>
<tr>
<th>Incident</th>
<th>Costs</th>
</tr>
</thead>
<tbody>
<tr>
<td>Downtime</td>
<td>
<ul>
<li>
<p>Revenue loss</p>
</li>
<li>
<p>Service penalty payments</p>
</li>
<li>
<p>Restoration effort</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Response</td>
<td>
<ul>
<li>
<p>Staff salary for incident response</p>
</li>
<li>
<p>Opportunity cost of diverting staff attention to incidents</p>
</li>
<li>
<p>Cost of implementing post-incident action items</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Organizational overhead</td>
<td>
<ul>
<li>
<p>Maintaining incident tracking systems</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Regulatory</td>
<td>
<ul>
<li>
<p>Compliance reporting</p>
</li>
<li>
<p>Financial penalties</p>
</li>
<li>
<p>Regulatory interference in dev/ops</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>

Although these costs are certainly significant, the indirect costs of incidents are equally disturbing. [Table 28-4](#ref-some_indirect_costs_of_incidents) shows some of these costs. Reputational injury, distraction, brittleness, and what we call “developmental drag” are not easily quantified. Even so, these indirect costs of incidents have the potential to be crippling. Again, there is an ironic quality here: the importance of the existing code base to successful operations is so great that modifications are shunned for fear of damaging that base. Any incident arising from or related to that code base reinforces that fear. Over time, that base becomes brittle and the number of people left in the organization willing to tackle it decreases.

<table id="ref-some_indirect_costs_of_incidents">
<caption><span>Table 28-4. </span>Some indirect costs of incidents</caption>
<thead>
<tr>
<th>Incident</th>
<th>Costs</th>
</tr>
</thead>
<tbody>
<tr>
<td>Reputation injury</td>
<td>
<ul>
<li>
<p>Customers lose confidence in the product and firm</p>
</li>
<li>
<p>Other products and firms gain competitive advantage</p>
</li>
<li>
<p>Downward pressure on pricing</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Organizational distraction</td>
<td>
<ul>
<li>
<p>Management takes more active role in addressing problems and “handling” events</p>
</li>
<li>
<p>Incidents feed into (and can shape) internal political agendas</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Increasing brittleness</td>
<td>
<ul>
<li>
<p>Fear of triggering hidden vulnerabilities or introducing new ones creates reluctance to repair/migrate/refactor legacy code or infrastructure</p>
</li>
</ul>
</td>
</tr>
<tr>
<td>Developmental drag</td>
<td>
<ul>
<li>
<p>More uncertainty about cost of adapting to new situations</p>
</li>
<li>
<p>Efforts to control change to prevent failures (CABs, code freezes, etc.) undermine agility</p>
</li>
<li>
<p>Technical staff lose confidence in management, develop covert work practices, or leave the firm</p>
</li>
</ul>
</td>
</tr>
</tbody>
</table>

Of particular importance is the developmental drag that results from organizations seeking to manage vulnerability. Change “review” or “advisory” boards are an organizational reflection of the desire to avoid future failures. Although this mechanism might indeed forestall some ill-conceived changes, the burden it imposes can be great. Such boards consume valuable resources, generate delays in addressing problems, lead to release clumping, and can even produce covert work systems (Hirschhorn, 1998; p. 61).

Even though these costs are real, they are difficult to quantify and can escape from management view.

From a management perspective, incidents are best regarded as unplanned investments in system performance. The challenge to managers is to find ways to extract the greatest return on investment (ROI) from incidents.<a id="ref-idm45637749432264"></a><a id="ref-idm45637749423112"></a>

<a id="ref-incident_patterns_will_change"></a>

### Incident Patterns Will Change

<a id="ref-idm45637749428088"></a><a id="ref-idm45637749426792"></a>The complexity of systems and diversity of the surrounding environment continue to increase. New connections will be made and old ones will be severed. The pattern of incidents will necessarily change, as well; like the financial disclaimer says: “Past performance is no guarantee of future results.”

Although much is invested in incident tracking systems, there is little evidence that these methods predict the locus or nature of future failures. For larger systems the associated administrative bureaucracy produces little of value. Instead, it appears to function largely as a kind of sea anchor—a drag from behind that the captain hopes will keep the organizational bow pointed in a safe direction.

<a id="ref-incidents_point_to_specific_calibration_p"></a>

### Incidents Point to Specific Calibration Problems and Locations

The calibration problem (see [“The Calibration Problem”](#ref-calibration_problem)) is a fundamental challenge. Successfully troubleshooting, repairing, and modifying a system requires an accurate model of that system. Complexity and change ensure that any system model will become stale. No single agent (human or machine) can maintain an accurate model of such a system. Instead, the need to troubleshoot, repair, and modify a system demands continuous effort to improve the accuracy of the agent’s model.

But the sheer scale of modern systems makes any generic effort at maintaining calibration an exercise in futility. No one can possibly read and digest all of the code, all of the manuals, all of the protocols that comprise a modern system. Instead, we need to focus the limited resources available for recalibration on what is most relevant.

Incidents are salient guides to where recalibration is needed. Incidents are the <em>only</em> unambiguous information available about a lack of calibration. They are pointers (albeit <em>untyped</em> pointers) to areas of the system where recalibration is needed (Cook, 2017). Incidents are messages sent from the underlying system about our miscalibration. They are the most efficient means of knowing where to direct efforts at restoring calibration.

<a id="ref-what_should_happen_nextquestion_mark"></a>

## What Should Happen Next?

<a id="ref-ch28.html13"></a>Harvesting the value of incidents is not easy, but it is possible. Some promising approaches to gleaning and sharing insights from incidents have been identified. Much of the value of incidents comes from comparison and contrast across incidents. The many difficulties of incident management and post-incident reconstruction and analysis are ripe for innovative approaches. The value of incidents as <em>efficient</em> pointers to the need for calibration strongly suggests that learning how to learn from incidents will be crucial to developing the adaptive capacity to weather new forms of challenge and to grasp new opportunities.

<a id="ref-build_a_corpus_of_cases"></a>

### Build a Corpus of Cases

<a id="ref-idm45637749410040"></a>Through efforts such as the SNAFU Catcher consortium, there is a clear need to identify and build a corpus of cases from modern software organizations. We have experience in doing this in other domains, such as healthcare (e.g., Cook, Woods, MacDonald, 1991). Although it requires effort and expertise, it’s the basis for exploring the settings and challenges of software service worlds.

There are, of course, many existing case collections. Indeed, every enterprise has large datasets recording many incidents that have occurred. But these collections are mostly mute about the human performance, problem representations, and cognitive processes that took place. The descriptions are, in terms of [Figure 28-1](#ref-schematic_drawing_of_a_system_including_e), about “below the line.” The corpus of cases that is needed now explicitly and in detail characterize “above the line” processes.

A corpus of cases will allow us to see how different types of “incidents” unfold and are managed from multiple perspectives, and allow for asking questions that probe for the similarities and differences between events, organizations, type of business, and so on. Examples of questions include the following:

- How does the flow of attention move and/or migrate as an incident evolves?
- How do different teams of responders describe their vantage point and understand one another?
- What do people <em>actually do</em> during the response to incidents and anomalies that they don’t make explicit? What tricks or shortcuts do they use that others aren’t aware of? What tools are useful? Which ones are distracting?
- What influence does time and consequence pressure have on the management of a given incident? How do structured responses (e.g., incident handling training, assigning authority to specific individuals) work in practice?
- How do teams perceive what parts of their application or systems are “risky” to touch? How did this view arise? How accurate is it?

A corpus of cases does not provide answers. Instead, it helps identify lines of inquiry likely to prove useful.

<a id="ref-focus_on_making_automation_a_team_player"></a>

### Focus on Making Automation a Team Player in SRE Work

<a id="ref-idm45637749398168"></a><a id="ref-idm45637749394856"></a>The SRE work world is a <a id="ref-idm45637749393400"></a>JCS, which is composed of cognitive agents, mostly people but, increasingly, automation as well. Making automation a team player in a JCS is challenging (Klein G. et al., 2004).

There is already a lot of automation in systems, and SREs (and others) make sense of system behaviors by reasoning about how it works and fails. Load balancers, failovers, rate limiters, alerters, and a host of other automatic processes are essential to making systems work. Some incidents are simply unexpected interactions of these processes. Such incidents can be difficult to understand, especially when the individual processes are “doing” their jobs correctly.

More recently a new layer has appeared: automation intended to keep track of and direct the automation. When difficulty managing automation spurs the development of new automation, systems become even more difficult for SREs to understand and direct. The situation has an analog in medicine: the widespread use of antibiotics in hospitals promoted development of resistant microorganisms that produce <em>nosocomial</em>—that is, “hospital acquired”—infections that, in turn, led to development of even more potent antibiotics. <a id="ref-idm45637749384840"></a>The term <em>nosocomial automation</em> is sometimes used to describe automation intended to handle the problems caused by automation (Woods and Cook, 1991).

Ironically, although intended to relieve SREs of work, automation adds to systems’ complexity and can easily make that work even more difficult (Cook and Woods, 1996). This is likely to become an even more challenging issue for SREs as layers of automation (e.g., artificial intelligence) are added to the operational elements of our systems. The need for team play has never been more acute.

<a id="ref-address_the_calibration_problem"></a>

### Address the Calibration Problem

<a id="ref-idm45637749390152"></a><a id="ref-idm45637749380760"></a>Software engineering teams (SREs as well as others) continually build and calibrate their models of how systems are connected and behave. The need to keep these models up to date extends across the entire organization and is especially acute for SREs. The calibration problem is critical to enterprise success. Support for SRE calibration would promote learning about narrow technical details and also broader relationships that nourish and constrain work above the line.

Concentrating on SRE calibration alone is unlikely to produce enterprise success. SRE work takes place inside the framework of the enterprise and depends on resources, guidance, and goals the SRE workforce does not control. The problems confronting SREs are intimately connected to development, infrastructure, marketing, and customer support activities.

We have argued that incidents point to where calibration is needed. This need is not, however, restricted to the SRE workforce. Incidents are the most relevant empirical data about how the system works, what it is capable of, and what is likely in the future. As technical systems become more complex, the need for calibration becomes more acute. Experience with incidents and their meanings needs to be shared across the organization. Building environments that support the development of coherent, relevant descriptions of incidents and their meanings is essential if the “above the line” part of the system is to make progress on the “below the line” part.

Especially when an incident has significant bottom-line consequences, extracting meaning from it is likely to take place in a charged and even acrimonious atmosphere. Efforts to “spin” interpretations of the event become attractive, especially in highly bureaucratic organizations. Internal political strife can lead actors to shape incident stories to their purposes. In such settings, the need for solid, carefully conducted and presented incident investigations takes on even greater organizational significance.

There are opportunities for significant improvements in understanding how people work at the sharp end of practice and how to better support that work, both technically and organizationally. Our studies indicate that the industry is more attuned to the need for calibration than in the past and that experiments that combine organizational and technical components are underway in many firms. The presence of these experiments is encouraging. Capitalizing on these experiments to achieve velocity is hobbled by difficulties in sharing results, the “spin” that seems to follow every effort, and the paucity of tools for extracting the lessons learned from them. More efforts like the SNAFU Catchers consortium will be welcome.

This chapter was not intended to slay any particular dragons that the SRE world faces; it only sketches them and points to where they sleep.<a id="ref-idm45637749367624"></a>

<a id="ref-what_can_you_doquestion_mark"></a>

## What Can You Do?

<a id="ref-idm45637749364792"></a>“Incident” is a neutral-sounding word that suggests detachment and a dispassionate analytical stance. But a real “incident” is often accompanied by strong emotion and its aftermath can be devastating for individuals, organizations, or whole firms. As companies become more dependent on technology for their success, disruptions of that technology pose ever-greater threats. Meeting this challenge requires the capacity to not just survive incidents but to exploit them as resources. Doing this requires some practice, some resources, some management buy-in, and some courage, but it is well within the reach of most organizations.

To start, here are four suggested activities that, experience shows, are likely to provide the early successes that will encourage further work:

**Build your own internal resources to do incident analysis**

Expand on the current SRE practice around postmortems to develop this deeper practice of inquiry about cognitive performance. Recognize those who do this work as resources and encourage them to engage with others outside the organization.

**Select a few incidents for closer and deeper analysis**

Even a few incidents examined closely can provide great value. Close examination and deep analysis is often easier with medium-value incidents; high-value incidents evoke managerial and regulatory attention that can make exploratory study difficult or even hazardous. <em>Start small</em>. Demonstrate what a more thorough analysis looks like and what insights you can generate by it. Cases that contain elements of surprise, uncertainty, or ambiguity are likely to be particularly rewarding. Try to avoid “filing off the rough edges” in order to build a single, coherent account. Instead, emphasize and capture individual perspectives of responders and participants. Look for a forum for discussion with others in the organization and ask the responders to participate in any discussion.

**Build or adjust tooling to capture data streams from incidents**

Many data streams are already available to aid post-incident reconstruction of the intra-incident period. Few of these are well configured for post-incident work. Even a small amount of effort directed toward expanding, collating, and capturing these data streams is likely to be useful. Chat transcripts, video calls, database query logs, and other sources can all be useful if the effort needed to wrangle them into a coherent account is not too large. A bigger challenge is to record actions people took that were <em>not</em> explicit during the event, especially those that turned out to be unhelpful. It can be especially valuable to identify and characterize the (ultimately) useless “trips down the rabbit hole.”

**Make company-wide postmortem sessions regular events**

Incidents are <em>unplanned investments</em>; gaining the full value of these investments should be a business priority. Presentation and discussion of incidents is one way of building a shared mental model of the system and the organization that runs it. Opening post-incident debriefings also emphasizes the organization’s primary commitment to learning.

<a id="ref-conclusion-id00010"></a>

## Conclusion

We’re excited about the possibility of understanding SRE cognitive work. Making cognitive work explicit for this group exposes a great deal of the system, both above and below the line. The continuing stream of incidents reminds us that calibration is important and difficult. The attention and effort being lavished on technical and organizational tools to support SREs during and after incidents is testimony to the aspirations of many who understand this.

We have confidence that the methods and approaches used in other high-consequence and high-tempo domains are applicable in the SRE world. Applying those methods takes time and skill and is not for the faint-hearted! Even so, there appears to be a growing cadre of practitioners and researchers adopting the mantle of cognitive systems engineer, many of them with direct experience in our industry. This bodes well for our collective future.<a id="ref-idm45637749368456"></a><a id="ref-idm45637749378120"></a><a id="ref-idm45637749376808"></a><a id="ref-idm45637749355144"></a><a id="ref-idm45637749353688"></a>

<a id="ref-references"></a>

## References

1. Allspaw, J. (2012). <em>Blameless PostMortems and a Just Culture</em>. (Etsy Code as Craft blog.) [<em>https://codeascraft.com/2012/05/22/blameless-postmortems/</em>](https://codeascraft.com/2012/05/22/blameless-postmortems/), accessed June 18, 2018.
2. Bainbridge, L. (1983). Ironies of Automation. <em>Automatica</em> 19(6): 775–779.
3. Billings, C. E. (1996). <em>Aviation Automation: The Search for a Human-Centered Approach</em>. Boca Raton, FL: CRC Press.
4. Cook, R. I. (2010). How Complex Systems Fail. In Allspaw, J., ed. <em>Web Operations: Keeping the Data On Time.</em> Sebatopol, CA: O’Reilly, 108–116.
5. Cook, R. I. (2017). Medication Reconciliation is a Window into “Ordinary” Work. In Smith, P. J. and Hoffman, R. R., eds., <em>Cognitive Systems Engineering: The Future for a Changing World.</em> Boca Raton, FL: CRC Press, 53–78.
6. Cook, R. I. (2017). <em>Where Complex Systems Fail</em>. (SNAFUcatchers blog.) [<em>https://www.snafucatchers.com/single-post/2017/11/14/void-Incidents-as-Untyped-Pointers</em>](https://www.snafucatchers.com/single-post/2017/11/14/void-Incidents-as-Untyped-Pointers), accessed July 2, 2018.
7. Cook, R. I. (2018). <em>Medication Reconciliation Is a Window into “Ordinary” Work</em>. In Smith, P. J. and Hoffman, R. R., eds. <em>Cognitive Systems Engineering: The Future for a Changing World</em>. Boca Raton, FL: CRC Press, 53–75.
8. Cook, R. I., Woods, D. D., and MacDonald, J. S. (1991). <em>Human Performance in Anesthesia: A Corpus of Cases</em> (Tech. Report CSEL91.003). Columbus, OH: Ohio State University, Cognitive Systems Engineering Laboratory. [<em>https://www.dropbox.com/s/arojonf2q6bcne9/Cook.1991.CorpusOfCases.pdf</em>](https://www.dropbox.com/s/arojonf2q6bcne9/Cook.1991.CorpusOfCases.pdf), accessed May 1, 2018.
9. Cook, R. I., Woods, D. D., McColligan, E., and Howie, M. B. (1991). Cognitive Consequences of Clumsy Automation on High Workload, High Consequence Human Performance. NASA, Lyndon B. Johnson Space Center, <em>Proceedings of the Fourth Annual Workshop on Space Operations Applications and Research</em> (SOAR 90), 543–546, accession number N91-20702. [<em>https://ntrs.nasa.gov/search.jsp?R=19910011398</em>](https://ntrs.nasa.gov/search.jsp?R=19910011398).
10. Cook, R. I. and Woods, D. D. (1996). Implications of Automation Surprises in Aviation for the Future of Total Intravenous Anesthesia (TIVA). <em>Journal of Clinical Anesthesia</em> 8: S29–S37.
11. Deming, W. E. (1982). <em>Out of the Crisis</em>. Cambridge, MA: MIT Press.
12. Gentner, D. and Stevens, A. (1983). <em>Mental Models</em>. Mahwah, NJ: Lawrence Erlbaum Associates.
13. Hirschhorn, L. (1998). <em>Reworking Authority: Leading and Following in the Post-modern Organization</em> (Vol. 12). Cambridge, MA: MIT Press.
14. Hollnagel, E. and Woods, D. D. (2006). <em>Joint Cognitive Systems: Foundations of Cognitive Systems Engineering</em>. Boca Raton, FL: CRC Press. \[ISBN 9780849339332\]
15. Hutchins, E. (1995). <em>Cognition in the Wild</em>. Cambridge, MA: MIT Press.
16. Klein, G., Woods, D. D., Bradshaw, J. M., Hoffman, R. R., and Feltovich, P. J. (2004). Ten Challenges for Making Automation a “Team Player” in Joint Human-Agent Activity. <em>IEEE Intelligent Systems</em> 19(6): 91–95. \[DOI: 10.1109/MIS.2004.74\]
17. Lave, J. and Wenger, E. (1991) <em>Situated Learning: Legitimate Peripheral Participation</em>. Cambridge, UK: University of Cambridge Press.
18. Nemeth, C. P., Cook, R. I., and Woods, D. D. (2004). The Messy Details: Insights from the Study of Technical Work in Healthcare. <em>IEEE Transactions on Systems Man and Cybernetics, Part A: Systems and Humans</em>, <em>34</em>(6), 689–692.
19. Nemeth, C., Nunnally, M., O’Connor, M., Klock, P. A., and Cook, R. (2005). Making Information Technology a Team Player in Safety: The Case of Infusion Devices. In: Henriksen, K., Battles, J. B., Marks, E. S., et al., eds. <em>Advances in Patient Safety: From Research to Implementation (Volume 1: Research Findings)</em>. Rockville, MD: Agency for Healthcare Research and Quality (US). [<em>https://www.ncbi.nlm.nih.gov/books/NBK20467/</em>](https://www.ncbi.nlm.nih.gov/books/NBK20467/).
20. Roth, E. M, DePass, E. P., Scott, R., Truxler, R., Smith, S. F., and Wampler, J. L. (2017). Designing Collaborative Planning Systems: Putting Joint Cognitive Systems Principles into Practice. In Smith, P.J. and Hoffman, R.R., eds., <em>Cognitive Systems Engineering: The Future for a Changing World.</em> Boca Raton, FL: CRC Press: 247–268.
21. Woods, D. D. and Cook, R. I. (1991). Nosocomial Automation: Technology-induced Complexity and Human Performance. <em>Proceedings of the 1991 IEEE International Conference on Systems, Man and Cybernetics,</em> Charlottesville, VA, 13–16 October 1991, Vol 2., 1279–82. [<em>https://ieeexplore.ieee.org/document/169863/</em>](https://ieeexplore.ieee.org/document/169863/).
22. Woods, D. D. (1997). Human-Centered Software Agents: Lessons from Clumsy Automation. In Flanagan, J., Huang, T., Jones, P., and Kasif, S., eds., <em>Human Centered Systems: Information, Interactivity, and Intelligence</em>. Washington, DC: National Science Foundation, 288–293.
23. Woods, D. D. (2006). Essential Characteristics of Resilience. In <em>Resilience Engineering: Concepts and Precepts</em>. Aldershot, UK: Ashgate Publishing, 21–34.
24. Woods, D. D., Dekker, S., Cook, R. I., and Johannsen, L. (2010). <em>Behind Human Error</em>. Boca Raton, FL: CRC Press.
25. Woods, D. D. (2017). <em>STELLA: Report from the SNAFUcatchers Workshop on Coping With Complexity</em>. Columbus, OH: The Ohio State University. [<em>https://snafucatchers.github.io/</em>](https://snafucatchers.github.io/).

<a id="ref-idm45637749351464"></a>

## Contributor Bio

John Allspaw heads Adaptive Capacity Labs and is the former CTO of Etsy. He is the coauthor, with Jessie Robbins, of <em>Web Operations</em> (O’Reilly, 2010) and <em>The Art of Capacity Planning</em> (O’Reilly, 2017).

Richard Cook is a principal at Adaptive Capacity Labs and a research scientist at Ohio State University. His most often cited paper is “How Complex Systems Fail”.

## Notes

<a id="ref-ch28fn1"></a><sup>[1](#ref-ch28fn1-marker)</sup> <em>A note about terms</em>: Use of terms like <em>anomaly</em>, <em>event</em>, <em>incident</em>, and <em>accident</em> tend to evoke strident debates about their exact meanings. They are used inconsistently in tech and elsewhere. Frustration with their variable interpretation has led some to try to give them crisp definitions. Despite these efforts, <em>none of these terms have fixed meanings</em>. The situation is made even more difficult when word choice has significant consequences. For example, some tech firms have formal processes for handling an <em>incident</em> that do not apply to an <em>event</em> or an <em>anomaly</em>. (We have witnessed extensive discussions during event response about whether that event meets the organization’s threshold criteria for an <em>incident</em>! Declaring an <em>incident</em> would bring additional resources to bear, generate auditable documentary trails, and involve substantial future work.) The situation cannot be resolved by fiat. Instead, we need to pay attention to how these terms are used in context and especially to the consequences of the choice of term. In this chapter, we use the term <em>incident</em> as a pointer to a set of activities, bounded in time, that are related to an undesirable system behavior.

<a id="ref-ch28fn2"></a><sup>[2](#ref-ch28fn2-marker)</sup> Originally, the term <a id="ref-idm45637749578168"></a><em>backpressure</em> referred to network traffic faults derived from switch failures. These manifested as growing message queues being accumulated in upstream components. We now use the term more broadly to refer to any disruption of interprocess communication that results in queue growth in the upstream process. Because displays of queue size are ubiquitous, increasing queue size is a conventional signal that a downstream process is failing.

<a id="ref-ch28fn3"></a><sup>[3](#ref-ch28fn3-marker)</sup> The suit joke illustrates this well. A man goes to buy a suit. Trying it on, he notices that the arms are too long. “No problem,” says the salesman, “just bend them at the elbow and hold them out in front of you.” He does but then notices that the jacket is long in back. “Just bend over a bit,” the salesman says. He does but now notices that the right pant leg is too short while the left one is too long. “Just rotate your hips a little,” the salesman says. “There, now you look perfect.” So, the man buys the suit and walks down the street past two old ladies sitting on a bench. “Oh,” says one, “look at that poor man, isn’t it sad that he is so twisted up like that.” “Yes, it is sad” replies the other, “but doesn’t his suit fit well!”
