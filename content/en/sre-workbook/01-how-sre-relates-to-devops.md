{
  "title": "1. How SRE Relates to DevOps",
  "heading": "Chapter 1. How SRE Relates to DevOps",
  "weight": 8,
  "translationKey": "sre-workbook/01-how-sre-relates-to-devops",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch01.html",
  "previous": "00-08-preface",
  "following": "02-00-part-i-foundations"
}

<a id="ref-sre_relates_devops"></a>

<em>class SRE implements interface DevOps</em>

<em>By Niall Richard Murphy,<br> Liz Fong-Jones, and Betsy Beyer,<br> with Todd Underwood, Laura Nolan,<br> and Dave Rensin</em>

Operations, as a discipline, is <em>hard</em>.<sup><a id="ref-idm140087959361648-marker"></a>[1](#ref-idm140087959361648)</sup> Not only is there the generally unsolved question of how to run systems well, but the best practices that <em>have</em> been found to work are highly context-dependent and far from widely adopted.<a id="ref-idm140087959360864"></a> There is also the largely unaddressed question of how to run operations teams well. Detailed analysis of these topics is generally thought to originate with [Operational Research](http://bit.ly/2HeARLw) devoted to improving processes and output in the Allied military during World War II, but in reality, we have been thinking about how to [operate things better for millennia](http://bit.ly/2HcEH7R).

Yet, despite all this effort and thought, reliable production operations remains elusive—particularly in the domains of [information technology](http://bit.ly/2JoeVmi) and [software operability](http://bit.ly/2Lf1hiQ). The enterprise world, for example, often treats operations as a cost center,<sup><a id="ref-idm140087959356768-marker"></a>[2](#ref-idm140087959356768)</sup> which makes meaningful improvements in outcomes difficult if not impossible. The tremendous short-sightedness of this approach is not yet widely understood, but dissatisfaction with it has given rise to a revolution in how to organize what we do in IT.

That revolution stemmed from trying to solve a common set of problems. The newest solutions to these problems are called by two separate names—DevOps and Site Reliability Engineering (SRE). Although we talk about them individually as if they are totally separate reactions to the enterprise mentality just described,<sup><a id="ref-idm140087959365184-marker"></a>[3](#ref-idm140087959365184)</sup> we hope to persuade you that in fact they are much more alike, and practitioners of each have much more in common, than you might assume.<a id="ref-idm140087959351504"></a>

But first, some background on the key tenets of each.

<a id="ref-idm140087959352336"></a>

<a id="sec-1"></a>

## Background on DevOps

DevOps is a loose set of practices, guidelines, and culture designed to break down silos in IT development, operations, networking, and security.<a id="ref-idm140087959349456"></a> Articulated by John Willis, Damon Edwards, and Jez Humble, [CA(L)MS](https://www.atlassian.com/devops)—which stands for Culture, Automation, Lean (as in [Lean management](http://bit.ly/2Hd0nkp); also see [continuous delivery](http://bit.ly/1V7EIyd)), Measurement, and Sharing—is a useful acronym for remembering the key points of DevOps philosophy.<a id="ref-idm140087959343664"></a> Sharing and collaboration are at the forefront of this movement. In a DevOps approach, you improve something (often by automating it), measure the results, and share those results with colleagues so the whole organization can improve. All of the CALMS principles are facilitated by a supportive culture.

DevOps, Agile, and a variety of other business and software reengineering techniques are all examples of a general worldview on how best to do business in the modern world. None of the elements in the DevOps philosophy are easily separable from each other, and this is essentially by design. There are, however, a few key ideas that can be discussed in relative isolation.

<a id="ref-idm140087959338704"></a>

<a id="sec-2"></a>

### No More Silos

The first key idea is <em>no more silos</em>. This is<a id="ref-idm140087959344336"></a> a reaction to a <a id="ref-idm140087959342352"></a>couple ideas:

- The historically popular but now increasingly old-fashioned arrangement of separate operations and development teams
- The fact that extreme [siloization of knowledge](http://bit.ly/2J9m5HG), incentives for purely local optimization, and [lack of collaboration](http://bit.ly/2J80L5D) have in many cases been actively bad for business<sup><a id="ref-idm140087959334080-marker"></a>[4](#ref-idm140087959334080)</sup>

<a id="ref-idm140087959332608"></a>

<a id="sec-3"></a>

### Accidents Are Normal

The second key idea is that accidents are not just a result of the isolated actions of an individual, but rather result from missing<a id="ref-idm140087959331504"></a> safeguards <a id="ref-idm140087959329792"></a>for when things inevitably go wrong.<sup><a id="ref-idm140087959328176-marker"></a>[5](#ref-idm140087959328176)</sup> For example, a bad interface inadvertently encourages the wrong action under pressure; a system misfeature makes failure inevitable if the (unarticulated) wrong circumstances occur; broken monitoring makes it impossible to know if something is wrong, never mind <em>what</em> is wrong.<a id="ref-idm140087959326080"></a> Some more traditionally minded businesses possess the cultural instinct to root out the mistake maker and punish them. But doing so has its own consequences: most obviously, it creates incentives to confuse issues, hide the truth, and blame others, all of which are ultimately unprofitable distractions. Therefore, it is more profitable to focus on speeding recovery than preventing accidents.

<a id="ref-idm140087959324752"></a>

<a id="sec-4"></a>

### Change Should Be Gradual

The third key idea is that [change is best when it is small and frequent](http://bit.ly/2Js80IK). In environments <a id="ref-idm140087959323008"></a>where change committees meet monthly <a id="ref-idm140087959320480"></a>to discuss thoroughly documented plans to make changes to the mainframe configuration, this is a radical idea. However, this is not a new idea. The notion that all changes must be considered by experienced humans and batched for efficient consideration turns out to be more or less the opposite of best practice. Change is risky, true, but the correct response is to split up your changes into smaller subcomponents where possible. Then you build a steady pipeline of low-risk change out of regular output from product, design, and infrastructure changes.<sup><a id="ref-idm140087959319040-marker"></a>[6](#ref-idm140087959319040)</sup> This strategy, coupled with<a id="ref-idm140087959315248"></a> automatic testing of smaller changes and reliable rollback of bad changes, leads to approaches to <a id="ref-idm140087959313728"></a>change management like [continuous integration (CI)](http://bit.ly/2J9meec) and [continuous delivery or deployment (CD)](http://bit.ly/1V7EIyd).

<a id="ref-idm140087959312720"></a>

<a id="sec-5"></a>

### Tooling and Culture Are Interrelated

Tooling is an important component of DevOps, particularly given the emphasis on managing change correctly—today, change management relies on highly specific tools.<a id="ref-idm140087959308272"></a><a id="ref-idm140087959310352"></a><a id="ref-idm140087959307744"></a> Overall, however, proponents of DevOps strongly emphasize organizational culture—rather than tooling—as the key to success in adopting a new way of working. A good culture can work around broken tooling, but the opposite rarely holds true. As the saying goes, [culture eats strategy for breakfast](http://bit.ly/2sokzLC). Like operations, change itself is hard.

<a id="ref-idm140087959306144"></a>

<a id="sec-6"></a>

### Measurement Is Crucial

Finally, measurement is particularly crucial in the overall business context of, for example, breaking down silos and incident resolution.<a id="ref-idm140087959303344"></a><a id="ref-idm140087959304416"></a> In each of these environments, you establish the reality of what’s happening by means of objective measurement, verify that you’re changing the situation as you expect, and create an objective foundation for conversations that different functions agree upon. (This applies in both business <em>and</em> other contexts, such as on-call.)

<a id="ref-idm140087959295632"></a>

<a id="sec-7"></a>

## Background on SRE

Site Reliability Engineering (SRE) is a term (and associated job role) coined by Ben Treynor Sloss, a VP of engineering at Google.<sup><a id="ref-idm140087959296592-marker"></a>[7](#ref-idm140087959296592)</sup> As we can<a id="ref-idm140087959297152"></a> see in the previous section, DevOps is a broad set of principles about whole-lifecycle collaboration between operations and product development. SRE is a job role, a set of practices (described next) we’ve found to work, and some beliefs that animate those practices. If you think of DevOps<a id="ref-idm140087959293952"></a> as a philosophy and an approach to working, you can argue that SRE implements some of the philosophy that DevOps describes, and is somewhat closer to a concrete definition of a job or role than, say, “DevOps engineer.”<sup><a id="ref-idm140087959298096-marker"></a>[8](#ref-idm140087959298096)</sup> So, in a way, <em>class SRE implements interface DevOps</em>.

Unlike the DevOps movement, which originated from collaborations between leaders and practitioners at multiple companies, SRE at Google inherited much of its culture from the surrounding company before the term <em>SRE</em> became widely popularized across the industry. Given that trajectory, the discipline as a whole currently does not foreground cultural change by default quite as much as DevOps. (That doesn’t imply anything about whether cultural change is necessary to do SRE in an arbitrary organization, of course.)

SRE is defined by the following<a id="ref-ix_Sreprin"></a> concrete principles.

<a id="ref-idm140087959284896"></a>

<a id="sec-8"></a>

### Operations Is a Software Problem

The basic tenet of SRE is that doing operations well is a software problem. SRE should therefore use software engineering approaches to solve that problem. This is across a wide field of view, encompassing everything from process and business change to similarly complicated but more traditional software problems, such as rewriting a stack to eliminate single points of failure in business logic.

<a id="ref-idm140087959291920"></a>

<a id="sec-9"></a>

### Manage by Service Level Objectives (SLOs)

SRE does not attempt to give everything 100% availability. As discussed in our first book, [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM), this is the wrong <a id="ref-idm140087959282064"></a>target for<a id="ref-idm140087959280640"></a> a number of reasons. Instead, the product team and the SRE team select an appropriate availability target for the service and its user base, and the service is managed to that SLO.<sup><a id="ref-idm140087959279360-marker"></a>[9](#ref-idm140087959279360)</sup> Deciding on such a target requires strong collaboration from the business. SLOs have cultural implications as well: as collaborative decisions among stakeholders, SLO violations bring teams back to the drawing board, blamelessly.

<a id="ref-idm140087959278992"></a>

<a id="sec-10"></a>

### Work to Minimize Toil

For SRE, any manual, <a id="ref-idm140087959277328"></a>structurally mandated operational task is abhorrent. (That doesn’t mean we don’t <em>have</em> any such operations: we have <a id="ref-idm140087959274640"></a>plenty of them. We just don’t like them.) We believe that if a machine <em>can</em> perform a desired operation, then a machine often <em>should</em>. [This is a distinction (and a value)](http://bit.ly/2xvlcIa) not often seen in other organizations, where toil <em>is</em> the job, and that’s what you’re paying a person to do. For SRE in the Google context, toil is <em>not </em>the job—it can’t be. Any time spent on operational tasks means time not spent on project work—and project work is how we make our services more reliable and scalable.

Performing operational tasks does, however, by “the wisdom of production,” provide vital input into decisions. This work keeps us grounded by providing real-time feedback from a given system. Sources of toil need to be identifiable so you can minimize or eliminate them. However, if you find yourself in a position of operational underload, you may need to push new features and changes more often so that engineers remain familiar with the workings of the service you support.

> <a id="ref-idm140087959269168"></a>
>
> **The Wisdom of Production**
>
> A note on “the wisdom of production”: by this phrase, we mean the wisdom you get <a id="ref-idm140087959266112"></a>from<a id="ref-idm140087959267456"></a> something running in production—the messy details of how it <em>actually</em> behaves, and how software should <em>actually</em> be designed, rather than a whiteboarded view of a service isolated from the facts on the ground. All of the pages you get, the tickets the team gets, and so on, are a direct connection with reality that should inform better system design and behavior.

<a id="ref-idm140087959263648"></a>

<a id="sec-11"></a>

### Automate This Year’s Job Away

The real work in this area is determining what to automate, under what conditions, and how to <a id="ref-idm140087959260176"></a>automate it.

SRE as practiced in Google has a hard limit of how much time a team member can spend on toil, as opposed to engineering that produces lasting value: 50%. Many people think of this limit as a <em>cap</em>. In fact, it’s much more useful to think of it as a <em>guarantee</em>—an explicit statement, and enabling mechanism, for taking an engineering-based approach to problems rather than just toiling at them over and over.

There is an unintuitive and interesting interaction between this benchmark and how it plays out when we think about automation and toil.<a id="ref-idm140087959254624"></a> Over time, an SRE team winds up automating all that it can for a service, leaving behind things that can’t be automated ([the Murphy-Beyer effect](http://bit.ly/2Js7hau)). Other things being equal, this comes to dominate what an SRE team does unless other actions are taken. In the Google environment, you tend to either add more services, up to some limit that still supports 50% engineering time, or you are so successful at your automation that you can go and do something else completely different instead.

<a id="ref-idm140087959257504"></a>

<a id="sec-12"></a>

### Move Fast by Reducing the Cost of Failure

One of the main benefits of SRE engagement is not necessarily increased reliability, although obviously that does happen; it is actually improved product <a id="ref-idm140087959256832"></a>development output. <a id="ref-idm140087959249792"></a>Why? Well, a reduced mean time to repair (MTTR) for common faults results in increased product developer velocity, as engineers don’t have to waste time and focus cleaning up after these issues.<a id="ref-idm140087959245968"></a> This follows from the well-known fact that the later in the product lifecycle a problem is discovered, [the more expensive it is to fix](http://bit.ly/2sqVEXL). SREs are specifically charged with improving undesirably late problem discovery, yielding benefits for the company as a whole.

<a id="ref-idm140087959246848"></a>

<a id="sec-13"></a>

### Share Ownership with Developers

Rigid boundaries between “application development” and “production” (sometimes called programmers and operators) are <a id="ref-idm140087959248192"></a>counterproductive.<a id="ref-idm140087959243920"></a><a id="ref-idm140087959242320"></a> This is especially true if the segregation of responsibilities and classification of ops as a cost center leads to power imbalances or discrepancies in esteem or pay.<a id="ref-idm140087959240992"></a>

SREs tend to be inclined to focus on production problems rather than business logic problems, but as their approach brings software engineering tools to bear on the problem, they share skill sets with product development teams. In general, an SRE has particular expertise around the availability, latency, performance, efficiency, change management, monitoring, emergency response, and capacity planning of the service(s) they are looking after. Those specific (and usually well-defined) competencies are the bread-and-butter of what SRE does for a product and for the associated product development team.<sup><a id="ref-idm140087959238400-marker"></a>[10](#ref-idm140087959238400)</sup> Ideally, both product development and SRE teams should have a holistic view of the stack—the frontend, backend, libraries, storage, kernels, and physical machine—and no team should jealously own single components. It turns out that you can get a lot more done if you “blur the lines”<sup><a id="ref-idm140087959239056-marker"></a>[11](#ref-idm140087959239056)</sup> and have SREs instrument JavaScript, or product developers qualify kernels: knowledge of how to make changes and the authority to do so are much more widespread, and incentives to jealously guard any particular function are removed.

In [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM), we did not make it sufficiently clear that product development teams in Google own their service by default. SRE is neither available nor warranted for the bulk of services, although SRE principles still inform how services are managed throughout Google.<sup><a id="ref-idm140087959236592-marker"></a>[12](#ref-idm140087959236592)</sup> The ownership model when an SRE team works with a product development team is ultimately a shared model as well.

<a id="ref-idm140087959231328"></a>

<a id="sec-14"></a>

### Use the Same Tooling, Regardless of Function or Job Title

Tooling is an incredibly important determinant of behavior, and it would be naive to assume that the efficacy of SRE in the Google<a id="ref-idm140087959229344"></a> context<a id="ref-idm140087959235536"></a> has nothing to do with the widely accessible [unified codebase](http://bit.ly/2J4jgMi), the wide array of software and systems tooling, the [highly optimized and proprietary](http://bit.ly/2J6wkkp) production stack, and so on. Yet we share this absolute assumption with DevOps: teams minding a service<sup><a id="ref-idm140087959227104-marker"></a>[13](#ref-idm140087959227104)</sup> should use the same tools, regardless of their role in the organization. There is no good way to manage a service that has one tool for the SREs and another for the product developers, behaving differently (and potentially catastrophically so) in different situations. The more divergence you have, the less your company benefits from each effort to improve each individual tool.<a id="ref-idm140087959226848"></a>

<a id="ref-idm140087959300208"></a>

<a id="sec-15"></a>

## Compare and Contrast

Looking at the preceding principles, we immediately see quite a lot of commonality in the <a id="ref-idm140087959219712"></a>points <a id="ref-idm140087959221040"></a>outlined:

- DevOps and SRE are both contingent on an acceptance that change is necessary in order to improve. Without that, there’s not much room for maneuvering.<sup><a id="ref-idm140087959217152-marker"></a>[14](#ref-idm140087959217152)</sup>
- Collaboration is front and center for DevOps work. <a id="ref-idm140087959211936"></a>An effective shared ownership model and partner team relationships are necessary for SRE to function. Like DevOps, SRE also has strong values shared across the organization, which can make climbing out of team-based silos slightly easier.
- Change management is best pursued as small, continual actions, the majority of which are ideally both automatically tested and applied.<a id="ref-idm140087959215616"></a> The critical interaction between change and reliability makes this especially important for SRE.
- The right tooling is critically important, and tooling to a certain extent determines the scope of your acts.<a id="ref-idm140087959210000"></a> Yet we must not focus too hard on whether something is achieved using some specific set of tools; at the end of the day, API orientation for system management is a more important philosophy that will outlast any particular implementation of it.
- Measurement is<a id="ref-idm140087959207616"></a> absolutely key to how both DevOps and SRE work. For SRE, SLOs are dominant in determining the actions taken to improve the service. Of course, you can’t have SLOs without measurement (as well as cross-team debate—ideally among product, infrastructure/SRE, and the business). For DevOps, the act of measurement is often used to understand what the outputs of a process are, what the duration of feedback loops is, and so on. Both DevOps and SRE are data-oriented things, whether they are professions or philosophies.
- The brute reality of managing production services means that bad things happen occasionally, and you have to talk about why.<a id="ref-idm140087959204480"></a> SRE and DevOps both practice [blameless postmortems](http://bit.ly/2J2Po2W) in order to offset unhelpful, adrenaline-laden reactions.<a id="ref-idm140087959202432"></a><a id="ref-idm140087959204832"></a>
- Ultimately, implementing DevOps <em>or</em> SRE is a holistic act; both hope to make the whole of the team (or unit, or organization) better, as a function of working together in a highly specific way. For both DevOps and SRE, better velocity should be the outcome.<sup><a id="ref-idm140087959194624-marker"></a>[15](#ref-idm140087959194624)</sup>

As you can see, there are many areas of commonality between DevOps and SRE.

Yet there are significant differences as well. DevOps is in some sense a wider philosophy and culture. Because it effects wider change than does SRE, DevOps is more context-sensitive. DevOps is relatively silent on how to run operations at a detailed level. For example, it is not prescriptive around the precise management of services. It chooses instead to concentrate on breaking down barriers in the wider organization. This has much value.

SRE, on the other hand, has relatively narrowly defined responsibilities and its remit is generally service-oriented (and end-user-oriented) rather than whole-business-oriented. As a result, it brings an opinionated intellectual framework (including concepts like [error budgets](http://bit.ly/2so6uOc)) to the problem of how to run systems effectively. Although SRE is, as a profession, highly aware of incentives and their effects, it in turn is relatively silent on topics like siloization and information barriers. It would support CI and CD not necessarily because of the business case, but because of the improved operational practices involved. Or, to put it another way, SRE <em>believes in the same things as DevOps but for slightly different reasons.</em>

<a id="ref-idm140087959187472"></a>

<a id="sec-16"></a>

## Organizational Context and Fostering Successful Adoption

DevOps and SRE have a very large conceptual overlap in how they operate. As you might expect, they also have<a id="ref-ix_DOocadopt"></a> a similar set of conditions <a id="ref-ix_SREocadopt"></a>that have to be true within the organization in order for them to a) be implementable in the first place, and b) obtain the maximum benefit from that implementation. As [Tolstoy almost but never quite said](http://bit.ly/2LPfiog), effective operations approaches are all alike, whereas broken approaches are all broken in their own way. Incentives can in part explain why that is.

If an organization’s culture values the benefits of a DevOps approach and is willing to bear those costs—typically expressed as difficulties in hiring, the energy required to maintain fluidity in teams and responsibilities, and increased financial resources dedicated to compensating a skill set that is necessarily more rare—then that organization must also make sure the <em>incentives</em> are correct in order to achieve the full benefit of this approach.<a id="ref-ix_incent"></a>

Specifically, the following should hold true in the context of both DevOps and SRE.

<a id="ref-idm140087959184912"></a>

<a id="sec-17"></a>

### Narrow, Rigid Incentives Narrow Your Success

Many companies accidentally define formal incentives that undermine collective performance. <a id="ref-idm140087959178608"></a>To avoid this mistake, don’t structure incentives to be narrowly tied to launch-related or reliability-related outcomes. As [any economist](http://bit.ly/2J7AZhA) can tell you, if there <em>is</em> a numeric measure, people will find a way to game it to bad effect, sometimes even in a completely well-intentioned way.<sup><a id="ref-idm140087959177184-marker"></a>[16](#ref-idm140087959177184)</sup> Instead, you should allow your people the freedom to find the right tradeoffs. As discussed earlier, DevOps or SRE can act as an accelerant for your product team in general, allowing the rest of the software org to ship features to customers in a continuous and reliable fashion. Such a dynamic also fixes one persistent problem with the traditional and divergent systems/software group approach: the lack of a feedback loop between design and production. A system with early SRE engagement (ideally, at design time) typically works better in production after deployment, regardless of who is responsible for managing the service. (Nothing slows down feature development like losing user data.)

<a id="ref-idm140087959173440"></a>

<a id="sec-18"></a>

### It’s Better to Fix It Yourself; Don’t Blame Someone Else

Furthermore, avoid any incentives to pass off the blame for production incidents or system failures onto other groups. <a id="ref-idm140087959172256"></a><a id="ref-idm140087959170224"></a>In many ways, the dynamics of passing off blame is the core problem with the traditional model for engineering operations, as separating operations and software teams allows separate incentives to emerge. Instead, consider adopting the following practices to combat blame passing at an organizational level:

- Don’t just allow, but actively <em>encourage</em>, engineers to change code and configuration when required for the product. Also allow these teams the authority to be radical within the limits of their mission, thereby eliminating incentives to proceed more slowly.
- Support blameless postmortems.<sup><a id="ref-idm140087959168528-marker"></a>[17](#ref-idm140087959168528)</sup> Doing so eliminates incentives to downplay or cover up a problem. <a id="ref-idm140087959166464"></a><a id="ref-idm140087959166800"></a>This step is crucial in fully understanding the product and actually optimizing its performance and functionality, and relies on the wisdom of production mentioned previously.

Allow support to move away from products that are irredeemably operationally difficult. The threat of support withdrawal motivates product development to fix issues both in the run-up to support and once the product is itself supported, saving everyone time. What it means to be “irredeemably operationally difficult” may differ depending on your context—the dynamic here should be one of mutually understood responsibilities. Pushback to other orgs might be a softer, “We think there are higher-value uses of the time of people with this skill set,” or framed within the limit of, “These people will quit if they’re tasked with too much operational work and aren’t given the opportunity to use their engineering skill set.” At Google, the practice of outright withdrawing support from such products has become institutional.

<a id="ref-idm140087959159472"></a>

<a id="sec-19"></a>

### Consider Reliability Work as a Specialized Role

At Google, SRE and product development are separate organizations.<a id="ref-idm140087959147008"></a> Each group has its own focus, priorities, and management, and does not have to do the bidding of the other. However, the product development teams effectively fund the growth of SRE with new hires when a product is successful. In this way, product development has a stake in the success of SRE teams, just as SREs have a stake in the success of the product development teams. SRE is also fortunate to receive high-level support from management, which ensures that engineering teams’ objections to supporting services “the SRE way” are generally short-lived. You don’t need to have an org chart to do things differently, though—you just need a different community of practice to emerge.

Regardless of whether you fork your organizational chart or use more informal mechanisms, it’s important to recognize that specialization creates challenges. Practitioners of DevOps and SRE benefit from having a community of peers for support and career development, and job ladders that reward them<sup><a id="ref-idm140087959158528-marker"></a>[18](#ref-idm140087959158528)</sup> for the unique skills and perspectives they bring to the table.

It’s important to note that the organizational structure employed by Google, as well as some of the aforementioned incentives, is <em>somewhat</em> reliant on a sizeable organization. For example, if your 20-person startup has only one (comparatively small) product, there’s not much sense in allowing withdrawal of operational support. It’s still possible to take a DevOps-style approach,<sup><a id="ref-idm140087959155696-marker"></a>[19](#ref-idm140087959155696)</sup> but the ability to improve an operationally poor product is undermined if literally all you can do is help it grow. Usually, though, people have more choice than they imagine about how to fulfill those growth needs versus the rate at which technical debt accumulates.<sup><a id="ref-idm140087959142816-marker"></a>[20](#ref-idm140087959142816)</sup>

<a id="ref-idm140087959156848"></a>

<a id="sec-20"></a>

### <em>When</em> Can Substitute for <em>Whether</em>

However, when your organization or product grows beyond a certain size, you can exercise more latitude<a id="ref-idm140087959152032"></a> in what products to support, or how to <em>prioritize</em> that support. If it’s clear that support for system X is going to happen much sooner than support for system Y, the implicit conditionality can play much the same role as the choice to <em>not </em>support services in the SRE world.

At Google, SRE’s strong<a id="ref-idm140087959149776"></a> partnership with product development has proven to be critically important: if such a relationship exists at your organization, then the decision to withdraw (or supply) support can be based on objective data about comparative operational characteristics, thereby avoiding otherwise nonproductive conversations.

A productive relationship between SRE and product development also helps in avoiding the organizational anti-pattern in which a product development team has to ship a product or feature before it’s quite ready. Instead, SRE can work with a development team to improve the product before the burden of maintenance shifts away from the people with the most expertise to fix it.

<a id="ref-idm140087959150720"></a>

<a id="sec-21"></a>

### Strive for Parity of Esteem: Career and Financial

Finally, make sure that the career incentives <a id="ref-idm140087959134832"></a>to do the right thing are in place: we want our DevOps/SRE organization to be held in the same esteem as their product development counterparts. Therefore, members of each team should be rated by roughly the same methods and have<a id="ref-idm140087959133184"></a> the same financial incentives.<a id="ref-idm140087959139456"></a><a id="ref-idm140087959137808"></a>

<a id="ref-idm140087959131696"></a>

<a id="sec-22"></a>

## Conclusion

In many ways, DevOps and SRE sit, in both practice and philosophy, very close to each other in the overall landscape of IT operations.

Both DevOps and SRE require discussion, management support, and buy-in from the people actually doing the work to make serious progress.<a id="ref-idm140087959127728"></a> Implementing either of them is a journey and not a quick fix: the practice of rename-and-shame<sup><a id="ref-idm140087959126224-marker"></a>[21](#ref-idm140087959126224)</sup> is a hollow one, unlikely to yield benefit. Given that it is a more opinionated implementation of how to perform operations, SRE has more concrete suggestions on how to change your work practices earlier on in that journey, albeit requiring specific adaptation. DevOps, having a wider focus, is somewhat more difficult to reason about and translate into concrete steps, but precisely because of that wider focus, is likely to meet with weaker initial resistance.

But practitioners of each use many of the same tools, the same approaches to change management, and the same data-based decision-making mindset. At the end of the day, we all face the same persistent problem: production, and making it better—no matter what we’re called.

For those interested in further reading, the following suggestions should help you develop a wider understanding of the cultural, business, and technical underpinnings of the operations revolution taking place right now:

- [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM)
- [<em>Effective DevOps</em>](http://bit.ly/1ST4nI5)
- [<em>The Phoenix Project</em>](http://oreil.ly/1PfgBX8)
- [<em>The Practice of Cloud System Administration: DevOps and SRE Practices for Web Services, Volume 2</em>](https://amzn.to/2GZSY86)
- [<em>Accelerate: The Science of Lean Software and DevOps</em>](https://amzn.to/2LGQ9fK)

## Notes

<a id="ref-idm140087959361648"></a><sup>[1](#ref-idm140087959361648-marker)</sup> Note that as this discussion appears in a book about SRE, some of this discussion is specific to software service operations, as opposed to IT operations.

<a id="ref-idm140087959356768"></a><sup>[2](#ref-idm140087959356768-marker)</sup> Mary Poppendieck has an excellent article on this called “[The Cost Center Trap](http://bit.ly/2LRFkHt).” Another way in which this approach fails is when a very large and improbable disaster completely wipes out the cost savings you made by moving to a low-grade operations model (c.f. the [British Airways outage in May 2017](https://ind.pn/2LNQflE)).

<a id="ref-idm140087959365184"></a><sup>[3](#ref-idm140087959365184-marker)</sup> Of course, there are a number of other potential reactions. For example, ITIL® is another approach to IT management that advocates for better standardization.

<a id="ref-idm140087959334080"></a><sup>[4](#ref-idm140087959334080-marker)</sup> Note also that because this is a complicated world, there are also [positive effects](http://bit.ly/2JaOddH) to [partitioning](http://bit.ly/2L9Mw0s), silos, and the like, but the downsides seem to be particularly pernicious in the domain of operations.

<a id="ref-idm140087959328176"></a><sup>[5](#ref-idm140087959328176-marker)</sup> See [<em>https://en.wikipedia.org/wiki/Normal_Accidents</em>](https://en.wikipedia.org/wiki/Normal_Accidents).

<a id="ref-idm140087959319040"></a><sup>[6](#ref-idm140087959319040-marker)</sup> Higher-risk changes, or those unvalidatable by automatic means, should obviously still be vetted by humans, if not enacted by them.

<a id="ref-idm140087959296592"></a><sup>[7](#ref-idm140087959296592-marker)</sup> The history of SRE at Google is that it sprang from a precursor team, which was more operationally focused, and Ben provided the impetus for treating the problem from an engineering standpoint.

<a id="ref-idm140087959298096"></a><sup>[8](#ref-idm140087959298096-marker)</sup> This is a misnomer in a large number of ways, perhaps the most fundamental being that you can’t just hire some people, call them “DevOps engineers,” and expect benefits immediately. You have to buy into the whole philosophy of changing how you work in order to benefit. As [Andrew Clay Shafer says](http://bit.ly/2sy7UVI), “People sell DevOps, but you can’t buy it.” And, as Seth Vargo points out in [“The 10 Myths of DevOps”](http://bit.ly/2HcHmP1), you can’t “hire a DevOp to fix your organization.”

<a id="ref-idm140087959279360"></a><sup>[9](#ref-idm140087959279360-marker)</sup> A service level objective is a target for performance of a particular metric (e.g., available 99.9% of the time).

<a id="ref-idm140087959238400"></a><sup>[10](#ref-idm140087959238400-marker)</sup> Of course, not every team does everything, but those are the most common headings under which SRE works.

<a id="ref-idm140087959239056"></a><sup>[11](#ref-idm140087959239056-marker)</sup> Perform a layering violation, if you think of this as layered stacks.

<a id="ref-idm140087959236592"></a><sup>[12](#ref-idm140087959236592-marker)</sup> In fact, there’s a Production Readiness Review for onboarding <em>anything</em>; SRE won’t just onboard services from a standing start.

<a id="ref-idm140087959227104"></a><sup>[13](#ref-idm140087959227104-marker)</sup> A service is loosely defined as software running to perform some business need, generally with availability constraints.

<a id="ref-idm140087959217152"></a><sup>[14](#ref-idm140087959217152-marker)</sup> Within Google, that question is largely settled, and services change state, configuration, ownership, direction, and so on, all the time. To a certain extent, SRE at Google is the beneficiary of the “change is necessary” argument having been fought and won a number of times in the past. But not completely [evenly distributed](http://bit.ly/2J1qnFf), as William Gibson might say.

<a id="ref-idm140087959194624"></a><sup>[15](#ref-idm140087959194624-marker)</sup> See relevant research at [<em>https://devops-research.com/research.html</em>](https://devops-research.com/research.html).

<a id="ref-idm140087959177184"></a><sup>[16](#ref-idm140087959177184-marker)</sup> See [<em>http://en.wikipedia.org/wiki/Goodhart%27s_law</em>](http://en.wikipedia.org/wiki/Goodhart%27s_law) and [<em>https://skybrary.aero/bookshelf/books/2336.pdf</em>](https://skybrary.aero/bookshelf/books/2336.pdf).

<a id="ref-idm140087959168528"></a><sup>[17](#ref-idm140087959168528-marker)</sup> See, for example, [<em>https://codeascraft.com/2012/05/22/blameless-postmortems/</em>](https://codeascraft.com/2012/05/22/blameless-postmortems/).

<a id="ref-idm140087959158528"></a><sup>[18](#ref-idm140087959158528-marker)</sup> In orgs that have well-developed cultures of either. Early-stage companies likely do not have established ways to reward these job roles.

<a id="ref-idm140087959155696"></a><sup>[19](#ref-idm140087959155696-marker)</sup> Indeed, arguably, that’s your <em>only</em> choice unless you outsource operations.

<a id="ref-idm140087959142816"></a><sup>[20](#ref-idm140087959142816-marker)</sup> For a discussion of how to apply SRE principles in different contexts, see [Chapter 20](20-sre-team-lifecycles.md#ref-sre_team_lifecycles).

<a id="ref-idm140087959126224"></a><sup>[21](#ref-idm140087959126224-marker)</sup> In other words, simply retitling a group DevOps or SRE with no other change in their organizational positioning, resulting in inevitable shaming of the team when promised improvement is not forthcoming.
