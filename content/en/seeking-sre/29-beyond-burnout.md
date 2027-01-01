{
  "title": "29. Beyond Burnout",
  "heading": "Chapter 29. Beyond Burnout",
  "weight": 38,
  "translationKey": "seeking-sre/29-beyond-burnout",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch29.html",
  "previous": "28-sre-cognitive-work",
  "following": "30-against-on-call-a-polemic"
}

<a id="ref-beyond_burnout"></a>

<em>James Meickle, Quantopian</em>

> <a id="ref-ch29.html0"></a><a id="ref-ch29.html1"></a><a id="ref-ch29.html2"></a><strong>Content warning:</strong> <em>This chapter discusses mental disorders and their impact on life and work. Topics covered include medication and the medical system, coercive treatment, slurs, crisis, and laws and the legal system.</em>
>
> <em>Please note that I am not a mental healthcare professional, nor am I a lawyer or an expert in employment law. This chapter reflects my own analysis and opinions based on my own extensive research and experience. My goal is to inspire thought, dialog, and appropriate action. You need to assess whether the strategies and suggestions in this article fit your situation. Depending on where you are doing business, and the nature of your work, some of the strategies and suggestions described in this article might not comply with the laws that apply to you. If you are interested in implementing any of these suggestions or strategies, in addition to making sure that they are right for your organization, you should consult a diversity and inclusion professional with sufficient expertise to ensure that your inclusivity initiatives comply with applicable law</em>.

Decades of research have highlighted many ways in which our jobs, as well as the broader system of capitalism, make us all sicker. There are well-documented physical impacts from sedentary workplaces, open office plans, and even artificial lighting. Psychologists agree that these unnatural working conditions also directly harm our mental health, as do the psychological demands of the modern workplace, such as frequent interruptions or performing emotional labor<sup><a id="ref-ch29fn1-marker"></a>[1](#ref-ch29fn1)</sup> for coworkers and customers.

<a id="ref-idm45637749279256"></a>SRE wouldn’t exist in its present form without human-factors research. The discipline has been defined by findings from psychology, industrial accident analysis and prevention, cybernetics, and many other fields. This research has helped SREs converge on an understanding that all human operators are fallible, that blaming or shaming them doesn’t lead to improvements, and that truly resilient systems must be built in ways that respect human limits.

Discussing and managing these limitations is considered an SRE best practice, and conferences frequently feature presentations about topics like burnout or hero culture that provide a blueprint for building more sustainable team cultures.<sup><a id="ref-ch29fn2-marker"></a>[2](#ref-ch29fn2)</sup> Not all companies have adopted these best practices yet, but it has been heartening to see so many SREs working to build a culture that values mental health. I’m proud to work in an industry in which some of my most technically respected colleagues are also some of the most confident voices in support of a cultural shift toward sustainability and caring.

> <a id="ref-what_is_mental_healthquestion_mark"></a>
>
> **What Is Mental Health?**
>
> <a id="ref-idm45637749287928"></a>Within this chapter, I use the term “mental health” to describe the overall state of your mind and emotions. It refers to your general condition of well-being, rather than any specific diagnosis. You can be in poor mental health without any disorder or diagnosis. And having a mental disorder does not by itself indicate poor mental health. Your mental health can be impacted by any diagnoses, but also by your stress, personal life, and coping strategies.

Unfortunately, many SRE best practices implicitly treat job duties (such as pages or toil) as the primary stressor that needs managing. These recommendations tend to assume that, if only enough unpleasant work could be automated or improved, perhaps everyone could have great mental health in the workplace. That might sound very far away indeed for SREs with mental disorders, who have typically lived with them before their current jobs and likely will after. Discussions about mental health as a workplace goal are powerful and necessary, but they’re also incomplete when they’re held without consideration for the specific needs of people with mental disorders.

This chapter guides you through refactoring your SRE organization to be more inclusive of people with mental disorders. I begin by providing a working definition of mental disorders to use throughout the chapter. With that in hand, I explain why mental disorders are an important part of any inclusivity initiative, and why high-performing SRE teams need to allow every member to be their whole self. I close out the chapter with inclusivity recommendations (and antipatterns) for each stage of the employee life cycle, as well as resources for further reading.

<a id="ref-defining_mental_disorders"></a>

## Defining Mental Disorders

<a id="ref-idm45637749271144"></a>In this chapter, I use the term “mental disorder” as a catch-all that includes both mental illnesses and neurodevelopmental disorders.<sup><a id="ref-ch29fn3-marker"></a>[3](#ref-ch29fn3)</sup> These terms aren’t unanimous even among practitioners, so I define them, too.

Mental illnesses are changes in thinking, emotion, or behavior that result in distress or difficulty in life. They often occur in adolescence through early adulthood but can do so at any age. Mental illnesses have highly varied severity and prognosis and can range from intermittent episodes to lifelong conditions. Major depressive disorder, generalized anxiety disorder, bipolar disorder, and eating disorders are examples of common mental illnesses.

What’s not a mental illness? Short-lived reactions to work or life stressors, such as job burnout or grieving, are not mental illnesses. Neither are political views, or emotional reactions that are stressful but provoked or justified. Finally, “eccentric” behavior that doesn’t cause a person distress or harm the people around them is not considered a mental illness.

Neurodevelopmental disorders are deficits in cognition or memory that relate to specific brain processes or regions, which are often present from infancy. A disorder might manifest as one highly specific deficit or a range of affected abilities. Many neurodevelopmental disorders are compatible with a high quality of life, and people who live with them often suffer only when society is reluctant to make appropriate accommodations. Learning disorders, autism, and attention-deficit/hyperactivity disorder (ADHD) fit into this category.

Mental illnesses and neurodevelopmental disorders have very dissimilar etiology and prognosis, but within the context of the workplace it makes sense to talk about them collectively as mental disorders. Both categories of conditions can result in similar symptoms, which means that people living with them might require similar accommodations. Unfortunately, people with mental illnesses and people with neurodevelopmental disorders are also united by having to struggle for equal treatment in the face of discrimination.

At any point in time, approximately 25% of people have one or more diagnosable mental disorders.<sup><a id="ref-ch29fn4-marker"></a>[4](#ref-ch29fn4)</sup> Approximately 50% of people will meet the criteria for one or more mental disorders at some point during their lives. Poor accessibility of mental health services means that many will never receive diagnosis or treatment of their symptoms.

<a id="ref-mental_disorders_are_missing_from_the_div"></a>

## Mental Disorders Are Missing from the Diversity Conversation

<a id="ref-idm45637749268376"></a>More people in the United States will have a mental disorder in their lives than will have cancer,<sup><a id="ref-ch29fn5-marker"></a>[5](#ref-ch29fn5)</sup> yet people with mental disorders are one of the most stigmatized groups in America. Employment discrimination against Americans with mental disorders is largely illegal, but still encouraged by a culture that jokes about “not dating crazy”<sup><a id="ref-ch29fn6-marker"></a>[6](#ref-ch29fn6)</sup> and horror films about asylum escapees. It’s therefore unsurprising that mental disorders are concentrated among poor people, and that poverty is concentrated among people with mental disorders. People with severe<sup><a id="ref-ch29fn7-marker"></a>[7](#ref-ch29fn7)</sup> mental disorders (such as schizophrenia or borderline personality disorder) are almost absent from public life due in part to the intense stigmatization of these diagnoses. For people with mental disorders, there is an inclusivity crisis—not just in tech, but everywhere.

Because people with mental disorders often face significant interpersonal and systemic discrimination, it’s unsurprising that most will choose to hide their status when they have the option to do so. Far too few feel able to discuss these conditions with their friends and family, and even fewer will opt to disclose them in a workplace where they might face retaliation. With so few visible data points, it can be hard to even notice larger discriminatory trends, leaving mental disorders as a hidden inclusivity problem in engineering.

Mental disorders are also important to the diversity conversation because they can so readily intersect with other identities that have struggled to reach parity in engineering. Women tend to be diagnosed with mental illnesses more often, and with different proportions of diagnoses.<sup><a id="ref-ch29fn8-marker"></a>[8](#ref-ch29fn8)</sup> Race has a dramatic impact on availability of care, especially as it pertains to difficulties in obtaining care that is culturally sensitive and appropriate. <a id="ref-idm45637749254408"></a>LGBTQ+ people face rates of mental illness up to three times as high as the general population due to intense stigmatization that often starts in childhood and is frequently perpetuated by their own families.

But just how pervasive is a lack of inclusion for SREs with mental disorders? In my experience, most engineering managers are not aware of <em>any</em> employees with mental disorders. Given the numbers presented earlier, this is quite improbable. What is the most likely explanation for that gap between perception and reality? The best case is that engineering culture hasn’t made engineers feel comfortable talking about their disorders. I describe this as the best case because the alternative is even worse: engineers with mental disorders are finding it challenging to get or stay employed.

<a id="ref-sanity_isnapostrophet_a_business_requirem"></a>

## Sanity Isn’t a Business Requirement

<a id="ref-idm45637749245368"></a>Discrimination against people with mental disorders is unfortunately quite real. People do not hide their mental disorders simply out of a personal sense of shame; they also choose to hide them because they know that there are economic consequences to letting their employer find out. Intense stigmatization both discourages hiring people with mental disorders and then encourages them to stay “closeted”<sup><a id="ref-ch29fn9-marker"></a>[9](#ref-ch29fn9)</sup> if they do manage to secure a position.

But sanity isn’t a business requirement. Mental disorders can affect workplace performance, but for most people with most mental disorders, this variation is much smaller in scale than what’s inherent to all humans. Most mental disorders are manageable chronic health conditions wholly compatible with SRE positions if the right support structures and team culture are in place. In fact, the ability to absorb people with different cognitive and emotional traits is a strong indicator of a healthy SRE team. Instead of expecting SREs with mental disorders to stay closeted and perform, SRE organizations should build a culture that unlearns stigma, actively includes, and makes accommodations.

What does stigma look like? People with mental disorders are often considered “unreliable.” If phrased as not being capable of working a “regular nine to five”: yes, they might not be. But that likely also applies to your employees who are raising children, managing chronic physical illnesses, or even just traveling for work. Inability to cope with flexible schedules indicates a rigid organization or an unhealthily low bus factor.<sup><a id="ref-ch29fn10-marker"></a>[10](#ref-ch29fn10)</sup> A healthy SRE team does not need 100% uptime from its SREs any more than a service needs 100% uptime from its servers.<sup><a id="ref-ch29fn11-marker"></a>[11](#ref-ch29fn11)</sup>

Another common form of stigma is to assume that people with mental disorders can’t handle intellectually or emotionally challenging work. It’s true than an employee with ADHD might miss a step on a checklist, but the lack of automation is what made that business process fragile. Anything that requires a human brain to store information <em>will</em> fail eventually, whether that’s because of a mental disorder affecting concentration or because that brain’s owner is awake at 3 AM or hungry or has three other pager alerts firing. (Or all three.) Ultimately, <em>everyone</em> has cognitive and emotional limitations, and expecting flawless operators is a poor strategy for success.

The most extreme form of stigmatization is to see people with mental disorders as prone to irrational or frightening behavior, such as emotional dysregulation or episodes of mania. This simply isn’t the everyday experience of most people with mental disorders. When it does occur, it is likely to be successfully treated as an acute health crisis. The mandate of SREs is to build reliable systems from unreliable components, and it’s not acceptable to build an SRE organization that fails when an employee experiences a medical emergency.

<a id="ref-thoughts_and_prayers_arenapostrophet_scal"></a>

## Thoughts and Prayers Aren’t Scalable

<a id="ref-idm45637749228584"></a>Ask around, and many or even most engineers will express their desire to support their colleagues with mental disorders. How can that be reconciled with the limited progress on inclusion? My take on this is that the most common strategies are some of the least effective.

Companies and foundations promote awareness campaigns for mental disorders, but increased attention always comes at a cost to something else. A few brave individuals publicly share their own experiences with mental disorders, but that doesn’t necessarily help people with different diagnoses. Many people speak out about ending stigma and stereotypes, but that won’t guarantee that all barriers to inclusion have been removed. Almost everyone agrees that discrimination against people with mental disorders is wrong and that they’d never do it, and yet it’s possible for a system to be discriminatory even when everyone taking part in it believes they’re against that outcome.

Ultimately, individualistic solutions cannot fully include people who have been excluded by systems. Caring a lot about people is one of the most beautiful ways to express humanity, but it isn’t inclusion—not by itself. Inclusion requires organizational change to remove exclusionary policies, barriers to access, and unintentional discrimination.

As SREs, we spend our entire career thinking about systems, and we’re well aware that manual effort won’t scale. Let’s use our analysis skills on the right question: instead of “How can I support engineers with mental disorders,” let’s ask, “How can I make engineering workplaces more inclusive for people with mental disorders?”

<a id="ref-full_stack_inclusivity"></a>

## Full-Stack Inclusivity

<a id="ref-ch29.html4"></a><a id="ref-ch29.html5"></a>The rest of this chapter is a deep dive into pro-inclusion patterns as well as a few antipatterns that you should make sure your SRE organization is avoiding. Every organization is structured differently, but there’s a convenient common thread to follow: the employee life cycle. For each stage of employment, I’ll suggest ways that your team can be more inclusive of people with mental disorders.

Some of these recommendations focus on not excluding people with mental disorders or exacerbating their symptoms, or, in other words, not being a hostile workplace. But a lack of workplace hostility is simply tolerance of someone despite their differences. Other recommendations will focus on making people with mental disorders feel included. Inclusion is the positive sense that someone is welcome because of who they are, which includes but is not limited to their differences.

What every recommendation has in common is that it focuses on systemic change that you can push your team, organization, or company to make. Many of these recommendations take the form of policies that you can implement without reference to any specific person, before anyone asks for accommodations. That being said, you should also consider which interpersonal steps you can take on your own time, like learning more about specific mental disorders or changing how you communicate.

It’s important to note that most of these recommendations are <em>not</em> mine. I have compiled them from a variety of sources: governmental entities, professional diversity and inclusion specialists, neurodiversity self-advocates, activists for marginalized people, conference organizers and speakers, and so many more. The work that I have done to adapt these recommendations to an SRE workplace is inconsequential compared to the hard work that these organizations engage in every day to change minds and build a better world for everyone.

<a id="ref-application"></a>

### Application

<a id="ref-idm45637749232008"></a><a id="ref-idm45637749212520"></a>Applicant résumés are expected to leave a good first impression, but hiring managers rarely return the favor with well-crafted job postings. Solicit your entire team’s feedback when writing a new job posting, and make sure to free enough time in their schedule for them to meaningfully contribute. These few paragraphs might be the first time an applicant has heard of your company, after all!

Clearly identify essential job functions prominently in your job listings. Rather than declaring your stance on tabs versus spaces, talk about what a typical work week looks like. How much time will be spent coding versus attending meetings versus writing documentation? Will employees be expected to contribute to project management or user interviews? How many hours will they be expected to work, and how often can you take vacation?

Your job listings should also include specific information on compensation and benefits (particularly insurance and sick leave).<sup><a id="ref-ch29fn12-marker"></a>[12](#ref-ch29fn12)</sup> Finding out that a job won’t support your mental health needs after you’re already at the interview means that everyone involved has already wasted hours of time. Be as up front as possible so that jobseekers can avoid unsuitable companies or teams—it’s really in everyone’s best interest.

<a id="ref-idm45637749204072"></a>Joblint<sup><a id="ref-ch29fn13-marker"></a>[13](#ref-ch29fn13)</sup> is an automated tool to scan your job postings for problematic language such as gendered assumptions or over-competitiveness. You should run all your job postings through joblint; but remember, the goal isn’t to “fix” your postings! Try to understand why joblint warned you about your phrasing, and how your team’s culture influenced your choice of words. Do you need to fix a word or do you need to fix your team?

Ultimately, be as honest as you can be about what your job will require out of employees and what it will provide them in exchange. People with mental disorders know their needs and limits, and it’s up to you to provide them the information they need to make the right choice.

> <a id="ref-is_on_call_an_essential_job_functionquest"></a>
>
> ### Is On-Call an Essential Job Function?
>
> <a id="ref-idm45637749218136"></a><a id="ref-idm45637749202584"></a><a id="ref-idm45637749201192"></a><a id="ref-idm45637749199944"></a>There’s no hard definition for what makes a job function “essential,” but the US Equal Employment Opportunity Commission (EEOC) considers three factors: the degree of skill required to perform the task, whether the job was created to perform the task, and whether other employees could perform it, instead. Do any of these apply to on-call?
>
> Being on call is an extremely skill-dependent task in a high-skill industry, so I’ll give that a firm “yes.” If I’m being honest, many SRE teams exist because someone needs to be on call; at the same time, the team’s goal is to end it! That sounds like a “maybe.” Finally, because SRE teams should have pager rotations and high bus factors anyways, that’s a clear “no.”
>
> I interpret that mixed rating as on-call being essential for many SRE teams but that it’s not essential that every SRE carries a pager. Consider whether your team could structure on-call as an opt-in duty with extra compensation. For more thoughts along these lines, check out [Liz Frost’s presentation about on-call equity](https://www.youtube.com/watch?v=31EBLV_Bpwg).

<a id="ref-interviewing"></a>

### Interviewing

<a id="ref-idm45637749196680"></a><a id="ref-idm45637749195576"></a><a id="ref-idm45637749194328"></a>Interviewing is where prospective employees get their first close look at your team and company culture. Unfortunately, this means that it’s often where they first notice signs that your workplace is not welcoming or inclusive.

Determine your interview questions and success criteria in advance and communicate that information to both the interviewers and interviewee. You don’t need to share every question with an interviewee in advance, but you should make sure that they know what to expect from the process and what you are looking for them to demonstrate. When drafting your own engineering interview policies, consider [reading through 18F’s](https://eng-hiring.18f.gov/) as an outstanding example from which to draw inspiration.

You should hire a diversity and inclusivity professional to help you write your interview policies and to conduct antibias trainings for your hiring managers. Psychology research has repeatedly demonstrated that even people with the best intentions subconsciously stereotype others; worse yet, <em>being aware of these biases is not sufficient to negate them.</em> A skilled trainer will teach you structural strategies to mitigate the impact of your biases, such as anonymizing résumés or avoiding subjective criteria (e.g., “friendliness” and “culture fit”).

Don’t structure your interview like an exam. Level of coding skill is a relevant job qualification, but pseudocode on a whiteboard is approximately no one’s favorite language or editor, and coding is just one part of engineering. Instead of asking “whiteboard-friendly” algorithm questions like inverting binary trees or implementing sorts, ask higher-level questions that test a broad range of skills like systems design, writing tests, or interpersonal communication. People with mental disorders often work around impairments by leaning into other areas, so make sure that your interview provides opportunities to demonstrate a range of abilities.

<em>Never</em> interview using “puzzles” or other artificially stressful situations, which can be very unwelcoming to people with anxiety disorders. A particularly egregious example saw interviewees playing a simulated bomb defusal video game, with the interviewers giving disarmament instructions. Skill at a video game you’ve never played before is neither a fair representation of job duties nor a sensible factor in hiring decisions, anyways.

<a id="ref-compensation"></a>

### Compensation

<a id="ref-idm45637749183960"></a><a id="ref-idm45637749187112"></a><a id="ref-idm45637749185768"></a>It’s engineering tradition to use multiple job offers as leverage for negotiating higher pay at the place you actually want to work. But high-stakes negotiation is so stressful that it can force a choice between mental health or salary. Removing negotiation from the picture can help people with anxiety, depression, and many other disorders. It’s also helpful to the many other groups of marginalized people who are negatively impacted by having to argue for their right to fair compensation.

Start by creating objective criteria for determining a candidate’s offer. If you give a set of reviewers these criteria and a résumé, they should agree to within a few thousand dollars of one another. This is far from an impossible change; many workplaces (particularly in government and academia) already grade salaries by job description and limit pay differences within the same grade.

Make sure that you never base salaries on prior compensation, or better yet, just don’t inquire about prior compensation at all.<sup><a id="ref-ch29fn14-marker"></a>[14](#ref-ch29fn14)</sup> This disturbingly common trend <em>amplifies</em> any prior discrimination! Taken over the duration of a career, even a small initial disparity can easily compound to a shortfall of millions of dollars of lifetime earnings.

If you work at a large company, encourage it to share anonymized demographic and compensation data.<sup><a id="ref-ch29fn15-marker"></a>[15](#ref-ch29fn15)</sup> Publishing regular reports on how mental disorders are associated with compensation is a great way to hold your company accountable as well as to drive change throughout the entire industry.

<a id="ref-benefits_ch29"></a>

### Benefits

<a id="ref-ch29.html6"></a><a id="ref-ch29.html7"></a><a id="ref-ch29.html8"></a>It’s an unfortunate reality of America’s for-profit healthcare system that many job seekers have to make employment decisions on the basis of whether their conditions will be covered appropriately. But what does “appropriately” mean? As anyone with a chronic condition can tell you, not all insurance plans are created equal.

When evaluating which health insurance plan to offer to your employees, choose one that includes comprehensive mental healthcare coverage. Many insurance plans “cover mental health,” but are low quality or high cost. Closely examine what treatment options are covered, whether there are any lifetime limits, and even whether the copays for therapist visits and psychiatric medications are excessive.

<a id="ref-idm45637749157992"></a>As previously discussed, society’s treatment of LGBTQ+ people results in higher rates of mental disorders, which means that availability of mental healthcare is <em>also</em> an LGBTQ+ rights issue. <a id="ref-idm45637749158536"></a>And although being transgender is not a mental disorder, availability of care is still a pressing mental health need. You should consider transgender inclusivity when evaluating insurance plans, which might exclude necessary procedures or require excessive and invasive documentation. Consult with a specialist to figure out what’s best for your transgender employees, and do so <em>before</em> they ask you to. Remember, your workplace policies are a huge factor in when and how your employees decide to undergo gender transition!

Even if your benefits are inclusive, there is another problem: America’s lack of single-payer healthcare has resulted in a system so complex that it can be difficult to understand how to receive care, how much it will cost, and how much of that will be covered by your benefits. People with chronic illnesses, including mental disorders, often invest so much time into navigating the healthcare system that they may even joke about being “professional patients.” Unfortunately, the symptoms of many mental disorders can make it even harder to understand medical billing or make lengthy phone calls to dispute errors. Dedicate additional resources to helping your employees with mental disorders fully utilize their benefits and avoid disruptions in care.

Employees with mental disorders are often unaware of their options for taking time away from work. You should clearly document that sick days can be applied to mental disorders. Also make sure to document how longer leaves such as short-term disability or unpaid leave apply to employees with mental disorders.

<a id="ref-idm45637749163064"></a>It’s unfortunately the case that employees with chronic conditions will resort to using their “vacation” days to cover their health needs. This is especially common for employees with mental disorders who might prefer to hide why they’re taking time off due to stigmatization. Needing to reserve vacation time for health purposes can interact quite poorly with the current trend toward unlimited vacation policies.<sup><a id="ref-ch29fn16-marker"></a>[16](#ref-ch29fn16)</sup> How “unlimited” is your policy in practice, and are certain types of time off seen as more legitimate than others? Consider the impact on people with mental disorders prior to making any changes in your vacation policy. If you do adopt an unlimited vacation policy, consider pairing it with a <em>minimum</em> number of vacation days that you expect employees to take per year. If you’re not convinced, you can also think of minimum vacation days as an SRE best practice: you need your teammates to take time off in order to detect whether they’re single points of failure for any critical services.<sup><a id="ref-ch29fn17-marker"></a>[17](#ref-ch29fn17)</sup><a id="ref-idm45637749147176"></a><a id="ref-idm45637749147576"></a><a id="ref-idm45637749153496"></a>

<a id="ref-onboarding"></a>

### Onboarding

<a id="ref-idm45637749151624"></a><a id="ref-idm45637749150008"></a><a id="ref-idm45637749144728"></a>Make sure to consider mental disorders when putting together onboarding packets. At a minimum that means including mental health information and resource documents, as described in the previous section. Companies can go a step further by providing social aids that describe the culture and people that new employees will interact with. Having a seating chart or dictionary of in-jokes is low cost, but they could make someone’s first day among strangers that much more comfortable to navigate.

Conduct post-hiring interviews for all your new employees and actively ask about needs and accommodations, making clear that you provide accommodations for both physical and mental disorders. If you make accommodations only for employees who ask, you’ll be leaving out the many employees who aren’t aware of the existence of the Americans with Disabilities Act (ADA) or that it also applies to mental disorders. During this interview, give examples of accommodations to employees so that they have an idea of what they can ask for. Remember, some accommodations might require ordering equipment or reshuffling offices, so it’s important that you have this conversation <em>before</em> an employee’s first day. You should also ask whether the employee wants to designate any emergency contacts to call in case of a medical emergency.

If your employees do ask for accommodations, first focus on meeting their needs, and then examine whether any “exceptions” you’re making could become new policies that cover anyone else in a similar situation. This will help future employees who want an accommodation but are unaware that they can receive it or uncertain whether it is safe to ask. This helps to create a company culture in which making accommodations is just another aspect of continuous improvement.

Finally, don’t string your employees along. If the accommodations that they’re asking for are more than what you can provide, you need to be honest with them so that they can evaluate their next steps.

<a id="ref-working_conditions"></a>

### Working Conditions

<a id="ref-ch29.html9"></a>The modern workplace can be stressful; thus, minimizing unnecessary noise and distractions can be incredibly important to people with post-traumatic stress disorder (PTSD) and/or ADHD. Open office plans can make this challenging, but you can make a difference even if you’re stuck with one. You’re best off asking your employees what they need from their office space, but likely requests include requiring meetings to be held in noise-isolated rooms, avoiding bells or gongs, and banning Nerf-gun fights.

<a id="ref-idm45637749130920"></a><a id="ref-idm45637749138136"></a><a id="ref-idm45637749137064"></a>Flexible scheduling and remote work can make anyone’s life better, but they can be particularly important for people with mental disorders. A person with agoraphobia (the fear of being in situations where escape might be difficult or help wouldn’t be available) might find it very draining to leave the house, or in a severe case, might be <em>unable</em> to; someone in a depressive episode might spend hours just mustering enough energy to face their commute. Create a policy that formally details what flexibility your employees have in where and when they work.<sup><a id="ref-ch29fn18-marker"></a>[18](#ref-ch29fn18)</sup> Make sure that your policy sets clear expectations for check-ins, meeting attendance, and other work duties that implicitly assume a shared office. It’s also critical that this policy documents how in-office employees must adjust their own workflows to support their remote coworkers.

Don’t expect employees to be their own project managers (unless you stated that as a job requirement when hiring). Executive dysfunction is a symptom of many mental disorders, and it can manifest as “simple” tasks (like making a checklist) being far more difficult than “complex” tasks (like writing code). By breaking work into actionable tasks and prioritizing them appropriately in a task tracking system, you’re helping your employees get back to using the skills you actually hired them for.

Let employees socialize on their own terms. Social team-building exercises can build trust, but that can come at the cost of excluding anyone who doesn’t or can’t participate. By all means, hold the occasional outing, but make sure that “beers with the team”<sup><a id="ref-ch29fn19-marker"></a>[19](#ref-ch29fn19)</sup> isn’t the only pathway to feeling included and trusted by your colleagues. Also, make sure to never describe an event as “optional” if it comes with professional consequences when missed. Implicit social expectations can be especially harmful for many autistic people.

One final note: if someone insults or jokes about mental disorders, make it known that this is unacceptable workplace behavior. If the person persists, fire them and let the rest of the company know why you did. The exception to this is people making jokes about <em>their own</em> mental disorders. This can be an important coping strategy for many, and yet it is often met with concern or even punishment. It’s completely reasonable to decide that this style of “gallows humor” isn’t appropriate for your workplace, but just make sure to apply that prohibition evenly: would you equally discourage employees from joking about their experiences with blindness or cancer?<a id="ref-idm45637749115752"></a>

<a id="ref-job_duties"></a>

### Job Duties

<a id="ref-idm45637749120456"></a><a id="ref-idm45637749124648"></a>Evaluate employees on the value they contribute rather than on whether they can perform each duty that is expected of the team. It’s already common for SRE teams to hire their way into new technology skills, but the same can be done for job duties, like giving presentations or writing documentation. Ideally, an SRE team should be a safe place to have a discussion about whether and how to distribute work according to the interests and abilities of the team members. Covering for each other is why you’re a team, after all!

As a corollary, you should value and promote many forms of contribution. Teams often overvalue debate, public speaking, and releasing new features. In contrast, they tend to undervalue collaboration, mentoring, and maintenance and documentation work. Call out major milestones that aren’t as “impressive” as winning an impassioned debate or giving an all-hands presentation. Make sure that everyone doing good work on your team has a chance to get a round of applause.

Contributing to team decisions is worth a special note because it’s an important part of both daily duties and career progression. Many teams rely on adversarial decision-making styles in which each side advocates strongly for their opinion until someone “wins.” Open conflict is challenging and unpleasant for <em>most</em> people, and it can also be a trigger for some mental disorders (e.g., complex post-traumatic stress disorder \[C-PTSD\]<sup><a id="ref-ch29fn20-marker"></a>[20](#ref-ch29fn20)</sup> or bipolar disorder). Make sure that your team is also open to other decision-making styles where appropriate, such as consensus or voting.

While you’re at it, make most meetings and presentations optional; better yet, stream or record them. This is an important part of including remote employees and employees on different schedules, and, as we’ve seen earlier, those are good options for many employees with mental disorders.

<a id="ref-training"></a>

### Training

<a id="ref-idm45637749107288"></a><a id="ref-idm45637749113080"></a>Whereas anyone might express a preference for interactive example code over prose documentation (or vice versa), that preference might instead be a necessity for a programmer with dyslexia or ADHD. Provide an independent training budget to let people learn at their own pace from their choice of materials; alternatively, purchase seats for a subscription service that provides a wide range of content.<sup><a id="ref-ch29fn21-marker"></a>[21](#ref-ch29fn21)</sup>

<a id="ref-idm45637749105128"></a>Consider starting a mentorship program at your company. By taking a more holistic view of skills and career goals, a mentor can help someone grow beyond the immediate needs of their team, with an eye toward the future. A meeting with a mentor can also be a safer place to discuss personal topics than with your immediate manager, who might treat you differently based on what you disclose.

Note that marginalized people tend to see the most benefit from mentoring when it comes from someone like them. It can feel pointless to discuss career advancement with someone who does not understand your mental disorder(s); “speak at conferences” may be inaccessible to someone with a panic disorder, and “improve your focus” might be completely out of reach to a person with ADHD. An inclusive mentorship program requires diverse mentors and, to keep it sustainable, appropriate compensation. The surest way to kill a diversity initiative is to expect a day’s work and then <em>also</em> unpaid diversity and inclusion work (which is deeply emotionally taxing).

<a id="ref-promotion"></a>

### Promotion

<a id="ref-idm45637749103928"></a><a id="ref-idm45637749102376"></a>Treating your employees well means providing opportunities for their achievements to be recognized. However, it’s crucial to examine whether your criteria for advancement have implicit ability requirements. Unfortunately, this is often the case: key criteria often focus on coordinating or managing people, presenting at conferences, or working long or irregular hours. A more egalitarian approach is to offer multiple promotion tracks for different skill sets (i.e., manager versus IC), and to value multiple types of contributions during performance reviews.

Of course, your employees won’t be recognized for their achievements if they don’t get to achieve. Many attempts to include people with mental disorders end up “protecting” them from career-enhancing work, such as not giving them assignments that you think they’d find stressful. Don’t let your good intentions stifle someone’s career! Avoid paternalism, which is the idea that you know what is best for someone else or can make decisions for them. Instead, practice informed consent. Check in privately with them and have an honest discussion about what the assignment will require and how important it is likely to be to the team and to the rest of the company.

That being said, don’t treat advancement as a requirement on your team or think less of employees who don’t take on more responsibility over time. Many managers exhibit an unfortunate tendency toward devaluing employees who don’t have an upward trajectory within the organization, such as assuming that they lack a “growth mindset.” But career growth is just one type of growth, and in the face of constraints on mental health or ability, an employee might quite reasonably choose to focus on other areas. Make sure not to evaluate performance at anyone’s <em>current</em> job by their level of interest in pursuing a <em>different</em> job. What gets interpreted as “lacking ambition” is often “knowing what’s healthy.”

<a id="ref-leaving"></a>

### Leaving

<a id="ref-idm45637749087624"></a>Whether by choice or not, employees will eventually leave your team or your company. Their stated reasons for departure might omit more sensitive topics such as their stress or health. <a id="ref-idm45637749088424"></a>You should conduct exit interviews with any departing employees, and that interview shouldn’t be conducted by their manager or mentor. You need to do this work to discover whether your employees are leaving for other companies because you failed to provide appropriate accommodations for their mental disorders.

Of course, mental disorders can be serious conditions, and depression in particular is one of the leading causes of disability in the United States. When accommodations on the job are no longer enough, you should offer a variety of options for medical leave or disability. Even so, an employee might find unemployment preferable depending on the particulars of their situation. Work with them to find the best solution.

If an employee does need to take leave due to their mental disorder(s), you should go out of your way to offer them a chance to return to work as soon as they’ve recovered. But remember never to make an offer that you can’t follow through on: this means that, first, you need to build a culture in which someone <em>can</em> come back and feel included when their mental health improves.

> <a id="ref-note_on_crisis"></a>
>
> ### A Note on Crisis
>
> <a id="ref-idm45637749093384"></a><a id="ref-idm45637749092040"></a><a id="ref-idm45637749081624"></a>Crisis does not define mental illness, but, unfortunately, it can be a component of it. A mental health crisis can be frightening not just for that person, but for everyone around them. It’s completely reasonable to be distressed or scared by someone acting erratically, exhibiting sudden personality changes, or making threats about themselves or others.
>
> The most common response to a mental health crisis is to call the police. Unfortunately, officers typically do not have mental healthcare training. Also, undergoing coercive psychological treatment can prevent a crisis from escalating but often at the cost of permanent harm such as PTSD or a legal record of involuntary commitment. Do not call the police unless you are comfortable with the consequences, <em>up to and including death</em>. There have been many interactions with police (particularly in America) where a person with a mental disorder ended up dead, and this is especially true for people of color.
>
> It takes advance planning to create strategies that avoid having to call the police. Respect the mental health of your employees and do your best to avoid triggering a crisis. Make information on phone and digital helplines available to all employees. Ask about emergency mental health contacts in advance, preferably during the onboarding interview. Train your managers to recognize and respond appropriately to mental health crises.
>
> If a crisis does occur, weigh all of your options. Could you call their therapist, one of their friends, or another emergency contact they provided you during your onboarding process? Are any other employees willing to volunteer to take them to a hospital? If they are causing a disruption, could you close the office for the day rather than calling the police? <em>Always keep consent and autonomy in mind, even when it’s not convenient!</em>

<a id="ref-inclusivity_for_anyone_helps_everyone"></a>

## Inclusivity for Anyone Helps Everyone

<a id="ref-idm45637749070680"></a>Most workplaces will already have implemented some of these recommendations while still having room to make progress on others. I hope that you’re fired up to contribute to that progress! But I encourage you to think of this as a marathon, not a sprint. These changes are deeply necessary, but you’re making them to encourage a healthy and sustainable workplace, so I implore you to promote change in a healthy and sustainable way. Burnout in SRE is nothing compared to burnout among activists.

What does healthy and sustainable progress look like? It means not trying to do all of this work yourself. It’s just as important to document and track the work yet to be done, to talk about it openly, and to convince others to help. It’s crucial to build relationships with teams outside of your SRE organization who have influence over relevant policies, because a recommendation that would be an uphill fight for you to put into place could be resolved with a single email from the right stakeholder. This chapter might be oriented toward SREs, but your biggest contribution might be talking about it with HR.

Healthy and sustainable also means treating these recommendations as starting points for conversation rather than rigid policy requirements. There is no “average employee” or “average workplace,” and there will always be exceptions and history and context. You need to be aware of what people with mental disorders actually want from your workplace and not impose your expectations or assumptions onto them. Mental disorders don’t strip away someone’s dignity; that’s something that a person does by treating another person as something less than human, and that includes insisting on providing unwanted help. Coming to an individual understanding of needs can require more effort, but it is effort well spent.

At the end of the day, inclusivity for anyone helps everyone. Changing your policies to help people with depression can also help those who are grieving. Providing multiple types of training material to support your employees with learning disorders is also great for the next junior engineer that joins your team. Improving your leave policies will help people who need inpatient psychiatric care but also people who want to have children or take time off to work on a political campaign.

In fact, the person who benefits most from your work on inclusivity might one day be <em>you</em>!

<a id="ref-mental_disorder_resources"></a>

## Mental Disorder Resources

<a id="ref-idm45637749068312"></a>If you are experiencing a mental health crisis, the National Suicide Prevention Lifeline has trained counselors available 24/7, either via phone at 1-800-273-8255 or via [web chat](https://suicidepreventionlifeline.org/).

Trans Lifeline is staffed by transgender people, for transgender people. You can reach them at (877) 565-8860 or [online](https://www.translifeline.org).

For mental health and mental disorder resources that focus on the needs of software engineers:

- [Open Sourcing Mental Illness](https://osmihelp.org)
- [mhprompt](http://mhprompt.org)
- [burnout.io](http://burnout.io/en/latest/furtherReading.html)

For general reading on mental health and mental disorders:

- [National Alliance on Mental Illness](https://www.nami.org)
- [American Psychiatric Association](https://www.psychiatry.org/patients-families/what-is-mental-illness)
- [National Institutes of Mental Health](https://www.nimh.nih.gov/health/topics/index.shtml)
- [Autism Women’s Network](https://autismwomensnetwork.org)<a id="ref-idm45637749051128"></a><a id="ref-idm45637749049800"></a>
- [Autistic Self Advocacy Network](http://autisticadvocacy.org)<a id="ref-idm45637749047144"></a><a id="ref-idm45637749045688"></a><a id="ref-idm45637749044328"></a>

<a id="ref-idm45637749042776"></a>

## Contributor Bio

James Meickle is a site reliability engineer at Quantopian, a Boston startup making algorithmic trading accessible to everyone. Between NYSE trading days, he advises DevOpsDays Boston and conducts Ansible trainings on O’Reilly’s Safari platform. What free time remains is dedicated to cooking, sci-fi, permadeath video games, and Satanism.

## Notes

<a id="ref-ch29fn1"></a><sup>[1](#ref-ch29fn1-marker)</sup> Emotional labor refers to work managing the emotions of others, such as being expected to keep up a smile or politely respond to aggression. This work is often expected of retail and service employees, particularly women, and is usually uncompensated.

<a id="ref-ch29fn2"></a><sup>[2](#ref-ch29fn2-marker)</sup> [Jennifer Davis on hero culture](http://confreaks.tv/presenters/jennifer-davis) (DevOpsDays Boston 2014) , [John Sawers on emotions](https://youtu.be/Mc5HJSsYB7A) (DevOpsDays Boston 2017), [Emily Gorcenski on strength and emotional labor](https://www.usenix.org/conference/srecon17europe/program/presentation/gorcenski) (SREcon17 EMEA), [Jaime Woo on psychological safety](https://youtu.be/AttVD__QrAo) (SREcon18 Americas), and <em>many</em> others.

<a id="ref-ch29fn3"></a><sup>[3](#ref-ch29fn3-marker)</sup> Note that there are also many brain disorders that can cause mental symptoms—for example, stroke, Alzheimer’s disease, and traumatic brain injury. Although not classified as mental disorders due to the different cause and prognosis, they are likely to benefit from similar accommodations in the workplace.

<a id="ref-ch29fn4"></a><sup>[4](#ref-ch29fn4-marker)</sup> Different sources cite a range of numbers; I have seen reported lifetime rates from 15% through 70% depending on what specifically is being measured and how. For instance, it is common to study mental illnesses apart from neurodevelopmental disorders; also, studies that monitor rates of self-reported symptoms will differ from studies that monitor rates of diagnosis. For further reading on these numbers, see [<em>https://www.cdc.gov/mentalhealth/learn/index.htm</em>](https://www.cdc.gov/mentalhealth/learn/index.htm).

<a id="ref-ch29fn5"></a><sup>[5](#ref-ch29fn5-marker)</sup> In a typical life span in the United States, you have about a 1 in 2 chance of being diagnosed with any mental disorder, and about a 1 in 3 chance of being diagnosed with any cancer. (Source: [<em>https://www.cancer.org/cancer/cancer-basics/lifetime-probability-of-developing-or-dying-from-cancer.html</em>](https://www.cancer.org/cancer/cancer-basics/lifetime-probability-of-developing-or-dying-from-cancer.html).)

<a id="ref-ch29fn6"></a><sup>[6](#ref-ch29fn6-marker)</sup> Crazy is considered a slur by mental disorder advocates, who discourage its use under any circumstances other than by those with mental disorders describing themselves (i.e., “reclaiming” it). Also regarded as slurs are any other terms that use a mental disorder as a negative comparison: “insane,” “nuts,” “retarded,” and so on.

<a id="ref-ch29fn7"></a><sup>[7](#ref-ch29fn7-marker)</sup> Any mental disorder can vary in severity from person to person. Referring to a disorder as severe is a statement about trends across the population, rather than any statement about particular individuals.

<a id="ref-ch29fn8"></a><sup>[8](#ref-ch29fn8-marker)</sup> For example, women are up to twice as likely to be diagnosed with depression or anxiety as men. (Source: [<em>http://www.who.int/mental_health/prevention/genderwomen/en/</em>](http://www.who.int/mental_health/prevention/genderwomen/en/).)

<a id="ref-ch29fn9"></a><sup>[9](#ref-ch29fn9-marker)</sup> A term originating in the LGBTQ+ community, referring to hiding parts of your identity that society discriminates against. Living a closeted life is incredibly psychologically harmful, but so is discrimination, forcing people who can hide into choosing between two bad options.

<a id="ref-ch29fn10"></a><sup>[10](#ref-ch29fn10-marker)</sup> The risk of over-concentrating responsibility or knowledge in a team such that it would be vulnerable to a particular member having a bus-related accident. (Source: [<em>https://en.wikipedia.org/wiki/Bus_factor</em>](https://en.wikipedia.org/wiki/Bus_factor).)

<a id="ref-ch29fn11"></a><sup>[11](#ref-ch29fn11-marker)</sup> Thanks to Marianne Bellotti for the phrasing.

<a id="ref-ch29fn12"></a><sup>[12](#ref-ch29fn12-marker)</sup> As a former employee of Harvard University, I want to call that institution out as doing this very well. Each job listing contains enough information to look up salary ranges, available insurance plans, union membership, tuition coverage, and any other benefits before you even apply.

<a id="ref-ch29fn13"></a><sup>[13](#ref-ch29fn13-marker)</sup> [Joblint](http://joblint.org) is available online, or runnable locally from this [GitHub page](https://github.com/rowanmanning/joblint/). The GitHub project also accepts pull requests if you want to add further rules.

<a id="ref-ch29fn14"></a><sup>[14](#ref-ch29fn14-marker)</sup> This might even be illegal, depending on your state, as many are moving to ban the question outright.

<a id="ref-ch29fn15"></a><sup>[15](#ref-ch29fn15-marker)</sup> Privacy engineering principles apply here, too, of course.

<a id="ref-ch29fn16"></a><sup>[16](#ref-ch29fn16-marker)</sup> Unlimited vacation policies have seen rapid adoption because they avoid the accounting liability from accrued vacation days. They are not inherently pro-employee, and although evidence is limited, they might even result in employees taking fewer vacation days.

<a id="ref-ch29fn17"></a><sup>[17](#ref-ch29fn17-marker)</sup> Thanks to Amy Tobey for this suggestion.

<a id="ref-ch29fn18"></a><sup>[18](#ref-ch29fn18-marker)</sup> A full discussion of remote workplaces deserves a chapter in its own right, but consider [<em>https://www.remoteonly.org</em>](https://www.remoteonly.org) and [<em>https://stackoverflow.blog/2017/02/08/means-remote-first-company/</em>](https://stackoverflow.blog/2017/02/08/means-remote-first-company/) as a starting point.

<a id="ref-ch29fn19"></a><sup>[19](#ref-ch29fn19-marker)</sup> This is a very intentional example: events centered around alcohol consumption are often unsafe for people with mental disorders. Alcohol can be a mental disorder symptom trigger, many people with PTSD feel unsafe around alcohol consumption, and many mental disorders are a risk factor for developing substance-abuse disorders.

<a id="ref-ch29fn20"></a><sup>[20](#ref-ch29fn20-marker)</sup> C-PTSD is a form of PTSD resulting from prolonged abuse or neglect, often during childhood. People with C-PTSD usually have different symptoms and triggers than those whose PTSD stems from experiences like battlefield trauma or survivor’s guilt.

<a id="ref-ch29fn21"></a><sup>[21](#ref-ch29fn21-marker)</sup> Such as [O’Reilly Safari](https://www.oreilly.com/safari).
