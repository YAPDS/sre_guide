{
  "title": "第 29 章　走出职业倦怠",
  "heading": "第 29 章　走出职业倦怠",
  "weight": 38,
  "translationKey": "seeking-sre/29-beyond-burnout",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch29.html",
  "previous": "28-sre-cognitive-work",
  "following": "30-against-on-call-a-polemic"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 29. Beyond Burnout
-->

<!-- English original
<a id="ref-beyond_burnout"></a>
-->

<a id="ref-beyond_burnout"></a>

<!-- English original
<em>James Meickle, Quantopian</em>
-->

<em>James Meickle，昆托比</em>

<!-- English original
> <a id="ref-ch29.html0"></a><a id="ref-ch29.html1"></a><a id="ref-ch29.html2"></a><strong>Content warning:</strong> <em>This chapter discusses mental disorders and their impact on life and work. Topics covered include medication and the medical system, coercive treatment, slurs, crisis, and laws and the legal system.</em>
>
> <em>Please note that I am not a mental healthcare professional, nor am I a lawyer or an expert in employment law. This chapter reflects my own analysis and opinions based on my own extensive research and experience. My goal is to inspire thought, dialog, and appropriate action. You need to assess whether the strategies and suggestions in this article fit your situation. Depending on where you are doing business, and the nature of your work, some of the strategies and suggestions described in this article might not comply with the laws that apply to you. If you are interested in implementing any of these suggestions or strategies, in addition to making sure that they are right for your organization, you should consult a diversity and inclusion professional with sufficient expertise to ensure that your inclusivity initiatives comply with applicable law</em>.
-->

> <a id="ref-ch29.html0"></a><a id="ref-ch29.html1"></a><a id="ref-ch29.html2"></a><strong>内容警告：</strong> <em>本章讨论了精神障碍及其对生活和工作的影响。涵盖的主题包括药物和医疗系统、强制治疗、诽谤、危机和法律和法律制度。</em>
>
> <em>请注意，我不是精神保健专业人员，也不是律师或就业法专家。本章反映了我自己的分析和观点，基于我自己广泛的研究和经验。我的目标是激发思想、对话和适当的行动。您需要评估本文中的策略和建议是否适合您的情况。根据您在哪里开展业务以及您的工作性质，本文中描述的一些策略和建议可能不符合适用于您的法律。如果您有兴趣实施这些建议或策略中的任何一个，除了确保它们适合您的组织外，您还应该咨询具有足够专业知识的多元化和包容性专业人员，以确保您的包容性计划符合适用法律</em>。

<!-- English original
Decades of research have highlighted many ways in which our jobs, as well as the broader system of capitalism, make us all sicker. There are well-documented physical impacts from sedentary workplaces, open office plans, and even artificial lighting. Psychologists agree that these unnatural working conditions also directly harm our mental health, as do the psychological demands of the modern workplace, such as frequent interruptions or performing emotional labor<sup><a id="ref-ch29fn1-marker"></a>[1](#ref-ch29fn1)</sup> for coworkers and customers.
-->

数十年的研究强调了我们的工作以及更广泛的资本主义制度使我们所有人都病情恶化的许多方式。久坐不动的工作场所、开放式办公室计划甚至人工照明都会产生有据可查的物理影响。心理学家一致认为，这些不自然的工作条件也会直接损害我们的心理健康，现代工作场所的心理需求，例如对同事和客户的频繁中断或进行情绪劳动<sup><a id="ref-ch29fn1-marker"></a>[1](#ref-ch29fn1)</sup>。

<!-- English original
<a id="ref-idm45637749279256"></a>SRE wouldn’t exist in its present form without human-factors research. The discipline has been defined by findings from psychology, industrial accident analysis and prevention, cybernetics, and many other fields. This research has helped SREs converge on an understanding that all human operators are fallible, that blaming or shaming them doesn’t lead to improvements, and that truly resilient systems must be built in ways that respect human limits.
-->

<a id="ref-idm45637749279256"></a>如果没有人为因素研究，SRE 就不会以目前的形式存在。该学科的定义是心理学、工业事故分析和预防、控制论和许多其他领域的研究结果。这项研究帮助 SRE 融合了一种理解，即所有人类操作员都是容易犯错的，指责或羞辱他们不会带来改进，真正的弹性系统必须以尊重人类限制的方式构建。

<!-- English original
Discussing and managing these limitations is considered an SRE best practice, and conferences frequently feature presentations about topics like burnout or hero culture that provide a blueprint for building more sustainable team cultures.<sup><a id="ref-ch29fn2-marker"></a>[2](#ref-ch29fn2)</sup> Not all companies have adopted these best practices yet, but it has been heartening to see so many SREs working to build a culture that values mental health. I’m proud to work in an industry in which some of my most technically respected colleagues are also some of the most confident voices in support of a cultural shift toward sustainability and caring.
-->

讨论和管理这些限制被认为是 SRE 的最佳实践，会议经常介绍有关倦怠或英雄文化等主题的演示文稿，这些主题为建立更可持续的团队文化提供了蓝图。<sup><a id="ref-ch29fn2-marker"></a>[2](#ref-ch29fn2)</sup> 并非所有公司都采用了这些最佳实践，但看到这么多 SRE 努力建立一种重视心理健康的文化，这令人振奋。我很自豪能在一个行业中工作，在这个行业中，我的一些最受技术尊敬的同事也是支持文化向可持续性和关怀的文化转变的最自信的声音。

<!-- English original
> <a id="ref-what_is_mental_healthquestion_mark"></a>
>
> **What Is Mental Health?**
>
> <a id="ref-idm45637749287928"></a>Within this chapter, I use the term “mental health” to describe the overall state of your mind and emotions. It refers to your general condition of well-being, rather than any specific diagnosis. You can be in poor mental health without any disorder or diagnosis. And having a mental disorder does not by itself indicate poor mental health. Your mental health can be impacted by any diagnoses, but also by your stress, personal life, and coping strategies.
-->

> <a id="ref-what_is_mental_healthquestion_mark"></a>
>
> **什么是心理健康？**
>
> <a id="ref-idm45637749287928"></a>在本章中，我使用“心理健康”一词来描述您的整体思想和情绪状态。它指的是您的一般健康状况，而不是任何特定的诊断。在没有任何障碍或诊断的情况下，您的心理健康状况可能很差。患有精神障碍本身并不表明心理健康状况不佳。您的心理健康可能会受到任何诊断的影响，但也会受到您的压力、个人生活和应对策略的影响。

<!-- English original
Unfortunately, many SRE best practices implicitly treat job duties (such as pages or toil) as the primary stressor that needs managing. These recommendations tend to assume that, if only enough unpleasant work could be automated or improved, perhaps everyone could have great mental health in the workplace. That might sound very far away indeed for SREs with mental disorders, who have typically lived with them before their current jobs and likely will after. Discussions about mental health as a workplace goal are powerful and necessary, but they’re also incomplete when they’re held without consideration for the specific needs of people with mental disorders.
-->

不幸的是，许多 SRE 最佳实践隐含地将工作职责（例如寻呼机告警或琐碎事务）视为需要管理的主要压力源。这些建议倾向于假设，如果只有足够多的不愉快的工作可以自动化或改进，也许每个人都可以在工作场所拥有良好的心理健康。对于患有精神障碍的 SRE 来说，这听起来确实很遥远，他们通常在目前的工作之前与他们住在一起，并且很可能会在之后。将心理健康作为工作场所目标的讨论是强大且必要的，但当它们被关押时，它们也是不完整的，而不考虑精神障碍患者的特定需求。

<!-- English original
This chapter guides you through refactoring your SRE organization to be more inclusive of people with mental disorders. I begin by providing a working definition of mental disorders to use throughout the chapter. With that in hand, I explain why mental disorders are an important part of any inclusivity initiative, and why high-performing SRE teams need to allow every member to be their whole self. I close out the chapter with inclusivity recommendations (and antipatterns) for each stage of the employee life cycle, as well as resources for further reading.
-->

本章将指导您重构您的 SRE 组织，使其更具包容精神障碍患者。我首先提供整个章节中使用的精神障碍的有效定义。有了这一点，我解释了为什么精神障碍是任何包容性倡议的重要组成部分，以及为什么高绩效的 SRE 团队需要让每个成员都成为他们的整体。我为员工生命周期的每个阶段以及进一步阅读的资源提供了包容性建议（和反模式）来结束本章。

<!-- English original
<a id="ref-defining_mental_disorders"></a>
-->

<a id="ref-defining_mental_disorders"></a>

<!-- English original
## Defining Mental Disorders
-->

## 界定精神障碍

<!-- English original
<a id="ref-idm45637749271144"></a>In this chapter, I use the term “mental disorder” as a catch-all that includes both mental illnesses and neurodevelopmental disorders.<sup><a id="ref-ch29fn3-marker"></a>[3](#ref-ch29fn3)</sup> These terms aren’t unanimous even among practitioners, so I define them, too.
-->

<a id="ref-idm45637749271144"></a>在本章中，我使用“精神障碍”一词作为包括精神疾病和神经发育障碍的包罗万象。<sup><a id="ref-ch29fn3-marker"></a>[3](#ref-ch29fn3)</sup> 这些术语即使在从业者中也不是一致的，所以我也定义了它们。

<!-- English original
Mental illnesses are changes in thinking, emotion, or behavior that result in distress or difficulty in life. They often occur in adolescence through early adulthood but can do so at any age. Mental illnesses have highly varied severity and prognosis and can range from intermittent episodes to lifelong conditions. Major depressive disorder, generalized anxiety disorder, bipolar disorder, and eating disorders are examples of common mental illnesses.
-->

精神疾病是思维、情绪或行为的变化，导致生活中的痛苦或困难。它们通常发生在青春期到成年早期，但可以在任何年龄发生。精神疾病的严重程度和预后各不相同，范围从间歇性发作到终身疾病。重度抑郁症、广泛性焦虑症、双相情感障碍和饮食失调是常见精神疾病的例子。

<!-- English original
What’s not a mental illness? Short-lived reactions to work or life stressors, such as job burnout or grieving, are not mental illnesses. Neither are political views, or emotional reactions that are stressful but provoked or justified. Finally, “eccentric” behavior that doesn’t cause a person distress or harm the people around them is not considered a mental illness.
-->

什么不是精神疾病？对工作或生活压力源的短暂反应，例如工作倦怠或悲伤，不是精神疾病。政治观点或情绪反应也不是有压力但被激怒或有道理的。最后，不给周围的人造成痛苦或伤害他们的“古怪”行为不被视为精神疾病。

<!-- English original
Neurodevelopmental disorders are deficits in cognition or memory that relate to specific brain processes or regions, which are often present from infancy. A disorder might manifest as one highly specific deficit or a range of affected abilities. Many neurodevelopmental disorders are compatible with a high quality of life, and people who live with them often suffer only when society is reluctant to make appropriate accommodations. Learning disorders, autism, and attention-deficit/hyperactivity disorder (ADHD) fit into this category.
-->

神经发育障碍是与特定大脑过程或区域相关的认知或记忆缺陷，这些过程或区域通常来自婴儿期。一种疾病可能表现为一种高度特异性的缺陷或一系列受影响的能力。许多神经发育障碍与高质量的生活相容，与他们一起生活的人只有在社会不愿做出适当的便利时才会遭受痛苦。学习障碍、自闭症和注意力缺陷/多动障碍 (ADHD) 属于这一类。

<!-- English original
Mental illnesses and neurodevelopmental disorders have very dissimilar etiology and prognosis, but within the context of the workplace it makes sense to talk about them collectively as mental disorders. Both categories of conditions can result in similar symptoms, which means that people living with them might require similar accommodations. Unfortunately, people with mental illnesses and people with neurodevelopmental disorders are also united by having to struggle for equal treatment in the face of discrimination.
-->

精神疾病和神经发育障碍具有非常不同的病因和预后，但在工作场所的背景下，将它们作为精神障碍集体谈论是有意义的。这两类情况都会导致类似的症状，这意味着与它们一起生活的人可能需要类似的住宿条件。不幸的是，患有精神疾病的人和患有神经发育障碍的人在面对歧视时不得不为平等对待而奋斗。

<!-- English original
At any point in time, approximately 25% of people have one or more diagnosable mental disorders.<sup><a id="ref-ch29fn4-marker"></a>[4](#ref-ch29fn4)</sup> Approximately 50% of people will meet the criteria for one or more mental disorders at some point during their lives. Poor accessibility of mental health services means that many will never receive diagnosis or treatment of their symptoms.
-->

在任何时间点，大约 25% 的人患有一种或多种可诊断的精神障碍。<sup><a id="ref-ch29fn4-marker"></a>[4](#ref-ch29fn4)</sup> 大约 50% 的人会在其一生中的某个时候满足一种或多种精神障碍的标准。心理健康服务的可及性差意味着许多人永远不会接受其症状的诊断或治疗。

<!-- English original
<a id="ref-mental_disorders_are_missing_from_the_div"></a>
-->

<a id="ref-mental_disorders_are_missing_from_the_div"></a>

<!-- English original
## Mental Disorders Are Missing from the Diversity Conversation
-->

## 多元化讨论中被忽略的精神障碍

<!-- English original
<a id="ref-idm45637749268376"></a>More people in the United States will have a mental disorder in their lives than will have cancer,<sup><a id="ref-ch29fn5-marker"></a>[5](#ref-ch29fn5)</sup> yet people with mental disorders are one of the most stigmatized groups in America. Employment discrimination against Americans with mental disorders is largely illegal, but still encouraged by a culture that jokes about “not dating crazy”<sup><a id="ref-ch29fn6-marker"></a>[6](#ref-ch29fn6)</sup> and horror films about asylum escapees. It’s therefore unsurprising that mental disorders are concentrated among poor people, and that poverty is concentrated among people with mental disorders. People with severe<sup><a id="ref-ch29fn7-marker"></a>[7](#ref-ch29fn7)</sup> mental disorders (such as schizophrenia or borderline personality disorder) are almost absent from public life due in part to the intense stigmatization of these diagnoses. For people with mental disorders, there is an inclusivity crisis—not just in tech, but everywhere.
-->

<a id="ref-idm45637749268376"></a>美国的人在生活中将患有精神障碍的人数多于癌症，<sup><a id="ref-ch29fn5-marker"></a>[5](#ref-ch29fn5)</sup> 然而，患有精神障碍的人是美国最受污名化的群体之一。对患有精神障碍的美国人的就业歧视在很大程度上是非法的，但仍然受到一种关于“不疯狂约会”<sup><a id="ref-ch29fn6-marker"></a>[6](#ref-ch29fn6)</sup> 和关于庇护逃亡的恐怖电影的笑话的鼓舞。因此，精神障碍集中在穷人中并不奇怪，贫困集中在有精神障碍的人中。患有严重<sup><a id="ref-ch29fn7-marker"></a>[7](#ref-ch29fn7)</sup> 精神障碍的人（例如精神分裂症或边缘性人格障碍）几乎没有出现在公共生活中，部分原因是这些诊断的严重污名化。对于患有精神障碍的人来说，存在包容性危机——不仅在科技领域，而且在任何地方。

<!-- English original
Because people with mental disorders often face significant interpersonal and systemic discrimination, it’s unsurprising that most will choose to hide their status when they have the option to do so. Far too few feel able to discuss these conditions with their friends and family, and even fewer will opt to disclose them in a workplace where they might face retaliation. With so few visible data points, it can be hard to even notice larger discriminatory trends, leaving mental disorders as a hidden inclusivity problem in engineering.
-->

因为患有精神障碍的人经常面临严重的人际交往和系统性歧视，因此大多数人会在有选择权的情况下选择隐藏自己的身份也就不足为奇了。很少有人觉得能够与他们的朋友和家人讨论这些情况，甚至很少有人选择在他们可能面临报复的工作场所披露这些情况。由于数据点如此之少，甚至很难注意到更大的歧视性趋势，将精神障碍作为工程中隐藏的包容性问题。

<!-- English original
Mental disorders are also important to the diversity conversation because they can so readily intersect with other identities that have struggled to reach parity in engineering. Women tend to be diagnosed with mental illnesses more often, and with different proportions of diagnoses.<sup><a id="ref-ch29fn8-marker"></a>[8](#ref-ch29fn8)</sup> Race has a dramatic impact on availability of care, especially as it pertains to difficulties in obtaining care that is culturally sensitive and appropriate. <a id="ref-idm45637749254408"></a>LGBTQ+ people face rates of mental illness up to three times as high as the general population due to intense stigmatization that often starts in childhood and is frequently perpetuated by their own families.
-->

精神障碍对多样性对话也很重要，因为它们很容易与其他在工程中难以达到平等的身份相交。女性往往被更频繁地被诊断出患有精神疾病，并且具有不同比例的诊断。<sup><a id="ref-ch29fn8-marker"></a>[8](#ref-ch29fn8)</sup> 种族对护理的可用性有巨大的影响，特别是因为它与获得文化敏感和适当的护理的困难有关。<a id="ref-idm45637749254408"></a>LGBTQ+ 人的精神疾病发病率是普通人群的三倍，因为这种污名化通常始于童年时期，并且经常由他们自己的家人长期存在。

<!-- English original
But just how pervasive is a lack of inclusion for SREs with mental disorders? In my experience, most engineering managers are not aware of <em>any</em> employees with mental disorders. Given the numbers presented earlier, this is quite improbable. What is the most likely explanation for that gap between perception and reality? The best case is that engineering culture hasn’t made engineers feel comfortable talking about their disorders. I describe this as the best case because the alternative is even worse: engineers with mental disorders are finding it challenging to get or stay employed.
-->

但是，精神障碍缺乏包容性到底有多普遍？根据我的经验，大多数工程经理都不知道 <em>任何</em> 有精神障碍的员工。鉴于前面给出的数字，这是非常不可能的。对感知与现实之间的差距最有可能的解释是什么？最好的情况是，工程文化并没有让工程师们对谈论他们的疾病感到自在。我将此描述为最好的情况，因为替代方案更糟：患有精神障碍的工程师发现获得或继续工作具有挑战性。

<!-- English original
<a id="ref-sanity_isnapostrophet_a_business_requirem"></a>
-->

<a id="ref-sanity_isnapostrophet_a_business_requirem"></a>

<!-- English original
## Sanity Isn’t a Business Requirement
-->

## 理智不是业务要求

<!-- English original
<a id="ref-idm45637749245368"></a>Discrimination against people with mental disorders is unfortunately quite real. People do not hide their mental disorders simply out of a personal sense of shame; they also choose to hide them because they know that there are economic consequences to letting their employer find out. Intense stigmatization both discourages hiring people with mental disorders and then encourages them to stay “closeted”<sup><a id="ref-ch29fn9-marker"></a>[9](#ref-ch29fn9)</sup> if they do manage to secure a position.
-->

<a id="ref-idm45637749245368"></a>不幸的是，对精神障碍患者的歧视是非常真实的。人们不会仅仅出于个人的羞耻感而隐藏他们的精神障碍；他们还选择隐藏它们，因为他们知道让雇主发现会产生经济后果。强烈的污名化既不鼓励雇佣患有精神障碍的人，然后鼓励他们保持“封闭”<sup><a id="ref-ch29fn9-marker"></a>[9](#ref-ch29fn9)</sup>，如果他们确实设法获得了一个职位。

<!-- English original
But sanity isn’t a business requirement. Mental disorders can affect workplace performance, but for most people with most mental disorders, this variation is much smaller in scale than what’s inherent to all humans. Most mental disorders are manageable chronic health conditions wholly compatible with SRE positions if the right support structures and team culture are in place. In fact, the ability to absorb people with different cognitive and emotional traits is a strong indicator of a healthy SRE team. Instead of expecting SREs with mental disorders to stay closeted and perform, SRE organizations should build a culture that unlearns stigma, actively includes, and makes accommodations.
-->

但理智不是业务要求。精神障碍会影响工作场所的表现，但对于大多数精神障碍的人来说，这种差异的规模远小于所有人的固有。如果正确的支持结构和团队文化到位，大多数精神障碍是完全符合 SRE 职位的慢性健康状况。事实上，吸收具有不同认知和情感特征的人的能力是健康 SRE 团队的有力指标。SRE 组织不应该期望患有精神障碍的 SRE 保持封闭和执行，而是应该建立一种消除污名、积极包括和适应的文化。

<!-- English original
What does stigma look like? People with mental disorders are often considered “unreliable.” If phrased as not being capable of working a “regular nine to five”: yes, they might not be. But that likely also applies to your employees who are raising children, managing chronic physical illnesses, or even just traveling for work. Inability to cope with flexible schedules indicates a rigid organization or an unhealthily low bus factor.<sup><a id="ref-ch29fn10-marker"></a>[10](#ref-ch29fn10)</sup> A healthy SRE team does not need 100% uptime from its SREs any more than a service needs 100% uptime from its servers.<sup><a id="ref-ch29fn11-marker"></a>[11](#ref-ch29fn11)</sup>
-->

耻辱是什么样子的？患有精神障碍的人通常被认为是“不可靠的”。如果被表述为无法“正常朝九到五”工作：是的，它们可能没有。但这也可能适用于您抚养孩子、管理慢性身体疾病甚至只是出差的员工。无法应对灵活的时间表表明严格的组织或不健康的低总线因素。<sup><a id="ref-ch29fn10-marker"></a>[10](#ref-ch29fn10)</sup> 一个健康的 SRE 团队不需要 SRE 的 100% 的正常运行时间，而不是服务需要 100% 的服务器正常运行时间。<sup><a id="ref-ch29fn11-marker"></a>[11](#ref-ch29fn11)</sup>

<!-- English original
Another common form of stigma is to assume that people with mental disorders can’t handle intellectually or emotionally challenging work. It’s true than an employee with ADHD might miss a step on a checklist, but the lack of automation is what made that business process fragile. Anything that requires a human brain to store information <em>will</em> fail eventually, whether that’s because of a mental disorder affecting concentration or because that brain’s owner is awake at 3 AM or hungry or has three other pager alerts firing. (Or all three.) Ultimately, <em>everyone</em> has cognitive and emotional limitations, and expecting flawless operators is a poor strategy for success.
-->

另一种常见的耻辱形式是假设患有精神障碍的人无法处理智力或情感上的挑战性工作。确实，患有多动症的员工可能会错过清单上的一步，但缺乏自动化是使业务流程脆弱的原因。任何需要人脑存储信息 <em>的东西最终都会</em> 失败，无论是因为影响注意力的精神障碍，还是因为大脑的主人在凌晨 3 点醒着或饿了，或者有其他三个值班告警触发。（或所有三个。）最终，<em>每个人</em>都有认知和情感上的局限，期望完美的操作员是一个糟糕的成功策略。

<!-- English original
The most extreme form of stigmatization is to see people with mental disorders as prone to irrational or frightening behavior, such as emotional dysregulation or episodes of mania. This simply isn’t the everyday experience of most people with mental disorders. When it does occur, it is likely to be successfully treated as an acute health crisis. The mandate of SREs is to build reliable systems from unreliable components, and it’s not acceptable to build an SRE organization that fails when an employee experiences a medical emergency.
-->

最极端的污名化形式是将患有精神障碍的人视为容易出现非理性或可怕的行为，例如情绪失调或躁狂发作。这根本不是大多数精神障碍患者的日常经历。当它确实发生时，它很可能被成功地视为急性健康危机。SRE 的任务是从不可靠的组件构建可靠的系统，当员工遇到医疗紧急情况时，建立一个失败的 SRE 组织是不可接受的。

<!-- English original
<a id="ref-thoughts_and_prayers_arenapostrophet_scal"></a>
-->

<a id="ref-thoughts_and_prayers_arenapostrophet_scal"></a>

<!-- English original
## Thoughts and Prayers Aren’t Scalable
-->

## 光靠祝愿解决不了规模问题

<!-- English original
<a id="ref-idm45637749228584"></a>Ask around, and many or even most engineers will express their desire to support their colleagues with mental disorders. How can that be reconciled with the limited progress on inclusion? My take on this is that the most common strategies are some of the least effective.
-->

<a id="ref-idm45637749228584"></a>四处打听，许多甚至大多数工程师都会表达他们支持精神障碍同事的愿望。这与包容性的有限进展如何相协调？我对此的看法是，最常见的策略是一些效果最差的。

<!-- English original
Companies and foundations promote awareness campaigns for mental disorders, but increased attention always comes at a cost to something else. A few brave individuals publicly share their own experiences with mental disorders, but that doesn’t necessarily help people with different diagnoses. Many people speak out about ending stigma and stereotypes, but that won’t guarantee that all barriers to inclusion have been removed. Almost everyone agrees that discrimination against people with mental disorders is wrong and that they’d never do it, and yet it’s possible for a system to be discriminatory even when everyone taking part in it believes they’re against that outcome.
-->

公司和基金会促进对精神障碍的宣传活动，但更多的关注总是会付出代价。一些勇敢的人公开分享他们自己的精神障碍经历，但这并不一定能帮助有不同诊断的人。许多人说出结束污名和刻板印象，但这并不能保证所有的包容性障碍都已被消除。几乎每个人都同意，对精神障碍患者的歧视是错误的，他们永远不会这样做，但即使每个参与其中的人都认为自己反对这种结果，系统也可能具有歧视性。

<!-- English original
Ultimately, individualistic solutions cannot fully include people who have been excluded by systems. Caring a lot about people is one of the most beautiful ways to express humanity, but it isn’t inclusion—not by itself. Inclusion requires organizational change to remove exclusionary policies, barriers to access, and unintentional discrimination.
-->

最终，个人主义解决方案不能完全包括被系统排除的人。很多人关心人是表达人类的最美丽的方式之一，但它不是包容——不是本身。包容需要组织变革来消除排他性政策、访问障碍和无意歧视。

<!-- English original
As SREs, we spend our entire career thinking about systems, and we’re well aware that manual effort won’t scale. Let’s use our analysis skills on the right question: instead of “How can I support engineers with mental disorders,” let’s ask, “How can I make engineering workplaces more inclusive for people with mental disorders?”
-->

作为 SRE，我们整个职业生涯都在思考系统，我们很清楚人力工作不会扩大规模。让我们在正确的问题上使用我们的分析技能：而不是“我如何支持患有精神障碍的工程师”，让我们问，“我如何让工程工作场所对精神障碍患者更具包容性？”

<!-- English original
<a id="ref-full_stack_inclusivity"></a>
-->

<a id="ref-full_stack_inclusivity"></a>

<!-- English original
## Full-Stack Inclusivity
-->

## 全流程的包容性

<!-- English original
<a id="ref-ch29.html4"></a><a id="ref-ch29.html5"></a>The rest of this chapter is a deep dive into pro-inclusion patterns as well as a few antipatterns that you should make sure your SRE organization is avoiding. Every organization is structured differently, but there’s a convenient common thread to follow: the employee life cycle. For each stage of employment, I’ll suggest ways that your team can be more inclusive of people with mental disorders.
-->

<a id="ref-ch29.html4"></a><a id="ref-ch29.html5"></a>本章的其余部分是深入探讨支持包容模式以及一些反模式，您应该确保您的 SRE 组织正在避免。每个组织的结构都不同，但有一个方便的共同点：员工生命周期。对于每个就业阶段，我会建议您的团队更具包容性的精神障碍患者的方法。

<!-- English original
Some of these recommendations focus on not excluding people with mental disorders or exacerbating their symptoms, or, in other words, not being a hostile workplace. But a lack of workplace hostility is simply tolerance of someone despite their differences. Other recommendations will focus on making people with mental disorders feel included. Inclusion is the positive sense that someone is welcome because of who they are, which includes but is not limited to their differences.
-->

其中一些建议侧重于不排除精神障碍患者或加剧他们的症状，或者换句话说，不是一个充满敌意的工作场所。但缺乏工作场所的敌意只是对某人的包容，尽管他们存在分歧。其他建议将侧重于让精神障碍患者感到包容。包容是一种积极的感觉，即有人因为他们是谁而受到欢迎，这包括但不限于他们的差异。

<!-- English original
What every recommendation has in common is that it focuses on systemic change that you can push your team, organization, or company to make. Many of these recommendations take the form of policies that you can implement without reference to any specific person, before anyone asks for accommodations. That being said, you should also consider which interpersonal steps you can take on your own time, like learning more about specific mental disorders or changing how you communicate.
-->

每个建议的共同点是它侧重于系统性的变革，您可以推动您的团队、组织或公司做出。其中许多建议采用您可以在没有人参考任何特定人的情况下实施的政策形式，在任何人要求住宿之前。话虽如此，您还应该考虑可以在自己的时间上采取哪些人际关系步骤，例如了解更多有关特定精神障碍的信息或改变您的沟通方式。

<!-- English original
It’s important to note that most of these recommendations are <em>not</em> mine. I have compiled them from a variety of sources: governmental entities, professional diversity and inclusion specialists, neurodiversity self-advocates, activists for marginalized people, conference organizers and speakers, and so many more. The work that I have done to adapt these recommendations to an SRE workplace is inconsequential compared to the hard work that these organizations engage in every day to change minds and build a better world for everyone.
-->

重要的是要注意，这些建议中的大多数是 <em>不是</em> 的。我从各种来源汇编了它们：政府实体、专业多样性和包容性专家、神经多样性自我倡导者、边缘化人群的活动家、会议组织者和演讲者等等。与这些组织每天为改变想法和为每个人建立更美好的世界所做的辛勤工作相比，我为将这些建议调整到 SRE 工作场所所做的工作是无关紧要的。

<!-- English original
<a id="ref-application"></a>
-->

<a id="ref-application"></a>

<!-- English original
### Application
-->

### 求职申请

<!-- English original
<a id="ref-idm45637749232008"></a><a id="ref-idm45637749212520"></a>Applicant résumés are expected to leave a good first impression, but hiring managers rarely return the favor with well-crafted job postings. Solicit your entire team’s feedback when writing a new job posting, and make sure to free enough time in their schedule for them to meaningfully contribute. These few paragraphs might be the first time an applicant has heard of your company, after all!
-->

<a id="ref-idm45637749232008"></a><a id="ref-idm45637749212520"></a>申请人的简历预计会留下良好的第一印象，但招聘经理很少通过精心设计的职位发布来回报。在撰写新的招聘信息时征求整个团队的反馈，并确保在他们的日程安排中腾出足够的时间让他们做出有意义的贡献。毕竟，这几段可能是申请人第一次听说贵公司！

<!-- English original
Clearly identify essential job functions prominently in your job listings. Rather than declaring your stance on tabs versus spaces, talk about what a typical work week looks like. How much time will be spent coding versus attending meetings versus writing documentation? Will employees be expected to contribute to project management or user interviews? How many hours will they be expected to work, and how often can you take vacation?
-->

在您的工作列表中清楚地识别重要的工作职能。与其在标签与空格上声明您的立场，不如谈论典型的工作周是什么样的。与参加会议与编写文档相比，将花费多少时间编码与参加会议？员工是否应该为项目管理或用户访谈做出贡献？他们预计工作多少小时，您多久可以休假一次？

<!-- English original
Your job listings should also include specific information on compensation and benefits (particularly insurance and sick leave).<sup><a id="ref-ch29fn12-marker"></a>[12](#ref-ch29fn12)</sup> Finding out that a job won’t support your mental health needs after you’re already at the interview means that everyone involved has already wasted hours of time. Be as up front as possible so that jobseekers can avoid unsuitable companies or teams—it’s really in everyone’s best interest.
-->

您的工作列表还应包括有关补偿和福利（特别是保险和病假）的具体信息。<sup><a id="ref-ch29fn12-marker"></a>[12](#ref-ch29fn12)</sup> 在您已经参加面试后，发现一份工作不会支持您的心理健康需求，这意味着所有相关人员都已经浪费了数小时的时间。尽可能提前，以便求职者可以避免不合适的公司或团队——这确实符合每个人的最大利益。

<!-- English original
<a id="ref-idm45637749204072"></a>Joblint<sup><a id="ref-ch29fn13-marker"></a>[13](#ref-ch29fn13)</sup> is an automated tool to scan your job postings for problematic language such as gendered assumptions or over-competitiveness. You should run all your job postings through joblint; but remember, the goal isn’t to “fix” your postings! Try to understand why joblint warned you about your phrasing, and how your team’s culture influenced your choice of words. Do you need to fix a word or do you need to fix your team?
-->

<a id="ref-idm45637749204072"></a>JobLint<sup><a id="ref-ch29fn13-marker"></a>[13](#ref-ch29fn13)</sup> 是一种自动化工具，可以扫描您的职位发布，以查找有问题的语言，例如性别假设或过度竞争性。您应该通过 JobLint 运行所有职位发布；但请记住，目标不是“修复”您的帖子！试着理解为什么 Joblint 会警告你你的措辞，以及你的团队的文化如何影响你的单词选择。您需要修复一个单词还是需要修复您的团队？

<!-- English original
Ultimately, be as honest as you can be about what your job will require out of employees and what it will provide them in exchange. People with mental disorders know their needs and limits, and it’s up to you to provide them the information they need to make the right choice.
-->

最终，尽可能诚实地了解您的工作对员工的要求以及它将为他们提供的交换条件。患有精神障碍的人知道他们的需求和限制，您有责任为他们提供做出正确选择所需的信息。

<!-- English original
> <a id="ref-is_on_call_an_essential_job_functionquest"></a>
>
> ### Is On-Call an Essential Job Function?
>
> <a id="ref-idm45637749218136"></a><a id="ref-idm45637749202584"></a><a id="ref-idm45637749201192"></a><a id="ref-idm45637749199944"></a>There’s no hard definition for what makes a job function “essential,” but the US Equal Employment Opportunity Commission (EEOC) considers three factors: the degree of skill required to perform the task, whether the job was created to perform the task, and whether other employees could perform it, instead. Do any of these apply to on-call?
>
> Being on call is an extremely skill-dependent task in a high-skill industry, so I’ll give that a firm “yes.” If I’m being honest, many SRE teams exist because someone needs to be on call; at the same time, the team’s goal is to end it! That sounds like a “maybe.” Finally, because SRE teams should have pager rotations and high bus factors anyways, that’s a clear “no.”
>
> I interpret that mixed rating as on-call being essential for many SRE teams but that it’s not essential that every SRE carries a pager. Consider whether your team could structure on-call as an opt-in duty with extra compensation. For more thoughts along these lines, check out [Liz Frost’s presentation about on-call equity](https://www.youtube.com/watch?v=31EBLV_Bpwg).
-->

> <a id="ref-is_on_call_an_essential_job_functionquest"></a>
>
> ### 值班是一项重要的工作职能吗？
>
> <a id="ref-idm45637749218136"></a><a id="ref-idm45637749202584"></a><a id="ref-idm45637749201192"></a><a id="ref-idm45637749199944"></a>对于使工作职能“必不可少”的原因没有硬性定义，但美国平等就业机会委员会 (EEOC) 考虑了三个因素：执行任务所需的技能程度、是否为执行任务而创建工作以及其他员工是否可以执行任务。这些是否适用于值班？
>
> 在高技能行业中，值班是一项非常依赖技能的任务，因此我会给它一个坚定的“是”。老实说，许多 SRE 团队的存在是因为有人需要随叫随到；同时，团队的目标是结束它！这听起来像是“也许”。最后，因为 SRE 团队无论如何都应该有寻呼机轮换和高总线因素，所以这是一个明确的“不”。
>
> 我将这种混合评分解释为值班对许多 SRE 团队来说是必不可少的，但并非每个 SRE 都带有寻呼机。考虑您的团队是否可以将值班构建为选择加入职责并获得额外补偿。有关这些方面的更多想法，请查看 [Liz Frost 关于值班 Equity 的演示文稿](https://www.youtube.com/watch?v=31EBLV_Bpwg)。

<!-- English original
<a id="ref-interviewing"></a>
-->

<a id="ref-interviewing"></a>

<!-- English original
### Interviewing
-->

### 面试

<!-- English original
<a id="ref-idm45637749196680"></a><a id="ref-idm45637749195576"></a><a id="ref-idm45637749194328"></a>Interviewing is where prospective employees get their first close look at your team and company culture. Unfortunately, this means that it’s often where they first notice signs that your workplace is not welcoming or inclusive.
-->

<a id="ref-idm45637749196680"></a><a id="ref-idm45637749195576"></a><a id="ref-idm45637749194328"></a>面试是潜在员工第一次密切关注您的团队和公司文化的地方。不幸的是，这意味着他们通常会首先注意到您的工作场所不受欢迎或不包容的迹象。

<!-- English original
Determine your interview questions and success criteria in advance and communicate that information to both the interviewers and interviewee. You don’t need to share every question with an interviewee in advance, but you should make sure that they know what to expect from the process and what you are looking for them to demonstrate. When drafting your own engineering interview policies, consider [reading through 18F’s](https://eng-hiring.18f.gov/) as an outstanding example from which to draw inspiration.
-->

提前确定您的面试问题和成功标准，并将这些信息传达给面试官和受访者。您不需要提前与受访者分享每个问题，但您应该确保他们知道他们对流程的期望以及您希望他们展示的内容。在起草自己的工程面试政策时，请考虑 [通读 18F 的](https://eng-hiring.18f.gov/) 作为一个优秀的例子，可以从中汲取灵感。

<!-- English original
You should hire a diversity and inclusivity professional to help you write your interview policies and to conduct antibias trainings for your hiring managers. Psychology research has repeatedly demonstrated that even people with the best intentions subconsciously stereotype others; worse yet, <em>being aware of these biases is not sufficient to negate them.</em> A skilled trainer will teach you structural strategies to mitigate the impact of your biases, such as anonymizing résumés or avoiding subjective criteria (e.g., “friendliness” and “culture fit”).
-->

您应该聘请多元化和包容性专业人士来帮助您编写面试政策并为您的招聘经理进行抗偏见培训。心理学研究一再证明，即使是最善意的人，也会下意识地刻板印象；更糟糕的是，<em>意识到这些偏见不足以否定它们。</em> 熟练的培训师将教您减少偏见的影响的结构策略，例如匿名简历或避免主观标准（例如，“友好”和“文化契合”）。

<!-- English original
Don’t structure your interview like an exam. Level of coding skill is a relevant job qualification, but pseudocode on a whiteboard is approximately no one’s favorite language or editor, and coding is just one part of engineering. Instead of asking “whiteboard-friendly” algorithm questions like inverting binary trees or implementing sorts, ask higher-level questions that test a broad range of skills like systems design, writing tests, or interpersonal communication. People with mental disorders often work around impairments by leaning into other areas, so make sure that your interview provides opportunities to demonstrate a range of abilities.
-->

不要把你的面试安排成考试。编码技能水平是一项相关的工作资格，但白板上的伪代码几乎不是一个人最喜欢的语言或编辑器，而编码只是工程的一部分。与其询问诸如反转二叉树或实现各种“白板友好”算法问题，不如提出测试广泛技能的更高级别问题，如系统设计、写作测试或人际沟通。患有精神障碍的人经常通过倾向其他领域来解决障碍，因此请确保您的采访提供了展示一系列能力的机会。

<!-- English original
<em>Never</em> interview using “puzzles” or other artificially stressful situations, which can be very unwelcoming to people with anxiety disorders. A particularly egregious example saw interviewees playing a simulated bomb defusal video game, with the interviewers giving disarmament instructions. Skill at a video game you’ve never played before is neither a fair representation of job duties nor a sensible factor in hiring decisions, anyways.
-->

<em>从不</em> 采访使用“谜题”或其他人为压力的情况，这对患有焦虑症的人来说可能是非常不受欢迎的。一个特别令人震惊的例子是受访者在玩模拟炸弹的化解视频游戏，采访者给出了裁军指示。无论如何，您从未玩过的视频游戏的技能既不是对工作职责的公平代表，也不是招聘决策中的一个明智因素。

<!-- English original
<a id="ref-compensation"></a>
-->

<a id="ref-compensation"></a>

<!-- English original
### Compensation
-->

### 薪酬

<!-- English original
<a id="ref-idm45637749183960"></a><a id="ref-idm45637749187112"></a><a id="ref-idm45637749185768"></a>It’s engineering tradition to use multiple job offers as leverage for negotiating higher pay at the place you actually want to work. But high-stakes negotiation is so stressful that it can force a choice between mental health or salary. Removing negotiation from the picture can help people with anxiety, depression, and many other disorders. It’s also helpful to the many other groups of marginalized people who are negatively impacted by having to argue for their right to fair compensation.
-->

<a id="ref-idm45637749183960"></a><a id="ref-idm45637749187112"></a><a id="ref-idm45637749185768"></a>使用多个工作机会作为在您真正想工作的地方谈判更高薪酬的杠杆是工程传统。但高风险谈判压力如此之大，以至于它可以强制在心理健康或薪水之间做出选择。从图片中删除谈判可以帮助患有焦虑症、抑郁症和许多其他疾病的人。这也有助于许多其他因不得不争取公平补偿的权利而受到负面影响的边缘化人群。

<!-- English original
Start by creating objective criteria for determining a candidate’s offer. If you give a set of reviewers these criteria and a résumé, they should agree to within a few thousand dollars of one another. This is far from an impossible change; many workplaces (particularly in government and academia) already grade salaries by job description and limit pay differences within the same grade.
-->

首先为确定候选人的报价创建客观标准。如果您给一组审稿人这些标准和简历，他们应该同意彼此以内几千美元。这远非不可能的改变；许多工作场所（尤其是政府和学术界）已经按工作描述对工资进行了分级，并限制了同一年级内的工资差异。

<!-- English original
Make sure that you never base salaries on prior compensation, or better yet, just don’t inquire about prior compensation at all.<sup><a id="ref-ch29fn14-marker"></a>[14](#ref-ch29fn14)</sup> This disturbingly common trend <em>amplifies</em> any prior discrimination! Taken over the duration of a career, even a small initial disparity can easily compound to a shortfall of millions of dollars of lifetime earnings.
-->

确保您永远不要将工资建立在事先的补偿上，或者更好的是，根本不要询问事先的补偿。<sup><a id="ref-ch29fn14-marker"></a>[14](#ref-ch29fn14)</sup> 这种令人不安的共同趋势 <em>放大了</em> 任何先前的歧视！在职业生涯的持续时间里，即使是很小的初始差异也很容易复合到数百万美元的终生收入的短缺。

<!-- English original
If you work at a large company, encourage it to share anonymized demographic and compensation data.<sup><a id="ref-ch29fn15-marker"></a>[15](#ref-ch29fn15)</sup> Publishing regular reports on how mental disorders are associated with compensation is a great way to hold your company accountable as well as to drive change throughout the entire industry.
-->

如果您在一家大公司工作，请鼓励它共享匿名的人口和薪酬数据。<sup><a id="ref-ch29fn15-marker"></a>[15](#ref-ch29fn15)</sup> 定期发布有关精神障碍如何与补偿相关的报告是让您的公司负责以及推动整个行业变革的好方法。

<!-- English original
<a id="ref-benefits_ch29"></a>
-->

<a id="ref-benefits_ch29"></a>

<!-- English original
### Benefits
-->

### 好处

<!-- English original
<a id="ref-ch29.html6"></a><a id="ref-ch29.html7"></a><a id="ref-ch29.html8"></a>It’s an unfortunate reality of America’s for-profit healthcare system that many job seekers have to make employment decisions on the basis of whether their conditions will be covered appropriately. But what does “appropriately” mean? As anyone with a chronic condition can tell you, not all insurance plans are created equal.
-->

<a id="ref-ch29.html6"></a><a id="ref-ch29.html7"></a><a id="ref-ch29.html8"></a>这是美国营利性医疗保健系统的不幸现实，许多求职者必须根据他们的条件是否得到适当的保障来做出就业决定。但“适当”是什么意思？正如任何患有慢性病的人都可以告诉您的那样，并非所有保险计划都是平等的。

<!-- English original
When evaluating which health insurance plan to offer to your employees, choose one that includes comprehensive mental healthcare coverage. Many insurance plans “cover mental health,” but are low quality or high cost. Closely examine what treatment options are covered, whether there are any lifetime limits, and even whether the copays for therapist visits and psychiatric medications are excessive.
-->

在评估为您的员工提供哪种健康保险计划时，请选择一项包含全面的心理医疗保险的健康保险计划。许多保险计划“涵盖心理健康”，但质量低或成本高。仔细检查涵盖了哪些治疗方案，是否有任何终生限制，甚至治疗师就诊和精神科药物的共付额是否过多。

<!-- English original
<a id="ref-idm45637749157992"></a>As previously discussed, society’s treatment of LGBTQ+ people results in higher rates of mental disorders, which means that availability of mental healthcare is <em>also</em> an LGBTQ+ rights issue. <a id="ref-idm45637749158536"></a>And although being transgender is not a mental disorder, availability of care is still a pressing mental health need. You should consider transgender inclusivity when evaluating insurance plans, which might exclude necessary procedures or require excessive and invasive documentation. Consult with a specialist to figure out what’s best for your transgender employees, and do so <em>before</em> they ask you to. Remember, your workplace policies are a huge factor in when and how your employees decide to undergo gender transition!
-->

<a id="ref-idm45637749157992"></a>如前所述，社会对 LGBTQ+ 人群的治疗导致精神障碍发生率更高，这意味着心理医疗保健的可用性<em>还</em>LGBTQ+ 版权问题。<a id="ref-idm45637749158536"></a>尽管跨性别者不是精神障碍，但提供护理仍然是迫切的心理健康需求。在评估保险计划时，您应该考虑跨性别包容性，这可能会排除必要的程序或需要过度和侵入性的文件。咨询专家以找出最适合您的跨性别员工的情况，并这样做<em>前</em>他们要求你。请记住，您的工作场所政策是您员工何时以及如何决定进行性别转变的重要因素！

<!-- English original
Even if your benefits are inclusive, there is another problem: America’s lack of single-payer healthcare has resulted in a system so complex that it can be difficult to understand how to receive care, how much it will cost, and how much of that will be covered by your benefits. People with chronic illnesses, including mental disorders, often invest so much time into navigating the healthcare system that they may even joke about being “professional patients.” Unfortunately, the symptoms of many mental disorders can make it even harder to understand medical billing or make lengthy phone calls to dispute errors. Dedicate additional resources to helping your employees with mental disorders fully utilize their benefits and avoid disruptions in care.
-->

即使您的福利是包容性的，还有另一个问题：美国缺乏单一支付者医疗保健导致了一个如此复杂的系统，以至于很难理解如何接受护理、将花费多少以及您的福利将承保多少。患有慢性病的人，包括精神障碍，经常投入大量时间来导航医疗保健系统，以至于他们甚至可能会开玩笑说他们是“专业患者”。不幸的是，许多精神障碍的症状可能使了解医疗费用或拨打冗长的电话来争论错误变得更加困难。投入额外的资源来帮助您的精神障碍员工充分利用他们的好处并避免中断护理。

<!-- English original
Employees with mental disorders are often unaware of their options for taking time away from work. You should clearly document that sick days can be applied to mental disorders. Also make sure to document how longer leaves such as short-term disability or unpaid leave apply to employees with mental disorders.
-->

患有精神障碍的员工通常不知道他们可以选择从工作中抽出时间。您应该清楚地记录病假可以应用于精神障碍。还要确保记录短期残疾或无薪休假等适用于精神障碍员工的时间。

<!-- English original
<a id="ref-idm45637749163064"></a>It’s unfortunately the case that employees with chronic conditions will resort to using their “vacation” days to cover their health needs. This is especially common for employees with mental disorders who might prefer to hide why they’re taking time off due to stigmatization. Needing to reserve vacation time for health purposes can interact quite poorly with the current trend toward unlimited vacation policies.<sup><a id="ref-ch29fn16-marker"></a>[16](#ref-ch29fn16)</sup> How “unlimited” is your policy in practice, and are certain types of time off seen as more legitimate than others? Consider the impact on people with mental disorders prior to making any changes in your vacation policy. If you do adopt an unlimited vacation policy, consider pairing it with a <em>minimum</em> number of vacation days that you expect employees to take per year. If you’re not convinced, you can also think of minimum vacation days as an SRE best practice: you need your teammates to take time off in order to detect whether they’re single points of failure for any critical services.<sup><a id="ref-ch29fn17-marker"></a>[17](#ref-ch29fn17)</sup><a id="ref-idm45637749147176"></a><a id="ref-idm45637749147576"></a><a id="ref-idm45637749153496"></a>
-->

<a id="ref-idm45637749163064"></a>不幸的是，患有慢性病的员工会诉诸利用他们的“假期”来满足他们的健康需求。这对于患有精神障碍的员工来说尤其常见，他们可能更愿意隐瞒他们因污名化而休假的原因。需要为健康目的保留假期时间可能与当前的无限假期政策趋势相互作用很差。<sup><a id="ref-ch29fn16-marker"></a>[16](#ref-ch29fn16)</sup> 您的政策在实践中有多“无限”，某些类型的休假是否比其他类型的休假更合法？在对您的假期政策进行任何更改之前，请考虑对精神障碍患者的影响。如果您确实采用了无限假期政策，请考虑将其与您期望员工每年休假的 <em>最少</em> 休假天数配对。如果您不相信，您还可以将最短假期天数视为 SRE 最佳实践：您需要您的队友请假，以检测它们是否是任何关键服务的单点故障。<sup><a id="ref-ch29fn17-marker"></a>[17](#ref-ch29fn17)</sup><a id="ref-idm45637749147176"></a><a id="ref-idm45637749147576"></a><a id="ref-idm45637749153496"></a>

<!-- English original
<a id="ref-onboarding"></a>
-->

<a id="ref-onboarding"></a>

<!-- English original
### Onboarding
-->

### 入职

<!-- English original
<a id="ref-idm45637749151624"></a><a id="ref-idm45637749150008"></a><a id="ref-idm45637749144728"></a>Make sure to consider mental disorders when putting together onboarding packets. At a minimum that means including mental health information and resource documents, as described in the previous section. Companies can go a step further by providing social aids that describe the culture and people that new employees will interact with. Having a seating chart or dictionary of in-jokes is low cost, but they could make someone’s first day among strangers that much more comfortable to navigate.
-->

<a id="ref-idm45637749151624"></a><a id="ref-idm45637749150008"></a><a id="ref-idm45637749144728"></a>将入门包放在一起时，请务必考虑精神障碍。至少这意味着包括心理健康信息和资源文件，如上一节所述。公司可以通过提供描述新员工将与之互动的文化和人的社会援助更进一步。拥有座位表或开玩笑词典的成本很低，但它们可以使某人在陌生人中的第一天变得更舒适。

<!-- English original
Conduct post-hiring interviews for all your new employees and actively ask about needs and accommodations, making clear that you provide accommodations for both physical and mental disorders. If you make accommodations only for employees who ask, you’ll be leaving out the many employees who aren’t aware of the existence of the Americans with Disabilities Act (ADA) or that it also applies to mental disorders. During this interview, give examples of accommodations to employees so that they have an idea of what they can ask for. Remember, some accommodations might require ordering equipment or reshuffling offices, so it’s important that you have this conversation <em>before</em> an employee’s first day. You should also ask whether the employee wants to designate any emergency contacts to call in case of a medical emergency.
-->

为您的所有新员工进行招聘后面试，并积极询问需求和住宿，明确您为身体和精神障碍提供了住宿。如果您只为要求提供住宿，您将忽略许多不了解美国残疾人法案 (ADA) 或它也适用于精神障碍的员工。在这次采访中，为员工提供便利的例子，以便他们了解他们可以要求什么。请记住，某些住宿可能需要订购设备或改组办公室，因此您必须进行此对话<em>前</em>员工的第一天。您还应该询问员工是否要指定任何紧急联系人来致电，以防发生医疗紧急情况。

<!-- English original
If your employees do ask for accommodations, first focus on meeting their needs, and then examine whether any “exceptions” you’re making could become new policies that cover anyone else in a similar situation. This will help future employees who want an accommodation but are unaware that they can receive it or uncertain whether it is safe to ask. This helps to create a company culture in which making accommodations is just another aspect of continuous improvement.
-->

如果您的员工确实要求提供住宿，请首先专注于满足他们的需求，然后检查您制定的任何“例外”是否可以成为涵盖其他人的新政策。这将帮助未来想要住宿但不知道他们可以收到或不确定是否可以安全询问的员工。这有助于创造一种公司文化，其中提供住宿只是持续改进的另一个方面。

<!-- English original
Finally, don’t string your employees along. If the accommodations that they’re asking for are more than what you can provide, you need to be honest with them so that they can evaluate their next steps.
-->

最后，不要串起你的员工。如果他们要求的住宿比您所能提供的更多，您需要对他们诚实，以便他们能够评估他们的下一步。

<!-- English original
<a id="ref-working_conditions"></a>
-->

<a id="ref-working_conditions"></a>

<!-- English original
### Working Conditions
-->

### 工作环境

<!-- English original
<a id="ref-ch29.html9"></a>The modern workplace can be stressful; thus, minimizing unnecessary noise and distractions can be incredibly important to people with post-traumatic stress disorder (PTSD) and/or ADHD. Open office plans can make this challenging, but you can make a difference even if you’re stuck with one. You’re best off asking your employees what they need from their office space, but likely requests include requiring meetings to be held in noise-isolated rooms, avoiding bells or gongs, and banning Nerf-gun fights.
-->

<a id="ref-ch29.html9"></a>现代工作场所可能会充满压力；因此，尽量减少不必要的噪音和分心对于患有创伤后应激障碍 (PTSD) 和/或 ADHD 的人来说非常重要。开放式办公室计划可以使这一点具有挑战性，但即使您遇到了一项计划，您也可以有所作为。你最好从他们的办公空间询问你的员工他们需要什么，但可能的要求包括要求在隔音隔音的房间里举行会议，避开钟声或锣，以及禁止 Nerf 枪战。

<!-- English original
<a id="ref-idm45637749130920"></a><a id="ref-idm45637749138136"></a><a id="ref-idm45637749137064"></a>Flexible scheduling and remote work can make anyone’s life better, but they can be particularly important for people with mental disorders. A person with agoraphobia (the fear of being in situations where escape might be difficult or help wouldn’t be available) might find it very draining to leave the house, or in a severe case, might be <em>unable</em> to; someone in a depressive episode might spend hours just mustering enough energy to face their commute. Create a policy that formally details what flexibility your employees have in where and when they work.<sup><a id="ref-ch29fn18-marker"></a>[18](#ref-ch29fn18)</sup> Make sure that your policy sets clear expectations for check-ins, meeting attendance, and other work duties that implicitly assume a shared office. It’s also critical that this policy documents how in-office employees must adjust their own workflows to support their remote coworkers.
-->

<a id="ref-idm45637749130920"></a><a id="ref-idm45637749138136"></a><a id="ref-idm45637749137064"></a>灵活的日程安排和远程工作可以让任何人的生活变得更好，但对于精神障碍患者来说尤其重要。患有广场恐惧症的人（害怕处于逃跑困难或无法提供帮助的情况下）可能会发现离开家很累，或者在严重的情况下，可能 <em>无法</em> 无法做到；抑郁事件中的某个人可能会花费数小时来鼓起足够的精力来面对他们的通勤。制定一项政策，正式详细说明您的员工在工作地点和工作时间的灵活性。<sup><a id="ref-ch29fn18-marker"></a>[18](#ref-ch29fn18)</sup> 确保您的保单对签到、会议出勤率和其他隐式担任共享办公室的工作职责设定了明确的期望。同样重要的是，该政策记录了办公室员工如何调整自己的工作流程以支持他们的远程同事。

<!-- English original
Don’t expect employees to be their own project managers (unless you stated that as a job requirement when hiring). Executive dysfunction is a symptom of many mental disorders, and it can manifest as “simple” tasks (like making a checklist) being far more difficult than “complex” tasks (like writing code). By breaking work into actionable tasks and prioritizing them appropriately in a task tracking system, you’re helping your employees get back to using the skills you actually hired them for.
-->

不要指望员工成为他们自己的项目经理（除非您在招聘时表示这是一项工作要求）。执行功能障碍是许多精神障碍的症状，它可以表现为“简单”的任务（如制作清单）比“复杂”的任务（如编写代码）要困难得多。通过将工作分解为可操作的任务并在任务跟踪系统中适当地确定它们的优先级，您正在帮助您的员工重新使用您实际雇用他们的技能。

<!-- English original
Let employees socialize on their own terms. Social team-building exercises can build trust, but that can come at the cost of excluding anyone who doesn’t or can’t participate. By all means, hold the occasional outing, but make sure that “beers with the team”<sup><a id="ref-ch29fn19-marker"></a>[19](#ref-ch29fn19)</sup> isn’t the only pathway to feeling included and trusted by your colleagues. Also, make sure to never describe an event as “optional” if it comes with professional consequences when missed. Implicit social expectations can be especially harmful for many autistic people.
-->

让员工按照自己的方式进行社交。社交团队建设练习可以建立信任，但这可能会以排除任何不参与或不能参加的人为代价。无论如何，偶尔举行一次郊游，但要确保“与团队一起啤酒”<sup><a id="ref-ch29fn19-marker"></a>[19](#ref-ch29fn19)</sup> 并不是让同事感到包容和信任的唯一途径。此外，如果错过时会产生专业后果，请确保永远不要将其描述为“可选”。隐性的社会期望对许多自闭症患者来说尤其有害。

<!-- English original
One final note: if someone insults or jokes about mental disorders, make it known that this is unacceptable workplace behavior. If the person persists, fire them and let the rest of the company know why you did. The exception to this is people making jokes about <em>their own</em> mental disorders. This can be an important coping strategy for many, and yet it is often met with concern or even punishment. It’s completely reasonable to decide that this style of “gallows humor” isn’t appropriate for your workplace, but just make sure to apply that prohibition evenly: would you equally discourage employees from joking about their experiences with blindness or cancer?<a id="ref-idm45637749115752"></a>
-->

最后一点：如果有人侮辱或开玩笑说精神障碍，请让人们知道这是不可接受的工作行为。如果这个人坚持下去，解雇他们，让公司的其他人知道你为什么这样做。例外是人们开玩笑<em>他们自己</em>的精神障碍。这对许多人来说可能是一个重要的应对策略，但它经常受到关注甚至惩罚。决定这种风格的“Gallows Humor”不适合您的工作场所是完全合理的，但请确保均匀地应用该禁令：您是否同样会阻止员工开玩笑自己的失明或癌症经历？<a id="ref-idm45637749115752"></a>

<!-- English original
<a id="ref-job_duties"></a>
-->

<a id="ref-job_duties"></a>

<!-- English original
### Job Duties
-->

### 工作责任

<!-- English original
<a id="ref-idm45637749120456"></a><a id="ref-idm45637749124648"></a>Evaluate employees on the value they contribute rather than on whether they can perform each duty that is expected of the team. It’s already common for SRE teams to hire their way into new technology skills, but the same can be done for job duties, like giving presentations or writing documentation. Ideally, an SRE team should be a safe place to have a discussion about whether and how to distribute work according to the interests and abilities of the team members. Covering for each other is why you’re a team, after all!
-->

<a id="ref-idm45637749120456"></a><a id="ref-idm45637749124648"></a>评估员工的价值，而不是他们是否可以履行团队期望的每项职责。SRE 团队雇用新技术技能的方式已经很常见，但工作职责也可以这样做，例如进行演示或撰写文档。理想情况下，SRE 团队应该是一个安全的地方，可以根据团队成员的兴趣和能力讨论是否以及如何分配工作。毕竟，互相掩护是你是一个团队的原因！

<!-- English original
As a corollary, you should value and promote many forms of contribution. Teams often overvalue debate, public speaking, and releasing new features. In contrast, they tend to undervalue collaboration, mentoring, and maintenance and documentation work. Call out major milestones that aren’t as “impressive” as winning an impassioned debate or giving an all-hands presentation. Make sure that everyone doing good work on your team has a chance to get a round of applause.
-->

作为一个必然结果，你应该重视和促进多种形式的贡献。团队经常高估辩论、公开演讲和发布新功能。相比之下，他们倾向于低估协作、指导、维护和文档工作。呼吁不像赢得激烈的辩论或全力以赴的演讲那样“令人印象深刻”的重大里程碑。确保在您的团队中做得很好的每个人都有机会获得掌声。

<!-- English original
Contributing to team decisions is worth a special note because it’s an important part of both daily duties and career progression. Many teams rely on adversarial decision-making styles in which each side advocates strongly for their opinion until someone “wins.” Open conflict is challenging and unpleasant for <em>most</em> people, and it can also be a trigger for some mental disorders (e.g., complex post-traumatic stress disorder \[C-PTSD\]<sup><a id="ref-ch29fn20-marker"></a>[20](#ref-ch29fn20)</sup> or bipolar disorder). Make sure that your team is also open to other decision-making styles where appropriate, such as consensus or voting.
-->

为团队决策做出贡献值得特别注意，因为它是日常职责和职业发展的重要组成部分。许多团队依赖对抗性的决策风格，在这种风格中，双方都强烈倡导自己的意见，直到有人“获胜”。对于 <em>大多数</em> 人来说，公开冲突具有挑战性和不愉快性，它也可能是一些精神障碍的触发因素（例如，复杂的创伤后应激障碍 \[C-PTSD\]<sup><a id="ref-ch29fn20-marker"></a>[20](#ref-ch29fn20)</sup> 或双相情感障碍）。确保您的团队在适当的情况下也对其他决策风格持开放态度，例如共识或投票。

<!-- English original
While you’re at it, make most meetings and presentations optional; better yet, stream or record them. This is an important part of including remote employees and employees on different schedules, and, as we’ve seen earlier, those are good options for many employees with mental disorders.
-->

当您使用它时，使大多数会议和演示文稿是可选的；更好的是，流式传输或记录它们。这是将远程员工和员工纳入不同时间表的重要组成部分，正如我们之前所见，这些对于许多精神障碍员工来说都是不错的选择。

<!-- English original
<a id="ref-training"></a>
-->

<a id="ref-training"></a>

<!-- English original
### Training
-->

### 培训

<!-- English original
<a id="ref-idm45637749107288"></a><a id="ref-idm45637749113080"></a>Whereas anyone might express a preference for interactive example code over prose documentation (or vice versa), that preference might instead be a necessity for a programmer with dyslexia or ADHD. Provide an independent training budget to let people learn at their own pace from their choice of materials; alternatively, purchase seats for a subscription service that provides a wide range of content.<sup><a id="ref-ch29fn21-marker"></a>[21](#ref-ch29fn21)</sup>
-->

<a id="ref-idm45637749107288"></a><a id="ref-idm45637749113080"></a>尽管任何人都可能表达对交互式示例代码的偏好而不是散文文档（反之亦然），但对于患有阅读障碍或 ADHD 的程序员来说，这种偏好可能是必需品。提供独立的培训预算，让人们按照自己的节奏学习材料；或者，为提供广泛内容的订阅服务购买座位。<sup><a id="ref-ch29fn21-marker"></a>[21](#ref-ch29fn21)</sup>

<!-- English original
<a id="ref-idm45637749105128"></a>Consider starting a mentorship program at your company. By taking a more holistic view of skills and career goals, a mentor can help someone grow beyond the immediate needs of their team, with an eye toward the future. A meeting with a mentor can also be a safer place to discuss personal topics than with your immediate manager, who might treat you differently based on what you disclose.
-->

<a id="ref-idm45637749105128"></a>考虑在贵公司启动指导计划。通过对技能和职业目标进行更全面的了解，导师可以帮助某人超越团队的迫切需求，着眼于未来。与导师会面也可能是讨论个人话题的更安全的地方，而不是与您的直属经理讨论，他们可能会根据您的披露情况以不同的方式对待您。

<!-- English original
Note that marginalized people tend to see the most benefit from mentoring when it comes from someone like them. It can feel pointless to discuss career advancement with someone who does not understand your mental disorder(s); “speak at conferences” may be inaccessible to someone with a panic disorder, and “improve your focus” might be completely out of reach to a person with ADHD. An inclusive mentorship program requires diverse mentors and, to keep it sustainable, appropriate compensation. The surest way to kill a diversity initiative is to expect a day’s work and then <em>also</em> unpaid diversity and inclusion work (which is deeply emotionally taxing).
-->

请注意，当被边缘化的人来自像他们这样的人时，他们往往会从指导中看到最大的好处。与不了解您的精神障碍的人讨论职业发展可能会感觉毫无意义；“在会议上发言”可能是恐慌症患者无法访问的，“提高您的注意力”可能完全无法让患有多动症的人接触到。包容性的指导计划需要不同的导师，并保持其可持续的适当薪酬。扼杀多样性倡议的最可靠方法是期待一天的工作，然后 <em>也</em> 无偿的多样性和包容性工作（这在情感上会造成严重的负担）。

<!-- English original
<a id="ref-promotion"></a>
-->

<a id="ref-promotion"></a>

<!-- English original
### Promotion
-->

### 晋升

<!-- English original
<a id="ref-idm45637749103928"></a><a id="ref-idm45637749102376"></a>Treating your employees well means providing opportunities for their achievements to be recognized. However, it’s crucial to examine whether your criteria for advancement have implicit ability requirements. Unfortunately, this is often the case: key criteria often focus on coordinating or managing people, presenting at conferences, or working long or irregular hours. A more egalitarian approach is to offer multiple promotion tracks for different skill sets (i.e., manager versus IC), and to value multiple types of contributions during performance reviews.
-->

<a id="ref-idm45637749103928"></a><a id="ref-idm45637749102376"></a>善待您的员工意味着为他们的成就提供认可的机会。但是，检查您的晋升标准是否具有隐性能力要求至关重要。不幸的是，这种情况经常发生：关键标准通常集中在协调或管理人员、在会议上发表演讲或长时间或不定期工作。一种更平等的方法是为不同的技能组合（即经理与 IC）提供多个晋升轨道，并在绩效评估期间评估多种类型的贡献。

<!-- English original
Of course, your employees won’t be recognized for their achievements if they don’t get to achieve. Many attempts to include people with mental disorders end up “protecting” them from career-enhancing work, such as not giving them assignments that you think they’d find stressful. Don’t let your good intentions stifle someone’s career! Avoid paternalism, which is the idea that you know what is best for someone else or can make decisions for them. Instead, practice informed consent. Check in privately with them and have an honest discussion about what the assignment will require and how important it is likely to be to the team and to the rest of the company.
-->

当然，如果你的员工没有取得成就，他们的成就就不会得到认可。许多试图让患有精神障碍的人最终“保护”他们免受职业提升工作的尝试，例如不给他们分配你认为他们会感到压力的作业。不要让你的好意扼杀一个人的职业！避免家长式作风，即您知道什么对他人最好或可以为他们做出决定的想法。相反，实行知情同意。与他们私下联系，并诚实地讨论任务将需要什么以及它对团队和公司其他人的重要性。

<!-- English original
That being said, don’t treat advancement as a requirement on your team or think less of employees who don’t take on more responsibility over time. Many managers exhibit an unfortunate tendency toward devaluing employees who don’t have an upward trajectory within the organization, such as assuming that they lack a “growth mindset.” But career growth is just one type of growth, and in the face of constraints on mental health or ability, an employee might quite reasonably choose to focus on other areas. Make sure not to evaluate performance at anyone’s <em>current</em> job by their level of interest in pursuing a <em>different</em> job. What gets interpreted as “lacking ambition” is often “knowing what’s healthy.”
-->

话虽如此，不要将晋升视为对团队的要求，也不要认为随着时间的推移不承担更多责任的员工。许多管理者表现出一种不幸的倾向，即在组织内没有上升轨迹的员工中贬值，例如假设他们缺乏“成长心态”。但职业发展只是一种增长，面对心理健康或能力的限制，员工可能会相当合理地选择专注于其他领域。确保不评估任何人的性能<em>电流</em>根据他们对追求的兴趣程度的工作<em>不同</em>工作。被解释为“缺乏抱负”的东西通常是“知道什么是健康的”。

<!-- English original
<a id="ref-leaving"></a>
-->

<a id="ref-leaving"></a>

<!-- English original
### Leaving
-->

### 离职

<!-- English original
<a id="ref-idm45637749087624"></a>Whether by choice or not, employees will eventually leave your team or your company. Their stated reasons for departure might omit more sensitive topics such as their stress or health. <a id="ref-idm45637749088424"></a>You should conduct exit interviews with any departing employees, and that interview shouldn’t be conducted by their manager or mentor. You need to do this work to discover whether your employees are leaving for other companies because you failed to provide appropriate accommodations for their mental disorders.
-->

<a id="ref-idm45637749087624"></a>无论是否选择，员工最终都会离开您的团队或公司。他们陈述的离开原因可能会忽略更敏感的话题，例如压力或健康。<a id="ref-idm45637749088424"></a>您应该与任何离职的员工进行离职面谈，而面试不应由其经理或导师进行。您需要完成这项工作以了解您的员工是否因未能为他们的精神障碍提供适当的便利而离开其他公司。

<!-- English original
Of course, mental disorders can be serious conditions, and depression in particular is one of the leading causes of disability in the United States. When accommodations on the job are no longer enough, you should offer a variety of options for medical leave or disability. Even so, an employee might find unemployment preferable depending on the particulars of their situation. Work with them to find the best solution.
-->

当然，精神障碍可能是严重的疾病，尤其是抑郁症是美国残疾的主要原因之一。当工作中的住宿不再足够时，您应该为病假或残疾提供多种选择。即便如此，员工可能会根据他们的情况的具体情况发现失业更可取。与他们合作以找到最佳解决方案。

<!-- English original
If an employee does need to take leave due to their mental disorder(s), you should go out of your way to offer them a chance to return to work as soon as they’ve recovered. But remember never to make an offer that you can’t follow through on: this means that, first, you need to build a culture in which someone <em>can</em> come back and feel included when their mental health improves.
-->

如果员工因精神障碍而需要休假，您应该竭尽全力为他们提供机会在他们康复后立即重返工作岗位。但请记住，永远不要提出您无法遵循的提议：这意味着，首先，您需要建立一种文化，让某人 <em>可以</em> 回来并在他们的心理健康改善时感到被包容。

<!-- English original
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
-->

> <a id="ref-note_on_crisis"></a>
>
> ### 关于危机的注意事项
>
> <a id="ref-idm45637749093384"></a><a id="ref-idm45637749092040"></a><a id="ref-idm45637749081624"></a>危机并没有定义精神疾病，但不幸的是，它可能是其中的一个组成部分。心理健康危机不仅对那个人，而且对他们周围的每个人来说都是可怕的。被一个行为不规律、表现出突然的人格改变或对自己或他人构成威胁的人感到痛苦或害怕是完全合理的。
>
> 对心理健康危机最常见的反应是告警。不幸的是，官员通常没有接受过精神保健培训。此外，接受强制性心理治疗可以防止危机升级，但通常以永久性伤害为代价，例如 PTSD 或非自愿承诺的法律记录。除非您对后果感到满意，否则不要告警，<em>直到并包括死亡</em>。与警察（尤其是在美国）有过许多互动，其中一个精神障碍患者最终死亡，对有色人种尤其如此。
>
> 需要提前计划来制定避免告警的策略。尊重员工的心理健康，尽量避免引发危机。为所有员工提供电话和数字帮助热线上的信息。提前询问紧急心理健康联系人，最好是在入职面试期间。培训您的管理人员识别和应对心理健康危机。
>
> 如果确实发生了危机，请权衡您的所有选择。您能否致电他们的治疗师、他们的一位朋友或他们在您的入职过程中为您提供的另一名紧急联系人？是否有其他员工愿意自愿将他们送往医院？如果他们造成干扰，您可以在一天关闭办公室而不是告警吗？<em>始终牢记同意和自主权，即使不方便！</em>

<!-- English original
<a id="ref-inclusivity_for_anyone_helps_everyone"></a>
-->

<a id="ref-inclusivity_for_anyone_helps_everyone"></a>

<!-- English original
## Inclusivity for Anyone Helps Everyone
-->

## 对任何人的包容性帮助每个人

<!-- English original
<a id="ref-idm45637749070680"></a>Most workplaces will already have implemented some of these recommendations while still having room to make progress on others. I hope that you’re fired up to contribute to that progress! But I encourage you to think of this as a marathon, not a sprint. These changes are deeply necessary, but you’re making them to encourage a healthy and sustainable workplace, so I implore you to promote change in a healthy and sustainable way. Burnout in SRE is nothing compared to burnout among activists.
-->

<a id="ref-idm45637749070680"></a>大多数工作场所已经实施了其中一些建议，同时仍有空间在其他方面取得进展。我希望你能为这一进步做出贡献！但我鼓励您将其视为马拉松，而不是冲刺。这些改变是非常必要的，但你是为了鼓励一个健康和可持续的工作场所，所以我恳求你以健康和可持续的方式促进变革。与活动人士的倦怠相比，SRE 的倦怠微不足道。

<!-- English original
What does healthy and sustainable progress look like? It means not trying to do all of this work yourself. It’s just as important to document and track the work yet to be done, to talk about it openly, and to convince others to help. It’s crucial to build relationships with teams outside of your SRE organization who have influence over relevant policies, because a recommendation that would be an uphill fight for you to put into place could be resolved with a single email from the right stakeholder. This chapter might be oriented toward SREs, but your biggest contribution might be talking about it with HR.
-->

健康和可持续的进步是什么样的？这意味着不要自己尝试完成所有这些工作。记录和跟踪尚未完成的工作、公开谈论它并说服他人提供帮助同样重要。与对相关政策有影响力的 SRE 组织之外的团队建立关系至关重要，因为您可以通过来自正确利益相关方的一封电子邮件来解决对您实施的艰苦战斗的建议。本章可能面向 SRE，但您最大的贡献可能是与人力资源部谈论它。

<!-- English original
Healthy and sustainable also means treating these recommendations as starting points for conversation rather than rigid policy requirements. There is no “average employee” or “average workplace,” and there will always be exceptions and history and context. You need to be aware of what people with mental disorders actually want from your workplace and not impose your expectations or assumptions onto them. Mental disorders don’t strip away someone’s dignity; that’s something that a person does by treating another person as something less than human, and that includes insisting on providing unwanted help. Coming to an individual understanding of needs can require more effort, but it is effort well spent.
-->

健康和可持续也意味着将这些建议视为对话的起点，而不是严格的政策要求。没有“普通员工”或“普通工作场所”，总会有例外、历史和背景。您需要了解患有精神障碍的人实际上希望从您的工作场所获得什么，而不是将您的期望或假设强加给他们。精神障碍不会剥夺某人的尊严；这是一个人通过将另一个人视为不像人的东西来做的事情，包括坚持提供不必要的帮助。了解个人对需求的理解可能需要更多的努力，但这是值得努力的。

<!-- English original
At the end of the day, inclusivity for anyone helps everyone. Changing your policies to help people with depression can also help those who are grieving. Providing multiple types of training material to support your employees with learning disorders is also great for the next junior engineer that joins your team. Improving your leave policies will help people who need inpatient psychiatric care but also people who want to have children or take time off to work on a political campaign.
-->

归根结底，对任何人的包容性都会帮助每个人。改变你的政策来帮助抑郁症患者也可以帮助那些悲伤的人。提供多种类型的培训材料来支持您的学习障碍员工也非常适合下一位加入您团队的初级工程师。改善您的休假政策将帮助需要住院精神病学护理的人，也可以帮助那些想要生孩子或休假进行政治运动的人。

<!-- English original
In fact, the person who benefits most from your work on inclusivity might one day be <em>you</em>!
-->

事实上，从你的包容性工作中受益最多的人可能有一天是 <em>you</em>！

<!-- English original
<a id="ref-mental_disorder_resources"></a>
-->

<a id="ref-mental_disorder_resources"></a>

<!-- English original
## Mental Disorder Resources
-->

## 关于精神障碍的资源

<!-- English original
<a id="ref-idm45637749068312"></a>If you are experiencing a mental health crisis, the National Suicide Prevention Lifeline has trained counselors available 24/7, either via phone at 1-800-273-8255 or via [web chat](https://suicidepreventionlifeline.org/).
-->

<a id="ref-idm45637749068312"></a>如果您正在经历心理健康危机，国家自杀预防生命线已培训了 24/7 全天候的辅导员，无论是通过电话 1-800-273-8255 或通过 [网络聊天](https://suicidepreventionlifeline.org/)。

<!-- English original
Trans Lifeline is staffed by transgender people, for transgender people. You can reach them at (877) 565-8860 or [online](https://www.translifeline.org).
-->

Trans Lifeline 由跨性别者组成，适用于跨性别者。您可以在 (877) 565-8860 或 [在线](https://www.translifeline.org) 联系他们。

<!-- English original
For mental health and mental disorder resources that focus on the needs of software engineers:
-->

对于关注软件工程师需求的心理健康和精神障碍资源：

<!-- English original
- [Open Sourcing Mental Illness](https://osmihelp.org)
- [mhprompt](http://mhprompt.org)
- [burnout.io](http://burnout.io/en/latest/furtherReading.html)
-->

- [开源精神疾病](https://osmihelp.org)
- [MHPROMPT](http://mhprompt.org)
- [倦怠.io](http://burnout.io/en/latest/furtherReading.html)

<!-- English original
For general reading on mental health and mental disorders:
-->

一般阅读心理健康和精神障碍：

<!-- English original
- [National Alliance on Mental Illness](https://www.nami.org)
- [American Psychiatric Association](https://www.psychiatry.org/patients-families/what-is-mental-illness)
- [National Institutes of Mental Health](https://www.nimh.nih.gov/health/topics/index.shtml)
- [Autism Women’s Network](https://autismwomensnetwork.org)<a id="ref-idm45637749051128"></a><a id="ref-idm45637749049800"></a>
- [Autistic Self Advocacy Network](http://autisticadvocacy.org)<a id="ref-idm45637749047144"></a><a id="ref-idm45637749045688"></a><a id="ref-idm45637749044328"></a>
-->

- [全国精神疾病联盟](https://www.nami.org)
- [美国精神病学协会](https://www.psychiatry.org/patients-families/what-is-mental-illness)
- [国家心理健康研究所](https://www.nimh.nih.gov/health/topics/index.shtml)
- [自闭症妇女网络](https://autismwomensnetwork.org)<a id="ref-idm45637749051128"></a><a id="ref-idm45637749049800"></a>
- [自闭症自我宣传网络](http://autisticadvocacy.org)<a id="ref-idm45637749047144"></a><a id="ref-idm45637749045688"></a><a id="ref-idm45637749044328"></a>

<!-- English original
<a id="ref-idm45637749042776"></a>
-->

<a id="ref-idm45637749042776"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
James Meickle is a site reliability engineer at Quantopian, a Boston startup making algorithmic trading accessible to everyone. Between NYSE trading days, he advises DevOpsDays Boston and conducts Ansible trainings on O’Reilly’s Safari platform. What free time remains is dedicated to cooking, sci-fi, permadeath video games, and Satanism.
-->

James Meickle 是一家波士顿初创公司 Quantopian 的 SRE 工程师，每个人都可以使用算法交易。在纽约证券交易所交易日之间，他为 DevOpsdays Boston 提供建议，并在 O'Reilly 的 Safari 平台上进行 Ansible 培训。剩下的空闲时间专门用于烹饪、科幻、永久视频游戏和撒旦教。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch29fn1"></a><sup>[1](#ref-ch29fn1-marker)</sup> Emotional labor refers to work managing the emotions of others, such as being expected to keep up a smile or politely respond to aggression. This work is often expected of retail and service employees, particularly women, and is usually uncompensated.
-->

<a id="ref-ch29fn1"></a><sup>[1](#ref-ch29fn1-marker)</sup> 情感劳动是指管理他人情绪的工作，例如被期望保持微笑或礼貌地回应攻击性。这项工作通常是零售和服务员工，尤其是女性的期望，而且通常是无偿的。

<!-- English original
<a id="ref-ch29fn2"></a><sup>[2](#ref-ch29fn2-marker)</sup> [Jennifer Davis on hero culture](http://confreaks.tv/presenters/jennifer-davis) (DevOpsDays Boston 2014) , [John Sawers on emotions](https://youtu.be/Mc5HJSsYB7A) (DevOpsDays Boston 2017), [Emily Gorcenski on strength and emotional labor](https://www.usenix.org/conference/srecon17europe/program/presentation/gorcenski) (SREcon17 EMEA), [Jaime Woo on psychological safety](https://youtu.be/AttVD__QrAo) (SREcon18 Americas), and <em>many</em> others.
-->

<a id="ref-ch29fn2"></a><sup>[2](#ref-ch29fn2-marker)</sup> [詹妮弗戴维斯论英雄文化](http://confreaks.tv/presenters/jennifer-davis)（DevOpsdays Boston 2014），[John Sawers on Emotions](https://youtu.be/Mc5HJSsYB7A)（DevopsDays Boston 2017），[Emily Gorcenski on Strength and 情感劳动](https://www.usenix.org/conference/srecon17europe/program/presentation/gorcenski) (SRECON17 EMEA)、[Jaime Woo 关于心理安全](https://youtu.be/AttVD__QrAo) (Srecon18 Americas) 和 <em>许多</em> 其他。

<!-- English original
<a id="ref-ch29fn3"></a><sup>[3](#ref-ch29fn3-marker)</sup> Note that there are also many brain disorders that can cause mental symptoms—for example, stroke, Alzheimer’s disease, and traumatic brain injury. Although not classified as mental disorders due to the different cause and prognosis, they are likely to benefit from similar accommodations in the workplace.
-->

<a id="ref-ch29fn3"></a><sup>[3](#ref-ch29fn3-marker)</sup> 请注意，还有许多脑部疾病会导致精神症状——例如中风、阿尔茨海默病和创伤性脑损伤。尽管由于不同原因和预后而未归类为精神障碍，但它们可能会从工作场所的类似便利中受益。

<!-- English original
<a id="ref-ch29fn4"></a><sup>[4](#ref-ch29fn4-marker)</sup> Different sources cite a range of numbers; I have seen reported lifetime rates from 15% through 70% depending on what specifically is being measured and how. For instance, it is common to study mental illnesses apart from neurodevelopmental disorders; also, studies that monitor rates of self-reported symptoms will differ from studies that monitor rates of diagnosis. For further reading on these numbers, see [<em>https://www.cdc.gov/mentalhealth/learn/index.htm</em>](https://www.cdc.gov/mentalhealth/learn/index.htm).
-->

<a id="ref-ch29fn4"></a><sup>[4](#ref-ch29fn4-marker)</sup> 不同的来源引用了一系列数字；我见过报告的终生率从 15% 到 70%，具体取决于具体的测量方式和方式。例如，除了神经发育障碍之外，研究精神疾病是很常见的；此外，监测自我报告症状率的研究将不同于监测诊断率的研究。有关这些数字的进一步阅读，请参阅 [<em>https://www.cdc.gov/mentalhealth/learn/index.htm</em>](https://www.cdc.gov/mentalhealth/learn/index.htm)。

<!-- English original
<a id="ref-ch29fn5"></a><sup>[5](#ref-ch29fn5-marker)</sup> In a typical life span in the United States, you have about a 1 in 2 chance of being diagnosed with any mental disorder, and about a 1 in 3 chance of being diagnosed with any cancer. (Source: [<em>https://www.cancer.org/cancer/cancer-basics/lifetime-probability-of-developing-or-dying-from-cancer.html</em>](https://www.cancer.org/cancer/cancer-basics/lifetime-probability-of-developing-or-dying-from-cancer.html).)
-->

<a id="ref-ch29fn5"></a><sup>[5](#ref-ch29fn5-marker)</sup> 在美国的典型寿命中，您被诊断出患有任何精神障碍的机会大约是 2 分之一，而被诊断出患有任何癌症的机会大约是 3 分之一。（来源：[<em>https://www.cancer.org/cancer/cancer-basics/lifetime-probability-of-developing-or-dying-from-cancer.html</em>](https://www.cancer.org/cancer/cancer-basics/lifetime-probability-of-developing-or-dying-from-cancer.html)。）

<!-- English original
<a id="ref-ch29fn6"></a><sup>[6](#ref-ch29fn6-marker)</sup> Crazy is considered a slur by mental disorder advocates, who discourage its use under any circumstances other than by those with mental disorders describing themselves (i.e., “reclaiming” it). Also regarded as slurs are any other terms that use a mental disorder as a negative comparison: “insane,” “nuts,” “retarded,” and so on.
-->

<a id="ref-ch29fn6"></a><sup>[6](#ref-ch29fn6-marker)</sup> Crazy 被精神障碍倡导者认为是一种诽谤，他们不鼓励在任何情况下使用精神障碍描述自己的人（即“回收”它）。也被视为诽谤的是任何其他使用精神障碍作为负面比较的术语：“疯狂”、“坚果”、“智障”等等。

<!-- English original
<a id="ref-ch29fn7"></a><sup>[7](#ref-ch29fn7-marker)</sup> Any mental disorder can vary in severity from person to person. Referring to a disorder as severe is a statement about trends across the population, rather than any statement about particular individuals.
-->

<a id="ref-ch29fn7"></a><sup>[7](#ref-ch29fn7-marker)</sup> 任何精神障碍的严重程度因人而异。将疾病称为严重是关于人群趋势的陈述，而不是任何关于特定个体的陈述。

<!-- English original
<a id="ref-ch29fn8"></a><sup>[8](#ref-ch29fn8-marker)</sup> For example, women are up to twice as likely to be diagnosed with depression or anxiety as men. (Source: [<em>http://www.who.int/mental_health/prevention/genderwomen/en/</em>](http://www.who.int/mental_health/prevention/genderwomen/en/).)
-->

<a id="ref-ch29fn8"></a><sup>[8](#ref-ch29fn8-marker)</sup> 例如，女性被诊断出患有抑郁症或焦虑症的可能性是男性的两倍。（来源：[<em>http://www.who.int/mental_health/prevention/genderwomen/en/</em>](http://www.who.int/mental_health/prevention/genderwomen/en/)。）

<!-- English original
<a id="ref-ch29fn9"></a><sup>[9](#ref-ch29fn9-marker)</sup> A term originating in the LGBTQ+ community, referring to hiding parts of your identity that society discriminates against. Living a closeted life is incredibly psychologically harmful, but so is discrimination, forcing people who can hide into choosing between two bad options.
-->

<a id="ref-ch29fn9"></a><sup>[9](#ref-ch29fn9-marker)</sup> 起源于 LGBTQ+ 社区的术语，指的是隐藏社会歧视的部分身份。过着封闭的生活在心理上是非常有害的，但歧视也是如此，迫使那些可以隐藏在两个糟糕选择之间做出选择的人也是如此。

<!-- English original
<a id="ref-ch29fn10"></a><sup>[10](#ref-ch29fn10-marker)</sup> The risk of over-concentrating responsibility or knowledge in a team such that it would be vulnerable to a particular member having a bus-related accident. (Source: [<em>https://en.wikipedia.org/wiki/Bus_factor</em>](https://en.wikipedia.org/wiki/Bus_factor).)
-->

<a id="ref-ch29fn10"></a><sup>[10](#ref-ch29fn10-marker)</sup> 在团队中过度集中责任或知识的风险，使其容易受到与公共汽车相关的事故的特定成员的影响。（来源：[<em>https://en.wikipedia.org/wiki/Bus_factor</em>](https://en.wikipedia.org/wiki/Bus_factor)。）

<!-- English original
<a id="ref-ch29fn11"></a><sup>[11](#ref-ch29fn11-marker)</sup> Thanks to Marianne Bellotti for the phrasing.
-->

<a id="ref-ch29fn11"></a><sup>[11](#ref-ch29fn11-marker)</sup> 感谢 Marianne Bellotti 的措辞。

<!-- English original
<a id="ref-ch29fn12"></a><sup>[12](#ref-ch29fn12-marker)</sup> As a former employee of Harvard University, I want to call that institution out as doing this very well. Each job listing contains enough information to look up salary ranges, available insurance plans, union membership, tuition coverage, and any other benefits before you even apply.
-->

<a id="ref-ch29fn12"></a><sup>[12](#ref-ch29fn12-marker)</sup> 作为哈佛大学的前雇员，我想把该机构称为在这方面做得很好。每个职位列表都包含足够的信息，以在您申请之前查找工资范围、可用的保险计划、工会会员资格、学费保险和任何其他福利。

<!-- English original
<a id="ref-ch29fn13"></a><sup>[13](#ref-ch29fn13-marker)</sup> [Joblint](http://joblint.org) is available online, or runnable locally from this [GitHub page](https://github.com/rowanmanning/joblint/). The GitHub project also accepts pull requests if you want to add further rules.
-->

<a id="ref-ch29fn13"></a><sup>[13](#ref-ch29fn13-marker)</sup> [JobLint](http://joblint.org) 可在线获取，或可从此 [GitHub 页面](https://github.com/rowanmanning/joblint/) 本地运行。如果要添加更多规则，GitHub 项目还接受拉取请求。

<!-- English original
<a id="ref-ch29fn14"></a><sup>[14](#ref-ch29fn14-marker)</sup> This might even be illegal, depending on your state, as many are moving to ban the question outright.
-->

<a id="ref-ch29fn14"></a><sup>[14](#ref-ch29fn14-marker)</sup> 这甚至可能是非法的，取决于您所在的州，因为许多人正在采取行动彻底禁止这个问题。

<!-- English original
<a id="ref-ch29fn15"></a><sup>[15](#ref-ch29fn15-marker)</sup> Privacy engineering principles apply here, too, of course.
-->

<a id="ref-ch29fn15"></a><sup>[15](#ref-ch29fn15-marker)</sup> 当然，隐私工程原则也适用于此。

<!-- English original
<a id="ref-ch29fn16"></a><sup>[16](#ref-ch29fn16-marker)</sup> Unlimited vacation policies have seen rapid adoption because they avoid the accounting liability from accrued vacation days. They are not inherently pro-employee, and although evidence is limited, they might even result in employees taking fewer vacation days.
-->

<a id="ref-ch29fn16"></a><sup>[16](#ref-ch29fn16-marker)</sup> 无限的假期政策得到了快速采用，因为它们避免了累积假期的会计负债。他们本质上不是支持员工，尽管证据有限，但他们甚至可能导致员工休假的时间更少。

<!-- English original
<a id="ref-ch29fn17"></a><sup>[17](#ref-ch29fn17-marker)</sup> Thanks to Amy Tobey for this suggestion.
-->

<a id="ref-ch29fn17"></a><sup>[17](#ref-ch29fn17-marker)</sup> 感谢 Amy Tobey 的建议。

<!-- English original
<a id="ref-ch29fn18"></a><sup>[18](#ref-ch29fn18-marker)</sup> A full discussion of remote workplaces deserves a chapter in its own right, but consider [<em>https://www.remoteonly.org</em>](https://www.remoteonly.org) and [<em>https://stackoverflow.blog/2017/02/08/means-remote-first-company/</em>](https://stackoverflow.blog/2017/02/08/means-remote-first-company/) as a starting point.
-->

<a id="ref-ch29fn18"></a><sup>[18](#ref-ch29fn18-marker)</sup> 对远程工作场所的全面讨论本身就值得一章，但将 [<em>https://www.remoteonly.org</em>](https://www.remoteonly.org) 和 [<em>https://stackoverflow.blog/2017/02/08/means-remote-first-company/</em>](https://stackoverflow.blog/2017/02/08/means-remote-first-company/) 视为起点。

<!-- English original
<a id="ref-ch29fn19"></a><sup>[19](#ref-ch29fn19-marker)</sup> This is a very intentional example: events centered around alcohol consumption are often unsafe for people with mental disorders. Alcohol can be a mental disorder symptom trigger, many people with PTSD feel unsafe around alcohol consumption, and many mental disorders are a risk factor for developing substance-abuse disorders.
-->

<a id="ref-ch29fn19"></a><sup>[19](#ref-ch29fn19-marker)</sup> 这是一个非常有意的例子：以饮酒为中心的事件对于精神障碍患者来说往往是不安全的。酒精可能是一种精神障碍症状，许多 PTSD 患者对饮酒感到不安全，许多精神障碍是发生药物滥用障碍的危险因素。

<!-- English original
<a id="ref-ch29fn20"></a><sup>[20](#ref-ch29fn20-marker)</sup> C-PTSD is a form of PTSD resulting from prolonged abuse or neglect, often during childhood. People with C-PTSD usually have different symptoms and triggers than those whose PTSD stems from experiences like battlefield trauma or survivor’s guilt.
-->

<a id="ref-ch29fn20"></a><sup>[20](#ref-ch29fn20-marker)</sup> C-PTSD 是一种 PTSD 形式，由于长时间的虐待或忽视而导致，通常是在童年时期。患有 C-PTSD 的人通常与 PTSD 源于战场创伤或幸存者内疚等经历的人有不同的症状和触发因素。

<!-- English original
<a id="ref-ch29fn21"></a><sup>[21](#ref-ch29fn21-marker)</sup> Such as [O’Reilly Safari](https://www.oreilly.com/safari).
-->

<a id="ref-ch29fn21"></a><sup>[21](#ref-ch29fn21-marker)</sup> 例如 [O'Reilly Safari](https://www.oreilly.com/safari)。
