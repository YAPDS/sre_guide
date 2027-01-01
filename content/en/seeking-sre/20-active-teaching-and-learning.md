{
  "title": "20. Active Teaching and Learning",
  "heading": "Chapter 20. Active Teaching and Learning",
  "weight": 28,
  "translationKey": "seeking-sre/20-active-teaching-and-learning",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch20.html",
  "previous": "19-do-docs-better-integrating-documentation-into-the-engineering-workflow",
  "following": "21-the-art-and-science-of-the-service-level-objective"
}

<a id="ref-active_teaching_and_learning"></a>

<em>Laura Nolan, formerly Google</em>

> <a id="ref-ch20.html0"></a><a id="ref-ch20.html1"></a><em><a id="ref-idm45637751354168"></a>Spoon feeding in the long run teaches us nothing but the shape of the spoon.</em>
>
> E.M. Forster

The distributed datastore is down. Writes are failing on all replicas and reads are timing out. The SRE on call checks the monitoring; there are no clues as to the cause, yet it’s clear this key production service is in a bad state: the errors and latency graphs are the only ones going up and to the right. Revenue is being lost. The on-caller declares a production incident.

The VP of engineering storms in, demanding to know what’s going on.

The other SREs in the room just laugh. Why? Because this is <em>Incident Manager</em>, a game designed to teach incident response skills and teamwork, and the current player just drew a bad card.

Incident management is a key SRE skill that can be learned—and it’s much better for your organization’s SLO budget (and the stress levels of your SRE team) to learn it via a fun and effective game rather than during an actual production incident.

Because SREs are both generalists and experts (one of the major reasons why it is difficult to hire them), they are constantly learning.

The skillset of an SRE can span operating system internals, networking, monitoring and alerting, troubleshooting, debugging, incident management, software engineering, software performance, hardware, distributed systems, systems administration, capacity planning, security, and many other areas. Not all SREs are expert in all of these areas, of course; most SREs are “T-shaped”: broad in many areas, and deep in one, or a few.

This broad set of skills is channeled into a vast array of job functions, some of which might be new territory, such as the following:

- Onboarding a new team member (or a few)
- Onboarding a new service (or a few)
- Making major changes to at least one existing service
- Dealing with changes in the systems with which our systems interact
- Dealing with explosive growth or some other major systems challenge

New team members are learning both their team’s systems and key SRE skills that they might not yet have. More established team members are developing their skills and knowledge as they deal with change and as they dive deeper into different areas of expertise.

If we must be learning all the time, we should make our learning effective, and more importantly, fun.

<a id="ref-active_learning"></a>

## Active Learning

> <a id="ref-idm45637751338360"></a><a id="ref-idm45637751336936"></a><em>I am convinced that the best learning takes place when the learner takes charge.</em>
>
> Seymour Papert

Seymour Papert, the inventor of the Logo programming language and the inspiration for Lego Mindstorms, said that learning was “building knowledge structures,” and that this works best when the learner is creating something. He also said that learning through play doesn’t mean that the material being learned is easy; it means it’s engaging. In Seymour Papert’s studies, learners called their learning fun because it was hard.

<a id="ref-ch20.html2"></a>Trying to solve problems, either successfully or unsuccessfully, and receiving timely feedback seems to be key to the learning process. Games are ideal for this.

> <a id="ref-idm45637751332152"></a>
>
> ## Chess Is One of the Oldest Educational Games
>
> This isn’t a new idea. Chess is said to have originated over a millennium ago as a way to teach strategy to noblemen.
>
> <a id="ref-idm45637751329800"></a><em>Kriegsspiel</em> (which means “wargame” in German) was a system created in 1812 to train officers in the Prussian and German armies. It is a role-playing game, with a grid, gaming pieces and dice, and ways to simulate fog of war and communication difficulties. Players on either side act as commanders, and a gamemaster acts as umpire and decides the effects of player action.
>
> Games are still used in education today. <a id="ref-idm45637751327256"></a>In March 2017, the CIA showed some of its internal training board games at SXSW.<sup><a id="ref-idm45637751325032-marker"></a>[1](#ref-idm45637751325032)</sup> The games are designed to encourage problem solving and collaboration. One, designed by Ruhnke, is designed to teach players about the political situation in Afghanistan, and he believes it gives players a much more nuanced mental model of the issues in the region than just reading briefs.

There are lots of examples of games in computing education in recent times, including [<em>Regex Golf</em>](https://alf.nu/RegexGolf), in which players write regular expressions to match given inputs accurately, and [<em>Deadlock Empire</em>](http://deadlockempire.github.io), in which the players attempt to reveal concurrency problems by acting as a scheduler.

Games are effective learning tools because people enjoy them. They are a way to get effortlessly into a flow without fear of failure posing a distraction. They can be social. They have inbuilt and instant feedback, and they have rewards or scoring systems when players get things right. These are all great features of any learning experience.

Other forms of active learning exist. Tutorials and discussion groups are a common example. These sorts of learning structures don’t have scores and levels like games do, but they do include active and creative engagement with the material, and feedback should come from tutors and students in the group.

<a id="ref-active_learning_example_wheel_of_misfortu"></a>

### Active Learning Example: Wheel of Misfortune

<a id="ref-idm45637751318568"></a><a id="ref-idm45637751317480"></a><a id="ref-idm45637751316120"></a><em>Wheel of Misfortune</em> is one of the best training tools we at Google have for getting new SREs, or SREs new to a system, up to speed. And it’s a game—basically, a role-playing game. There’s no board, or simulator, or any equipment needed (although a laptop and a whiteboard usually come in handy).

<em>Wheel of Misfortune</em> starts out with a gamesmaster and a team member playing the on-call engineer. The gamesmaster describes some event happening to the on-caller, generally a page or maybe some escalation from another team. The engineer playing the on-caller then responds as they would in a real situation, mitigating, root-causing, fixing the issue, and escalating, as required. The gamesmaster acts as an oracle and will answer the on-caller’s questions about what the monitoring, logging, and so on would show.

This is a deceptively simple but incredibly valuable exercise for everyone involved. As the gamesmaster, you generally spend some time beforehand getting your scenario ready, and you need to have thought it through in considerable detail before you put it to your colleagues. As the engineer playing the on-caller, or as another colleague observing, you likewise learn about your system’s behavior, and also about its monitoring, any recovery tools, points of escalation, and so on.

There are also skills to be learned, like techniques for troubleshooting and root-cause analysis as well as incident management. <em>Wheel of Misfortune</em> is a great way to practice these in a low-risk and (relatively) low-pressure environment.

We take <em>Wheel of Misfortune</em> so seriously that in the Dublin (Ireland) Google SRE building, we have a room that was specially designed for it. It has amphitheater-style seating, enough for the largest team or a set of related teams; a whiteboard, and a large screen. The best part is that we SREs got to name it: it’s called <a id="ref-idm45637751303544"></a>Kobayashi Maru, after the fictional no-win training exercise from <em>Star Trek</em> (and yes, it is styled as a starship bridge). Luckily, our <em>Wheel of Misfortune</em> exercises generally have a much happier ending than the Kobayashi Maru scenario does (usually it involves noting some action items to improve dashboards or playbooks and going for coffee, rather than the Klingons destroying your starship).

<a id="ref-active_learning_example_incident_manager"></a>

### Active Learning Example: Incident Manager (a Card Game)

<a id="ref-ch20.html3"></a><a id="ref-ch20.html4"></a><em>Incident Manager</em> is a card game that I’ve used as the [basis of workshops to teach incident management](https://landing.google.com/sre/book/chapters/managing-incidents.html) skills (it ran at SRECon Europe 2016 and I’ve run it within Google). Solid incident management practices can mean the difference between a minor outage and a prolonged and a major outage of the kind that hurts user trust. They are key to the success of any SRE team.

Incident management skills are about communication and coordination, and a separation of responsibilities. The difficult thing about incident management is that the techniques need to be applied during incidents, which are often stressful and confusing moments. The incident manager game was devised to give people practice in applying incident management in something approximating how dealing with production incidents can feel.

One common example of the sort of thing that can go wrong while responding to an incident is simply lack of structure—responders jump in, don’t coordinate or communicate with the rest of the organization, and collectively miss something vital, or all end up investigating the same potential root cause.

Another well-known incident response antipattern is when a junior member of a team sees a potential problem but isn’t confident enough to point it out. Worse, sometimes when one person does point out an issue, others might still ignore it. I have seen postmortems describing more than one serious outage that was unnecessarily prolonged because the correct answer was suggested but no one listened. Experience (as provided in this game) can help teach confidence, and it can also help people to learn to listen to other team members who might have valuable insights.

Like <em>Wheel of Misfortune</em>, <em>Incident Manager</em> presents a production system and an outage scenario, with a gamesmaster presiding. With a team that works together on a real service, you could use that service. Running this with mixed groups, I use a short system description for a distributed storage system that looks much like the [Google File System](https://research.google.com/archive/gfs.html) (GFS), including some notes about its monitoring and other deployment information.

Participants split into two teams (representing two shifts, Europe/Middle East/Asia \[EMEA\] and US, of an on-call rotation for the service suffering the outage) and are dealt playing cards. The cards add the structure of a game, which a <em>Wheel of Misfortune</em> session lacks. They also provide useful prompts about the incident management process—their real purpose. The scenario adds the sorts of distraction from incident management processes that a real production incident does.

There are four card types: basic rules, roles, keepers, and actions, all shown in [Figure 20-1](#ref-cards_from_the_incident_manager_game).

<a id="ref-cards_from_the_incident_manager_game"></a>

![Cards from the Incident Manager game](assets/ssre_2001.png)

<em>Figure 20-1. Cards from the Incident Manager game</em>

Here are the basic rules:

- Your team is collaborating to solve an incident, which will be described by the facilitator.
- The Incident Commander of the active shift (whichever is closest to the current location) plays first.
- If a player starts a turn with no cards in hand, they draw two.
- Each player may play one card per turn. On drawing a PLAY NOW card, the player must play it.

Each player gets one role card, which they keep for the duration of the game. As in real incident management situations, roles come with responsibilities and with special powers. Each role card belongs either to an EMEA or US shift. The gamesmaster removes responder cards from the deck as needed to ensure that each shift has critical lead roles staffed.

Here are the roles:

**<dfn>Incident commander (IC)</dfn>**

The IC is the final authority on all decisions. You can veto any action taken by another player.

The IC can take one action of their choice each round, subject to the facilitator’s approval (no action card required).

**<dfn>Planning lead</dfn>**

The planning lead tracks the status of the incident, including actions taken, efforts under way, and anything that might need to be done later (for instance, undoing mitigation efforts).

You can check and reorder the next five cards in the deck each turn.

**<dfn>Operations lead</dfn>**

The operations lead coordinates responders, making sure that efforts are not duplicated.

You can check any one piece of monitoring or logging each turn (no action card required).

**<dfn>Communications lead</dfn>**

You are responsible for updating any affected teams or external users about the status of this incident.

You can communicate with users or escalate internally to another team or a business owner each turn (no action card required).

**<dfn>Responder</dfn>**

The responder has no special abilities.

Yours is but to contribute to the effort as your cards allow and as the IC thinks best.

As in real life, the incident commander should start an incident document describing the progress toward resolving the “incident” (this could be a shared document or a whiteboard/flipchart).

Each player on the active shift takes a turn, as described by the basic rules. They draw action cards—some of these can be kept, but some must be played immediately. The actions are the sort of things that might happen during an incident—some of these are helpful and some are not.

Here are some examples of actions:

- Check monitoring
- Query a running process
- Query logs for a given job
- Roll back a process
- Modify load-balancing configurations
- Develop a new utility or script (the facilitator decides how many turns this will require, and the player who plays this will be out of the game for that number of turns)
- Modify a job (change flags, number of instances, etc.)
- Bug fix, cherry-pick and roll-out—again, requires a number of turns to be decided by the facilitator
- Escalate to developers (played by the facilitator)—the player who plays this loses a number of subsequent turns depending on how well the facilitator feels the SRE team did on investigating the situation before escalating
- Escalate to business owners (for an answer about any decision impacting users)

Here are some examples of PLAY NOW cards:

- Shift change: active shift loses all their cards; the other shift takes over
- An unspecified terrible thing happens (the gamesmaster decides)
- Noisy alerting: paged for an irrelevant minor problem, lose a turn
- Interfering executive: communications lead misses their next turn dealing with it (also a planning lead variant)
- Engineers not involved in the incident response overload your monitoring: lose all your monitoring check cards

This game teaches incident management skills quickly, without being dull (and really, very little is duller than sitting through a bunch of slides about processes). Here, people get to actually use the process, with time and resource constraints like in a real incident. It builds confidence that they can use the incident management processes under stress. The cards reinforce real-world problems that arise in incident management (such as the interfering executives who can descend if communication isn’t good, or bystanders overloading monitoring if the operations lead isn’t coordinating who is working on different tasks).

This game requires preparation to work well. It won’t work well if the group size is larger than around 12. The group also needs to have a shared understanding of the system that the game is based on, either because it’s their actual system or via a description. Like <em>Wheel of Misfortune</em>, it needs careful preparation of the scenarios by the gamesmaster, so that the gamesmaster can answer the questions that players will ask about system behavior. You should also organize props, like a shared incident document, ahead of time<a id="ref-idm45637751250264"></a><a id="ref-idm45637751241944"></a>.<a id="ref-idm45637751251544"></a>

<a id="ref-active_learning_example_sre_classroom"></a>

### Active Learning Example: SRE Classroom

<a id="ref-idm45637751249352"></a><a id="ref-idm45637751248008"></a>SRE Classroom isn’t a game. It’s a workshop that a number of Google SREs (including me) have been running since 2012. We’ve run it at many public conferences (including [USENIX LISA](https://www.usenix.org/blog/non-abstract-large-system-design-sysadmins), USENIX SREcon, O’Reilly Velocity, and FLOSS UK) and we’ve run it by invitation at Google offices. It has been run in two formats: half day, with only design exercises, and as a full day, which includes some talks.

SRE Classroom is intended to teach people how to do practical distributed systems design and basic capacity planning. This is quite an ambitious thing; it’s a complex area of practice, and people attend with radically different levels of experience.

I’m one of the very few SREs who have been on both sides of the fence for this particular event. Before I joined Google I attended one of the very first versions of this workshop, at the Google office in London in 2012. After I started at Google, I was quite active in updating the content of the workshop along with several others, and I taught it many times. Recently, I developed a more in-depth version of it (it’s around three days long if run continuously) for new Google SREs without systems design experience, or for non-SRE Googlers who are interested in joining SRE.

In the workshop, we throw the participants in at the deep end of the pool, to sink or swim. At the beginning of the workshop we split the participants into groups of around five, each group having a facilitator. They get a problem statement and some nonfunctional requirements around scale and resilience to failure. These scaling and resilience requirements are really the heart of the problem. One of our problems uses business logic that is as simple as a SQL join, but the system being designed must scale to roughly the number of page views that Google serves daily—which is a lot!

Then, each team is asked to design the system and to come up with some initial capacity estimates for the hardware needed to run it. At the end, we run through a design that meets the goals and then discuss.

Teams work together on the design. The facilitator’s job isn’t to give answers. The facilitator’s job is to clarify anything in the problem that isn’t clear, to help the team by asking the right questions when needed to avoid spending too much time down rabbit holes, and to make sure that no one person is dominating the conversation. The team does the work together, because what we are trying to do is to develop their ability to design distributed systems (and that is not quite the same thing as coming up with a correct design for this particular system). In many ways, it doesn’t really matter if the team actually gets all the way to the “correct” answer. The process is the point. What really matters is that people have spent time wrestling with the problems and thinking about the trade-offs that different solutions imply.

As I mentioned earlier, I’ve been on the nonteaching side of the fence as well, and it is in some ways hard work. But my experience of it, as both learner and teacher, is that it’s possible to lose yourself in the work so deeply that you and your team will entirely lose track of time working and discussing the problems. Like Seymour Papert’s students, they find that it is fun because it is hard. The large majority of those who have attended have enjoyed it and found it useful (as reported on post-session surveys). Participants are certainly significantly more skilled and confident at systems design and capacity estimation at the end of the workshop. Only a small minority of students (low single-digit percentages) strongly disliked the active learning experience. Those participants tended to be people who wanted to sit back and let someone read slides to them rather than learning through experience.

This sort of exercise is also quite an effective way of learning the reasons for the architecture of a system. We’ve used different system designs as the basis of this workshop at different times, but one we’ve used quite often is <a id="ref-idm45637751240840"></a>[Photon](https://research.google.com/pubs/pub41318.html), a log-joining pipeline. The reason we like using this one is that for most workshop attendees, it’s different from the sorts of systems they work on day to day, so it’s more of a challenge. Photon is a fairly complicated beast—I was on the SRE team that owned the service. I noticed that going through an exercise like the SRE Classroom workshop yields a much deeper and better understanding of Photon than just reading about it or watching someone talk about it. Putting in the effort to wrestle with the problems yourself really works. This really pays dividends when you are an SRE and trying to figure out the latest failure mode that your system is currently exhibiting.

This is a technique I use myself now when I need to learn a new system: first figure out the functional and nonfunctional requirements, then sketch a design myself, and only then read about how the system actually works. Regardless of whether what I came up with was close to reality, I find I understand its constraints and trade-offs much faster than I can just by learning about it passively. It takes longer, but in many cases the time investment is well worth it.

If your team is taking on a new service, or using a new piece of infrastructure, you can do this sort of thing with your entire team, a whiteboard, and a little preparation, and it’s a lot more fun than sitting through a presentation. The downside of it is that it’s not a great technique for remote teams; being in a room together really helps.

<a id="ref-costs_of_failing_to_learn"></a>

## The Costs of Failing to Learn

<a id="ref-idm45637751244632"></a>SRE teams are sometimes going to learn things the hard way. We might cause or extend an outage. Much worse, we might cause a security breach; we might lose user data. Production problems are going to bite us sometimes, but it’s a very, very expensive way to learn and we can’t afford to repeat the lesson. We need to do better. SRE organizations must therefore be training and learning organizations.

There are other tangible costs to any SRE organization that isn’t a good training organization. The first cost is a longer time for new hires or for those switching between teams to become productive. In larger organizations with multiple SRE teams, you might also find less cohesion between SRE teams. If they don’t share a common training and learning system and share knowledge, teams will diverge in their mindset, techniques, and approaches to the job. Teams are likely to create or adopt different tools and processes for the same purpose, increasing development cost and adding barriers for those switching between teams.

SRE teams that can’t share knowledge won’t work as effectively with other non-SRE engineering teams in their organization. SRE teams are, in effect, constantly training development teams and their own junior members about good production practices. They do this via design reviews, launch readiness reviews, postmortems, and maybe other avenues like formal training or rotations working with the SRE team.

Another major cost for SRE teams who aren’t strong in training is that newer team members who aren’t confident in their skills and in their knowledge of their service can find themselves under increased stress, particularly when they are on call. This is a major risk factor for burnout, and it’s awful for team effectiveness and morale. Furthermore, a burned-out SRE team is a far less effective SRE team, and that can pose an existential risk to the entire enterprise. We owe it to ourselves and our teams to be good at both teaching and learning.

SRE teams that don’t learn and don’t teach are ineffective. Learning and teaching are therefore core SRE skills; but they’re skills in which many of us aren’t specifically trained. They’re also skills that most of us don’t really think about as being vital to SRE.

In recent years, we have explicitly added teaching and education to the SRE job description at Google in order to recognize that it should be one of core competencies.

<a id="ref-learning_habits_of_effective_sre_teams"></a>

## Learning Habits of Effective SRE Teams

<a id="ref-ch20.html5"></a><a id="ref-ch20.html6"></a>Learning isn’t only about onboarding new team members or services. Effective SRE teams incorporate learning into their regular working practices. The two most widespread learning habits for SRE teams are regular production meetings and postmortem incident analysis. It is very difficult to run a large and complex service reliably without implementing both of these practices.

<a id="ref-production_meetings"></a>

### Production Meetings

<a id="ref-idm45637751212904"></a><a id="ref-idm45637751216696"></a>You can view a weekly production meeting, in which developers and SREs [meet to discuss the state of their service](https://landing.google.com/sre/book/chapters/communication-and-collaboration.html), partly as a process of learning. The team as a whole learns new things about how the service is performing and what problems are occurring. Individuals on the team usually learn some new things about how the service operates, too. Most well-run production meetings tend to spawn sets of follow-up actions that require people to go and find answers that weren’t known during the meeting.

There are a couple of ways to maximize the value of your production meeting as an active learning opportunity.

For engineers new to the team, consider having them keep a list of anything that comes up in the production meeting that isn’t clear to them. In most organizations, the new engineer should have a team member designated as a mentor to help them get up to speed. After each production meeting, that mentor can explain items noted from the production meeting to the new engineer. This is also a good opportunity to make sure your team documentation is up to date.

When issues arising in the production meeting are not clear to experienced members of the team, another learning opportunity presents itself. One engineer (either someone who does understand the issue or who is tasked to research it) can bring the knowledge back to the rest of the team, perhaps during the next production meeting. These sorts of poorly understood corners of your systems are also among the best sources of ideas for your <em>Wheel of Misfortune</em> sessions.

<a id="ref-postmortems-id00016"></a>

### Postmortems

<a id="ref-idm45637751233080"></a><a id="ref-idm45637751203832"></a>Postmortems are another great (if sometimes expensive) learning opportunity. Both the process of writing them and the final artifacts are really valuable for learning curious corners of your systems and technologies (as well as for the headline purpose of actually avoiding repeating the incident).

Postmortems, however, are not very active in and of themselves. You can activate them, though.

I set up a postmortem reading club as a key avenue for a number of closely related SRE teams to share understanding about the systems we run. Every fortnight we choose the most interesting postmortem from the recent past, and we have a semi-structured discussion. There is a rotating chairperson, whose responsibility is to lead the discussion and keep notes. We generally use a whiteboard to describe the sequence of events to everyone’s satisfaction, drawing on the knowledge of the people in the room to fill in any blanks or required context. When that is complete, we look at action items, again drawing on the collective wisdom of the room to add meaning.

Attending one of these sessions is a much richer learning experience than simply reading a document.

Operations reviews are a lighter-hearted incarnation of the same sort of idea—pager-carriers and on-call people of all varieties come together for sociable and humorous discussions of recent problems and outages. Frequently at Google, we encourage attendance at such events with bribes such as cake. Expensing the weekly ops review donuts might be one of the best financial investments an SRE manager can make in their team’s development.<a id="ref-idm45637751207512"></a><a id="ref-idm45637751200552"></a>

<a id="ref-call_to_action_ditch_the_boring_slides"></a>

## A Call to Action: Ditch the Boring Slides

In this chapter, I’ve talked about a variety of ways that I and other Googlers have used active methods to teach and learn. You can apply these sorts of techniques to your own team’s tools, systems, and processes, too.

There is almost nothing more critical to the success of any SRE team than the ability of its members to learn. Active learning methods are among the most effective (and often the most engaging and fun) ways of achieving that. So, why not ditch the slides and use some of these techniques next time you need to run some kind of training?<a id="ref-idm45637751195784"></a><a id="ref-idm45637751194232"></a>

<a id="ref-idm45637751197816"></a>

## Bio

Laura Nolan taught herself to program in her teens, did a CS degree, and worked as a developer and as a software performance engineer before joining Google SRE in early 2013. At Google, she worked mainly on large data processing pipelines and the network, so all tubes basically. She was co-chair of USENIX’s SREcon EMEA conference in 2017 and 2018.

## Notes

<a id="ref-idm45637751325032"></a><sup>[1](#ref-idm45637751325032-marker)</sup> [“The CIA Is Training Its Officers With D&amp;D-Style Tabletop RPGs”](http://io9.gizmodo.com/the-cia-is-training-its-officers-with-d-d-style-tableto-1793295549) by Beth Elderkin and [“Why the CIA uses board games to train its officers”](http://money.cnn.com/2017/03/13/technology/cia-board-games-training/) by Selena Larson.
