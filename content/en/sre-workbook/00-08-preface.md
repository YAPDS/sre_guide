{
  "title": "Preface",
  "heading": "Preface",
  "weight": 7,
  "translationKey": "sre-workbook/00-08-preface",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/preface01.html",
  "previous": "00-07-foreword-ii",
  "following": "01-how-sre-relates-to-devops"
}

<a id="ref-preface"></a>

When we wrote the original [<em>Site Reliability Engineering</em> book](http://bit.ly/2kIcNYM), we had a goal: explain the philosophy and the principles of production engineering and operations at Google. The book was our attempt to share our teams’ best practices and lessons with the rest of the computing world. We assumed that the SRE book might appeal to a modest number of engineers working in large, reliability-conscious endeavors, and that both the quantity and the focus of the content would tend to limit the book’s appeal.

As it turned out, we were happily mistaken on both counts.

To our surprise and delight, the SRE book was a best-seller in computing for an exhilarating period after its release, and it was not just being sold or downloaded; it was being <em>read</em>. We received questions from around the world about the book, the team, the practices, and the outcomes. We were asked to speak about chapters, approaches, and incidents. We found ourselves in the unexpected position of having to turn down outside requests because we were out of cycles.

Like most success disasters, the SRE book created an opportunity to respond with human effort (“Hire more people! Do more speaking engagements!”) or with something more scalable. And being SREs, it will surprise few readers that we gravitated toward the latter approach. We decided to write a second SRE book—one that expanded on the content we were most frequently being asked to speak about, and that addressed the most common questions readers had about the first book.

Out of the many different questions, requests, and comments we received about the first SRE book, two themes were particularly interesting to us; if left unaddressed, they were barriers to putting SRE’s lessons to productive use. These themes are colloquially summarized as:

- Principles are interesting, but how do I turn them into practice in <em>my</em> project/team/company?
- SRE’s approach would not work for me; it is feasible only in Google’s culture, and makes sense only at Google’s scale.

The purpose of this second SRE book is (a) to add more implementation detail to the principles outlined in the first volume, and (b) to dispel the idea that SRE is implementable only at “Google scale” or in “Google culture.”

This volume is a <em>companion</em> to the previous work—not a new version. The two books should be taken together as a pair. You will get the most from this book if you’re already familiar with its predecessor. The first SRE book is available [online for free](http://www.google.com/sre).

By design, the structure of this book roughly follows the structure of the first volume. We want you to be able to read the chapters in tandem. Each chapter in this volume assumes you’re familiar with its counterpart from the previous work; our goal is to allow you to jump back and forth between principle and practice as you go. That way, you can use both volumes as ongoing references.

Next, a word about ethos: We heard from some readers that while describing Google’s journey toward better operations we concentrated too much on <em>just us</em>. Some readers suggested that we were too removed from the practicalities of the world outside Google, and failed to address [the interaction of our ideas](http://bit.ly/2J5S63y) with the principles of DevOps. That’s an entirely fair criticism that we’ve tried to take to heart in this volume.

However, we do think that the highly opinionated nature of SRE contributes to its usefulness as a discipline. To us that’s a feature, not a bug. We do not advocate that SRE is the only way (or even universally the best way) to build and operate highly reliable systems. It’s just the way that has been most successful for us.

We’ll also spend a few words talking about how SRE and DevOps relate to each other. The important point to keep in mind is that they are not in conflict.

We’d like to acknowledge up front that this volume is necessarily incomplete. The SRE discipline is a broad field even inside the confines of Google, and it is evolving even faster now that it’s practiced widely outside of Google. Rather than go broad and superficial, we focused this volume to answer the most requested implementation details from the first volume.

Finally, this volume and its predecessor are not intended to be gospel. Please don’t treat them that way. Even after all these years, we’re still finding conditions and cases that cause us to tweak (or in some cases, replace) previously firmly held beliefs. SRE is a journey as much as it is a discipline.

We hope that you enjoy what you read in these pages and find the book useful. Assembling it has been a labor of love. We’re delighted that there’s a growing and skilled community of SRE professionals with whom we can learn and improve.

As always, your direct feedback is much appreciated. It teaches us something valuable every time you contribute it.

> <a id="ref-how_to_read_this_book"></a>
>
> **How to Read This Book**
>
> This book is the companion volume to Google’s first book, [<em>Site Reliability Engineering</em>](http://bit.ly/2kIcNYM). To get the most out of this volume, we recommend that you have read, or can refer to, the first SRE book (available to read online for free at [<em>google.com/sre</em>](http://google.com/sre)). The two works complement each other in the following ways:
>
> - The previous work was an introduction to principles and philosophy. This volume concentrates on how those principles are applied. (In a few areas—particularly configuration management and canarying—we also cover some new ground to provide background for the practical treatment of other subjects.)
> - The earlier volume concentrated exclusively on how SRE is practiced at Google. This work includes perspectives from a number of other firms—from traditional enterprises (including The Home Depot and the <em>New York Times</em>) to digital natives (Evernote, Spotify, and others).
> - The first book didn’t directly refer to the larger operations community—especially DevOps—whereas this book speaks directly to how SRE and DevOps relate to each other.
>
> This volume assumes that you will bounce between this volume and its predecessor. You might, for example, read [Chapter 4, “Service Level Objectives”](http://bit.ly/2szBKsK) in the first book and then read its implementation complement ([Chapter 2](02-implementing-slos.md#ref-implementing_slos)) in this volume.
>
> This book assumes that every chapter is just the starting point for a longer discussion and journey. Accordingly, this book is intended to be a conversation starter rather than the last word.
>
> —The Editors

<a id="ref-_conventions_used_in_this_book"></a>

<a id="sec-1"></a>

## Conventions Used in This Book

The following typographical conventions are used in this book:

**<em>Italic</em>**

Indicates new terms, URLs, email addresses, filenames, and file extensions.

**`Constant width`**

Used for program listings, as well as within paragraphs to refer to program elements such as variable or function names, databases, data types, environment variables, statements, and keywords.

**<strong>`Constant width bold`</strong>**

Shows commands or other text that should be typed literally by the user.

**<em>`Constant width italic`</em>**

Shows text that should be replaced with user-supplied values or by values determined by context.

> **Tip**
>
> This element signifies a tip or suggestion.

> **Note**
>
> This element signifies a general note.

> **Warning**
>
> This element indicates a warning or caution.

<a id="ref-_safari_books_online"></a>

<a id="sec-2"></a>

## O’Reilly Safari

> **Note**
>
> [<em>Safari</em>](http://oreilly.com/safari) (formerly Safari Books Online) is a membership-based training and reference platform for enterprise, government, educators, and individuals.

Members have access to thousands of books, training videos, Learning Paths, interactive tutorials, and curated playlists from over 250 publishers, including O’Reilly Media, Harvard Business Review, Prentice Hall Professional, Addison-Wesley Professional, Microsoft Press, Sams, Que, Peachpit Press, Adobe, Focal Press, Cisco Press, John Wiley &amp; Sons, Syngress, Morgan Kaufmann, IBM Redbooks, Packt, Adobe Press, FT Press, Apress, Manning, New Riders, McGraw-Hill, Jones &amp; Bartlett, and Course Technology, among others.

For more information, please visit [<em>http://oreilly.com/safari</em>](http://www.oreilly.com/safari).

<a id="ref-_how_to_contact_us"></a>

<a id="sec-3"></a>

## How to Contact Us

Please address comments and questions concerning this book to the publisher:

- O’Reilly Media, Inc.
- 1005 Gravenstein Highway North
- Sebastopol, CA 95472
- 800-998-9938 (in the United States or Canada)
- 707-829-0515 (international or local)
- 707-829-0104 (fax)

We have a web page for this book, where we list errata, examples, and any additional information. You can access this page at [<em>http://bit.ly/siteReliabilityWkbk</em>](http://bit.ly/siteReliabilityWkbk).

To comment or ask technical questions about this book, send email to [<em>bookquestions@oreilly.com</em>](mailto:bookquestions@oreilly.com).

For more information about our books, courses, conferences, and news, see our website at [<em>http://www.oreilly.com</em>](http://www.oreilly.com).

Find us on Facebook: [<em>http://facebook.com/oreilly</em>](http://facebook.com/oreilly)

Follow us on Twitter: [<em>http://twitter.com/oreillymedia</em>](http://twitter.com/oreillymedia)

Watch us on YouTube: [<em>http://www.youtube.com/oreillymedia</em>](http://www.youtube.com/oreillymedia)

<a id="ref-acknowledgments"></a>

<a id="sec-4"></a>

## Acknowledgments

This book is the product of the enthusiastic and generous contributions of more than 100 people, including authors, tech writers, and reviewers. Each chapter has a byline for the individual authors and tech writers. We’d also like to take a moment to thank everyone not listed there.

We would like to thank the following reviewers for providing valuable (and sometimes pointed) feedback: Abe Hassan, Alex Perry, Cara Donnelly, Chris Jones, Cody Smith, Dermot Duffy, Jarrod Todd, Jay Judkowitz, John T. Reese, Liz Fong-Jones, Mike Danese, Murali Suriar, Narayan Desai, Niccolò Cascarano, Ralph Pearson, Salim Virji, Todd Underwood, Vivek Rau, and Zoltan Egyed.

We would like to express our deepest appreciation to the following people for serving as our overall quality bar for this volume. They made substantial contributions throughout the entire volume: Alex Matey, Max Luebbe, Matt Brown, and JC van Winkel.

As the leaders of Google SRE, Benjamin Treynor Sloss and Ben Lutch were this book’s primary executive sponsors within Google; their strong and unwavering belief in a follow-up project that was a worthy companion of the first SRE book was essential to making this book happen.

While the authors and technical writers are specifically acknowledged in each chapter, we’d like to recognize those that contributed to each chapter by providing thoughtful input, discussion, and review. In chapter order, they are:

- <strong>[Chapter 2](02-implementing-slos.md#ref-implementing_slos):</strong> Javier Kohen, Patrick Eaton, Richard Bondi, Yaniv Aknin
- <strong>[Chapter 4](04-monitoring.md#ref-monitoring):</strong> Alex Matey, Clint Pauline, Cody Smith, JC van Winkel, Ola Kłapcińska, Štěpán Davidovič
- <strong>[Chapter 5](05-alerting-on-slos.md#ref-alerting_on_slos):</strong> Alex Matey, Clint Pauline, Cody Smith, Iain Cooke, JC van Winkel, Štěpán Davidovič
- <strong>[Chapter 6](06-eliminating-toil.md#ref-eliminating_toil):</strong> Dermot Duffy, James O’Keeffe, Stephen Thorne
- <strong>[Chapter 7](07-simplicity.md#ref-simplicity):</strong> Mark Brody
- <strong>[Chapter 8](08-on-call.md#ref-on_call):</strong> Alex Perry, Alex Hidalgo, David Huska, Sebastian Kirsch, Sabrina Farmer, Steven Carstensen, Liz Fong-Jones, Nandu Shah (Evernote), Robert Holley (Evernote)
- <strong>[Chapter 9](09-incident-response.md#ref-incident_response):</strong> Alex Hidalgo, Alex Matey, Alex Perry, Dave Rensin, Matt Brown, Tor Gunnar Houeland, Trevor Strohman
- <strong>[Chapter 10](10-postmortem-culture-learning-from-failure.md#ref-postmortem_culture_learning_from_failure):</strong> John T. Reese
- <strong>[Chapter 11](11-managing-load.md#ref-managing_load):</strong> Daniel E. Eisenbud, Dave Rensin, Dmitry Nefedkin, Dževad Trumić, Edward Wu (Niantic), JC van Winkel, Lucas Pereira, Luke Stone, Matt Brown, Natalia Sakowska, Niall Richard Murphy, Phil Keslin (Niantic), Rita Sodt, Scott Devoid, Simon Donovan, Tomasz Kulczyński
- <strong>[Chapter 12](12-introducing-non-abstract-large-system-design.md#ref-introducing_non_abstract_large_system_des):</strong> Ivo Krka, Matt Brown, Nicky Nicolosi, Tanya Reilly
- <strong>[Chapter 13](13-data-processing-pipelines.md#ref-data_processing_pipelines):</strong> Bartosz Janota (Spotify), Cara Donnelly, Chris Farrar, Johannes Rußek (Spotify), Max Charas, Max Luebbe, Michelle Duffy, Nelson Arapé (Spotify), Riccardo Petrocco (Spotify), Rickard Zwahlen (Spotify), Robert Stephenson (Spotify), Steven Thurgood
- <strong>[Chapter 14](14-configuration-design-and-best-practices.md#ref-configuration_design_and_best_practices):</strong> Charlene Perez, Dave Cunningham, Dave Rensin, JC van Winkel, John Reese, Stephen Thorne
- <strong>[Chapter 15](15-configuration-specifics.md#ref-configuration_specifics):</strong> Alex Matey, Bo Shi, Charlene Perez, Dave Rensin, Eric Johnson, Juliette Benton, Lars Wander, Mike Danese, Narayan Desai, Niall Richard Murphy, Štěpán Davidovič, Stephen Thorne
- <strong>[Chapter 16](16-canarying-releases.md#ref-canarying_releases):</strong> Alex Matey, Liz Fong-Jones, Max Luebbe
- <strong>[Chapter 17](17-identifying-and-recovering-from-overload.md#ref-identifying_and_recovering_from_overload):</strong> Andrew Harvey, Aleksander Szymanek, Brad Kratochvil, Ed Wehrwein, Duncan Sargeant, Jessika Reissland, Matt Brown, Piotr Sieklucki and Thomas Adamcik
- <strong>[Chapter 18](18-sre-engagement-model.md#ref-sre_engagement_model):</strong> Brian Balser (<em>New York Times</em>), Deep Kapadia (<em>New York Times</em>), Michelle Duffy, Xavier Llorà
- <strong>[Chapter 19](19-sre-reaching-beyond-your-walls.md#ref-sre_reaching_beyond_your_walls):</strong> Matt Brown
- <strong>[Chapter 20](20-sre-team-lifecycles.md#ref-sre_team_lifecycles):</strong> Brian Balser (<em>New York Times</em>), Christophe Kalt, Daniel Rogers, Max Luebbe, Niall Richard Murphy, Ramón Medrano Llamas, Richard Bondi, Steven Carstensen, Stephen Thorne, Steven Thurgood, Thomas Wright
- <strong>[Chapter 21](21-organizational-change-management-in-sre.md#ref-organizational_change_management_in_sre):</strong> Dave Rensin, JC Van Winkel, Max Luebbe, Ronen Louvton, Stephen Thorne, Tom Feiner, Tsiki Rosenman

We are also grateful to the following contributors, who supplied significant expertise or resources, or had some otherwise excellent effect on this work: Caleb Donaldson, Charlene Perez, Evan Leonard, Jennifer Petoff, Juliette Benton, and Lea Miller.

We very much appreciate the thoughtful and in-depth feedback that we received from industry reviewers: Mark Burgess, David Blank-Edelman, John Looney, Jennifer Davis, Björn Rabenstein, Susan Fowler, Thomas A. Limoncelli, James Meickle, Theo Schlossangle, Jez Humble, Alice Goldfuss, Arup Chakrabarti, John Allspaw, Angus Lees, Eric Liang, Brendan Gregg, and Bryan Liles.

We would like to extend a special thanks to Shylaja Nukala, who generously committed the time and skills of the SRE Technical Writing Team. She enthusiastically supported their necessary and valued efforts.

Thanks also to the O’Reilly Media team—Virginia Wilson, Kristen Brown, Rachel Monaghan, Nikki McDonald, Melanie Yarbrough, and Gloria Lukos—for their help and support making the book a reality in our ambitious timeline.

And an <em>extra</em> special thanks to Niall Richard Murphy: despite the fact that he moved on from Google before this book hit the shelves, his continual insights and dedication were crucial for getting a goodly portion of meaningful content over the finish line. His leadership, thoughtfulness, tenacity, and wit are nothing short of inspirational!

Finally, the editors would also like to personally thank the following people:

- <strong>Betsy Beyer:</strong> To Grandmother, my go-to source for encouragement, inspiration, popcorn, pep, and puzzling. You made both this book and my everyday life better! To Duzzie, Hammer, Joan, Kiki, and Mini (note the alphabetical order—ha!) who helped shape me into the obsessive writer slash person I am today. And of course, Riba, for providing the DMD and other provisions necessary to fuel this effort.
- <strong>Niall Richard Murphy:</strong> To Léan, Oisín, Fiachra, and Kay, north stars. To someone whose protestations of self-interest are entirely out of odds with how he acts. To Sharon, more influential than she knows. To Alex, in a light-filled sitting room, with a cup of tea, a book, a box of dice, and thou.
- <strong>Stephen Thorne:</strong> To my mum and dad, who have always encouraged me to push myself. To my wife, Elspeth. To my colleagues who have given me more respect and encouragement than I think I deserve: Ola, Štěpán, Perry, and David.
- <strong>Dave Rensin:</strong> After I wrote my first book, I swore I’d never write another. That was six books ago and I say exactly the same thing each time. To my wife, Lia, who gives me the space to do it and never says “I told you so.” (Even though she tells me so.) To my colleagues at Google—and particularly to the family of SRE—who have taught me more these last few years about production engineering at scale than I had learned in the previous 20. Finally, to Benjamin Treynor Sloss, who interviewed me and convinced me to come to Google in the first place.
- <strong>Kent Kawahara:</strong> To my parents, Denby and Setsuko, and my Aunt Asako for helping me get to where I am. To my siblings, Randy and Patti, for their support over the years. To my wife, Angela, and my sons, Ryan, Ethan, and Brady, for their love and support. Finally, to the core team of Dave, Betsy, Niall, Juliette, and Stephen, I feel honored to have worked with you on this project.
