{
  "title": "18. Introduction to Machine Learning for SRE",
  "heading": "Chapter 18. Introduction to Machine Learning for SRE",
  "weight": 25,
  "translationKey": "seeking-sre/18-introduction-to-machine-learning-for-sre",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch18.html",
  "previous": "17-engineering-for-data-durability",
  "following": "19-00-part-iii-sre-best-practices-and-technologies"
}

<a id="ref-introduction_to_machine_learning_for_sre"></a>

<em>Ricardo Amaro, Acquia</em>

<a id="ref-why_use_machine_learning_for_srequestion"></a>

## Why Use Machine Learning for SRE?

<a id="ref-ch18.html0"></a><a id="ref-ch18.html1"></a><a id="ref-ch18.html2"></a>In <a id="ref-idm45637752093768"></a>clear and simple words: because it makes sense and mostly because we (now) can.

SRE, fundamentally, is what happens when you ask a software engineer to design an operations function.<sup><a id="ref-ch18fn1-marker"></a>[1](#ref-ch18fn1)</sup>

This chapter is based on the [presentation I did at DrupalCon Vienna](https://events.drupal.org/vienna2017/sessions/intelligent-automation-and-machine-learning-site-reliability-engineering). Here we will be exploring some machine learning solutions for a few SRE open questions:

- How do we automate those repetitive tasks that just generate toil and that no one wants to do?
- How do we look at data and preview what’s going to happen to our system in the future?
- How do we reinforce “applying software engineering to an operations function”?

The automation of operation processes is a critical target we pursue. As artificial intelligence (AI) and machine learning get better, the tasks that we can automate increase. If we keep the historical data to programmatically react to something new, we will be able to fix the issue beforehand because the system will alert us as to what is going to happen instead of having someone manually analyzing the past results and trying to preview the future.

> <a id="ref-idm45637752087304"></a><em>I’ve just picked up a fault in the AE35 unit. It’s going to go 100% failure in 72 hours.</em>
>
> HAL 9000, <em>2001: A Space Odyssey</em>

That gives us the chance to use our time for more innovative tasks and feature development. Although this certainly is not an overnight achievement, lately we have seen the line between the work of machines and humans grow thin. Through the advances that machine learning and automation can offer, we can enable greater productivity among teams and businesses.

I’ve tried to make this chapter as simple as possible because it is intended for people who want to learn some basics about how to explore and improve automated response on critical systems and lower the level of manual operational work. The goal here is not to dive too deeply into machine learning (see the references at the end of the chapter) but just to give you an idea of how easy it is to get started playing with some of these techniques. Therefore, I go over the basics of AI implementations and then give some examples for using machine learning techniques, behavioral analytics, statistics, and specific tools for this domain.

<a id="ref-why_and_how_should_my_company_be_engaging"></a>

## Why and How Should My Company Be Engaging in This?

A few major and medium-sized companies are adopting AI and machine learning technology for its usefulness in augmenting human understanding of complex interaction and datasets by uncovering the unknowns. This enables preventing toil that could have been avoided and also frees resources to be more innovative and creative, bringing value to the businesses. That is the job of the SRE.

<a id="ref-some_sre_problems_machine_learning_can_he"></a>

### Some SRE Problems Machine Learning Can Help Solve

<a id="ref-idm45637752075176"></a>Supposedly, we could solve all the problems that arise for SREs using techniques of automatic treatment of routines and carefully observing all past events, inferring strategies for regeneration of processes and services. But that day is yet to come, and we now can foresee such horizons only by investigating innovative forms of automation that subtly arrive to our work in the form of AI.

In my day job, we have several thousands of instances running, supporting a huge number of production sites. They are generating dozens of petabytes of data transferred from several data centers and the corresponding volume of logs and metrics. Although this can seem overwhelming at first, we are continually automating and trying to find ways in which the machines can do the job for us. Nevertheless, alerts exist, in some amount, that might get out of hand if left unchecked.

Here is a list of some operational challenges that we would like to solve in order to improve the SRE function:

- Automate noise reduction to filter out a specific stream
- Look for outliers with anomaly detection—for example, cluster malfunctions.
- Automate workflows around “situations,” not individual alerts.
- Automate ticket categorization based on patterns of behavior.
- Forecast short-term for service levels and long-term for capacity planning.

In addition to these are other existing solutions—for example, for text analysis like spam filtering, sentiment analysis, and information extraction.

All of these will hopefully reduce toil and alerts for humans by letting the machine do its job.

<a id="ref-awakening_of_applied_ai"></a>

## The Awakening of Applied AI

<a id="ref-idm45637752080344"></a>As senior site reliability engineer at my organization, I tend to search for long-term solutions that make the machine do the work for us—the best path to reach durable automation.

This is the story of an investigation that is still ongoing. It has left me sometimes frustrated, there being so many complex software options (see [Figure 18-1](#ref-different_software_for_machine_learningdo)), apart from a lot of work and hours spent collecting server data, arranging it, and processing it. But on one of those tiring nights, after putting the kids to bed, I sat down and randomly picked up a movie from 1968 to watch. This single masterpiece, produced 50 years ago, had so much to do with this research that it inspired me with a few clear ideas about what we could do. <a id="ref-idm45637752064040"></a><a id="ref-idm45637752062552"></a>Kubrick’s <em>2001: A Space Odyssey</em> has an almost encrypted message that intelligence is the higher paradigm of evolution; it combines science, technology, philosophy, history, memory—much like AI combines them. The movie’s only problem was that it was too generous in foreseeing the future that would happen for the year 2001. It’s 2018 and we’re not quite there yet. The visionary for the movie was <a id="ref-idm45637752057544"></a>Arthur C. Clarke, who combined AI with a Fully Automated Service capable of forecasting system and hardware failures hours in advance. <a id="ref-idm45637752058568"></a>HAL 9000 is the dream (or the nightmare) of a self-sustained, self-regulated, and flawless machine that serves both the crew and the mission in order to achieve the objectives defined by humans. I strongly believe that we are now, in 2018, very close to <em>2001</em>’s incredible imagined achievements.

Data science and machine learning software have been available for some time now. The languages they use makes them more reachable by engineers to explore new ways to apply machine learning. In [Figure 18-1](#ref-different_software_for_machine_learningdo), we see Python and the R language being the clear winners in this field. Notably, Anaconda, TensorFlow, and scikit-learn all use Python for interfacing with the user. For the hands-on section later in this chapter, we use TensorFlow, Python, and some Keras.

<a id="ref-different_software_for_machine_learningdo"></a>

![Different software for machine learning.](assets/ssre_1801.png)

<em>Figure 18-1. Different software for machine learning (source: [<em>https://www.kdnuggets.com/2017/05/poll-analytics-data-science-machine-learning-software-leaders.html</em>](https://www.kdnuggets.com/2017/05/poll-analytics-data-science-machine-learning-software-leaders.html))</em>

<a id="ref-what_is_machine_learningquestion_mark"></a>

## What Is Machine Learning?

<a id="ref-ch18.html3"></a>Machine learning <a id="ref-idm45637752050264"></a>refers to the statistical methods used to create algorithms that <em>learn</em> to improve performance over time, with increased emphasis on using computers to statistically estimate complicated functions and proving confidence intervals around these functions. These methods use two central approaches to statistics: <a id="ref-idm45637752046232"></a><a id="ref-idm45637752044616"></a><em>frequentist estimators</em> and <em>Bayesian inference</em>. The AI market is projected to swell to &#36;3 trillion by 2024, and machine learning, which is a part of AI, is the biggest chunk of this growth.

Every time you use Google Search to find something, every time Facebook recognizes your friend’s face, every time your computer marks something as spam—those are all examples of machine learning. <a id="ref-idm45637752040536"></a>Machine learning works by using <em>intelligent agents</em>.<sup><a id="ref-ch18fn2-marker"></a>[2](#ref-ch18fn2)</sup> An agent is an AI concept; it is anything that can be viewed as perceiving its environment through data or sensors and acting upon that environment through data or sensors and acting upon that environment, toward achieving goals, by actuators and displaying, sending, or writing data.

We can divide most machine learning algorithms into three broad categories: <em>supervised</em> learning, <em>unsupervised</em> learning, and <em>reinforcement</em> learning. [Figure 18-2](#ref-machine_learning_categories) illustrates these categories.

<a id="ref-machine_learning_categories"></a>

![Machine learning categories.](assets/ssre_1802.png)

<em>Figure 18-2. Machine learning categories</em>

<a id="ref-what_do_we_mean_by_learningquestion_mark"></a>

### What Do We Mean by Learning?

<a id="ref-idm45637752031320"></a>Let’s look at a modern definition of learning in terms of the machine:

> <a id="ref-idm45637752029080"></a>A computer program is said to learn from experience E with respect to some class of tasks T and performance measure P, if its performance at tasks in T, as measured by P, improves with experience E.
>
> Tom Mitchell<sup><a id="ref-ch18fn3-marker"></a>[3](#ref-ch18fn3)</sup>

Let’s give a clear example for learning to play checkers:

- <strong>E</strong> = the experience of playing many games of checkers
- <strong>T</strong> = the task of playing checkers.
- <strong>P</strong> = the probability that the program will win the next game

We can solve many kinds of tasks within the three main types of learning:

In <em>supervised learning</em>, the agent receives some examples of input to output and learns a function that maps from input to output. Here are some of supervised learning’s common tasks:

**Classification**

In this type of task, the computer program is asked to specify to which of <em>k</em> categories some input belongs. Example: find if the input server data belongs to either “Healthy,” “Unhealthy,” or some other class.

**Classification with missing inputs**

When some of the inputs might be missing, rather than providing a single classification function, the learning algorithm must learn a set of functions.

**Regression**

A regression task is a kind of machine learning problem that tries to predict a continuous (typically, floating-point) value for an input based on previous information. Example: predict storage usage given a set of features of a server dataset.

In <em>unsupervised learning</em>, the agent learns patterns in the input, despite the fact that no concrete feedback is given. Following is the most common task:

**Clustering**

Clusters of useful input examples are detected. For example, a machine might gradually develop a concept of “good site traffic” and “bad site traffic” without ever having a human teaching intervention.

In <em>reinforcement learning</em>, the agent learns by using rewards (reinforcements). For example, it can be penalized for not spotting a security occurrence in a traffic stream or awarded points for every correct finding. The agent will then do better over time.

Of course, other tasks and types of tasks are possible, like anomaly detection, and there are still many being discovered as of this writing. The types of tasks we list here are intended only as examples of machine learning basics; keep in mind that AI has a larger scope than machine learning.

<a id="ref-from_chess_to_go_how_deep_can_we_diveques"></a>

### From Chess to Go: How Deep Can We Dive?

<a id="ref-ch18.html4"></a>Historically, the reason why AI gained traction in the first place and made huge progress in dedicated computation power has been due to search algorithms and their use in games. Although solving problems using search algorithms tends to be slower, code also needs to be implemented that, most of the time, demands a lot of memory with huge [time complexity](https://en.wikipedia.org/wiki/Time_complexity). This includes not only the MiniMax algorithm, shown in [Figure 18-3](#ref-solving_problems_by_searching_several_lev) solving a simple tic-tac-toe puzzle, but also other search algorithms like <em>Breadth-First Traversal</em>, <em>Depth-First</em> search, <em>A\*</em> search, and many more, which are used in modern games. You can find more information on these in the books referenced in [“Further Reading”](#ref-further_reading-id00007).

<a id="ref-solving_problems_by_searching_several_lev"></a>

![Solving problems by searching several levels of possibilities.](assets/ssre_1803.png)

<em>Figure 18-3. Solving problems by searching several levels of possibilities</em>

To explain better the impact of games on AI development over the years, I would like to tell you a short story about two specific human–machine games. In 1997, in the second of two six-game chess matches, <a id="ref-idm45637752000040"></a><a id="ref-idm45637752000600"></a>Garry Kasparov, the world chess champion, lost a chess game to Deep Blue, a machine from IBM. This outcome got everyone thinking that machines like Deep Blue would solve very important problems.

In 2015, nearly 20 years later, the <a id="ref-idm45637751998248"></a><a id="ref-idm45637751996248"></a><a id="ref-idm45637751995176"></a>ancient Chinese game Go, which has many more possible moves than chess, was won by DeepMind,<sup><a id="ref-ch18fn4-marker"></a>[4](#ref-ch18fn4)</sup> using a program called AlphaGo, via the application of <a id="ref-idm45637751993256"></a><em>deep reinforcement learning</em>, which is a much different approach than using search algorithms. [Table 18-1](#ref-machine-methodologies) compares the two machines and their methodologies.

<table id="ref-machine-methodologies">
<caption><span>Table 18-1. </span>The two machines and their methodologies</caption>
<thead>
<tr>
<th><strong>Deep Blue; Chess; May 1997</strong></th>
<th><strong>DeepMind; AlphaGo; October 2015</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td><ul>
<li><p>Brute force</p></li>
<li><p>Search Algorithm</p></li>
<li><p>Developer: <strong>IBM</strong></p></li>
<li><p>Adversary: Garry Kasparov</p></li>
</ul></td>
<td><ul>
<li><p>Deep learning</p></li>
<li><p>Machine learning</p></li>
<li><p>Developer: <strong>Google</strong></p></li>
<li><p>Adversary: Fan Hui</p></li>
</ul></td>
</tr>
</tbody>
</table>

<a id="ref-idm45637751978104"></a>But the first game that gripped the world’s attention in AI was checkers, with the pioneer Arthur Samuel, who coined the term “machine learning” back in 1959. This first game used alpha–beta pruning. Since then, AI has been alternating between being the key to our civilization’s future and tossed on to technology’s trash heap.

Today it’s absolutely unfair to say “human versus machine” in any of these and other games given that the machines are in a clear position of strength. Over the past few years, we’ve seen AI exploding, mostly due to Graphics Processing Units (GPUs) making parallel processing faster and cheaper as well as a flood of data of every stripe: images, text, transactions, logs—you name it.<a id="ref-idm45637751969096"></a>

<a id="ref-why_nowquestion_mark_what_changed_for_usq"></a>

### Why Now? What Changed for Us?

<a id="ref-idm45637751975640"></a>In the SRE world, deployments are getting faster and faster, and we (humans) can react only so fast. We need to automate more and get decisions right. And we need smarter monitoring.

The rise of AI is happening now because we have enough data<sup><a id="ref-ch18fn5-marker"></a>[5](#ref-ch18fn5)</sup> from all of the big data initiatives out there and cheap GPUs<sup><a id="ref-ch18fn6-marker"></a>[6](#ref-ch18fn6)</sup> for machine learning algorithms to churn on.

In addition, what’s surprising about deep learning is how simple it is. Last decade, no one suspected that we would achieve these incredible results with respect to machine perception problems. Now, it turns out that all you need is <em>sufficiently large</em> parametric models trained with gradient descent on <em>sufficiently many</em> examples.

> It’s not complicated, it’s just a lot of it.
>
> Richard Feynman, in the 1972 interview, Take the World from a Different Point of View

So that gives us a fairly good idea of why we now can do deep learning in such a reachable way and who to blame for the whole thing—gamers and games.

Next, we’ll explore three different machine learning techniques: <em>decision trees</em>, <em>neural networks</em>, and <em>long short-term memory</em> networks.

**<a id="ref-idm45637751960920"></a>Decision trees**

Decision support tools that use a tree-like graph or model of decisions and their possible consequences, including chance–event outcomes, resource costs, and utility.

**<a id="ref-idm45637751959144"></a>Long short-term memory (LSTM) networks**

Well suited to learn from experience to classify, process, and predict time series given time lags of unknown size and bound between important events.

**Neural networks**

A bit complicated to begin with, so let’s take a moment to dive into them separately.<a id="ref-idm45637751954344"></a>

<a id="ref-what_are_neural_networksquestion_mark"></a>

## What Are Neural Networks?

<a id="ref-ch18.html5"></a><a id="ref-ch18.html6"></a>In this section, we try to answer this question by briefly walking you through the basics of neural networks, deep learning techniques, and how to apply them to real data problems.

<a id="ref-neurons_and_neural_networks"></a>

### Neurons and Neural Networks

<a id="ref-idm45637751948104"></a>Unfortunately, it’s not possible for us to jump right into some deep learning magic Python for SRE without first talking a bit about neural networks to get a basis for our code.<strong></strong>

A neural network is composed of <em>artificial neurons</em>. An artificial neuron is just a mathematical function conceived as a model of the biological neuron. It receives one or more inputs, and sums them to produce an output. The activation function usually has a sigmoid, or step function, shape, but can also take the form of other functions. [Figure 18-4](#ref-biological_neuron_and_an_artificial_neuro) demonstrates this relation.

<a id="ref-biological_neuron_and_an_artificial_neuro"></a>

![A biological neuron and an artificial neuron](assets/ssre_1804.png)

<em>Figure 18-4. A biological neuron and an artificial neuron.</em>

We can achieve the artificial neuron by using a simple Python function that in turn will be grouped in layers, thus creating the neural network. We directly interact with some of these layers, like the input and output layers, while some are hidden layers, as shown in [Figure 18-5](#ref-example_of_a_neural_network_with_two_hidd).

<a id="ref-example_of_a_neural_network_with_two_hidd"></a>

![An example of a neural network with two hidden layers.](assets/ssre_1805.png)

<em>Figure 18-5. An example of a neural network with two hidden layers</em>

<a id="ref-how_and_when_should_we_apply_neural_netwo"></a>

### How and When Should We Apply Neural Networks?

<a id="ref-idm45637751935976"></a>The following checklist will help you get started with using a neural network to perform machine learning tasks on your data:

1. See whether a traditional algorithm will work before applying a neural network.
2. Check whether a neural network can solve the problem.
3. Choose a library or language for that neural network architecture.
4. Format and batch the data so that is consumable.
5. Augment the data to increase the sample size for better training.
6. Feed batches to the neural network.
7. Validate during training and improve by using test data.
8. Test your model and save it for future use.

After we decide that we are indeed using a neural network or another machine learning model, we need to get the raw data, which will be unstructured most of the time. Cleaning and structuring that data will be the biggest chunk of the process, while building the model, testing, and predicting will be the last part of the process.

Keep in mind that neural networks require clear and informative data (and mostly big data) with which to train. The more training you can provide, the better your model will operate. And you need to have an appropriate type of neural network to solve the problem. Each problem has its own demands. So, the data defines the way you approach the problem. For instance, if the problem is of sequence generation, <a id="ref-idm45637751921880"></a><em>recurrent neural networks</em> are more suitable. But if it is an image-related problem, you would probably be better off using <a id="ref-idm45637751926040"></a><em>convolutional neural networks</em>. Last but not least, running a deep neural network model can have substantial hardware requirements. Neural networks go way back, but they are more accepted now because computational resources are better, cheaper, and more powerful. If you want to solve a real-life problem with neural networks, be ready to spend some money on computational power!

In the end, you can even decide that the best thing for your problem is to apply simple statistics or even common engineering data structure and algorithms. So, don’t rush applying machine learning; first carefully analyze the problem and the data.

<a id="ref-what_kinds_of_data_can_we_usequestion_mar"></a>

### What Kinds of Data Can We Use?

<a id="ref-idm45637751918664"></a>There are plenty of datasets out there that we can use. Some are more in line with what we normally have handy in our SRE dashboards; other sets are more generic or come from the most unexpected sources. Take your time to think about what you have, what you need to assemble, and how much you have of it. Don’t forget that the more data you have, the better results you can achieve. Here are the most common sources:

**Machine data**

Includes log messages created by applications, trap events created by infrastructure, and alerts generated by tools.

**Traffic data**

Network communications between different systems.

**Agent data**

From byte-code instrumentation and call-stack sampling. Code diagnostic tools often generate this data and are commonly used by development and QA teams.

**Synthetic data**

From synthetic transactions and service checks.

**Human sentiment data**

The electronic coding of human communications, often in the form of service-desk tickets and social media messages, capturing perceptions and sentiment.

<a id="ref-practical_machine_learning"></a>

## Practical Machine Learning

In this section, we use some tools and dive into some practical examples that we can apply to SRE.

<a id="ref-popular_libraries_for_neural_networks"></a>

### Popular Libraries for Neural Networks

<a id="ref-idm45637751914344"></a>Machine learning libraries’ popularity, shown in [Figure 18-6](#ref-recent_github_popularity_metrics_left_par), has been changing over time.

<a id="ref-recent_github_popularity_metrics_left_par"></a>

![Recent GitHub popularity metrics (forks) of machine learning libraries.](assets/ssre_1806.png)

<em>Figure 18-6. Recent GitHub popularity metrics (forks) of machine learning libraries</em>

Popular libraries include the following:

- [TensorFlow](https://www.tensorflow.org)
- [Keras](https://keras.io)
- [Caffe](http://caffe.berkeleyvision.org)
- [SkLearn](http://scikit-learn.org)
- [Theano](http://www.deeplearning.net/software/theano)
- [Torch](http://torch.ch)

Over the course of this investigation we worked with all of these, but in this chapter, I focus mostly on Keras and TensorFlow.<a id="ref-idm45637751904088"></a><a id="ref-idm45637751894936"></a>

<a id="ref-practical_machine_learning_examples"></a>

### Practical Machine Learning Examples

<a id="ref-ch18.html7"></a>OK, so now let’s play with some basic machine learning SRE-oriented exercises so that you get a sense of how easy it is to get started.

<a id="ref-installing_pythoncomma_ipythoncomma_and_j"></a>

#### Installing Python, IPython, and Jupyter Notebook

<a id="ref-idm45637751887768"></a><a id="ref-idm45637751887112"></a><a id="ref-idm45637751886088"></a><a id="ref-idm45637751884712"></a>For this practical guide, you need to install Python from [python.org](https://www.python.org/), and then run the `pip` command, as demonstrated here (Pip is already installed on Python version 2.7.9 and above or version 3.4 and above):

~~~
pip install --upgrade pip
~~~

I also advise that you use IPython and Jupyter Notebooks in order to have your work saved in files as you proceed with testing:

~~~
pip install jupyter
   jupyter notebook
~~~

Now check your installation by creating a new notebook on the browser page that will open at [<em>http://localhost:8888</em>](http://localhost:8888), as illustrated in [Figure 18-7](#ref-creating_a_new_notebook). [Figure 18-8](#ref-jupyter_notebook_solving_the_fibonacci_se) shows a Jupyter notebook solving the Fibonacci sequence.

<a id="ref-creating_a_new_notebook"></a>

![Creating a new notebook.](assets/ssre_1807.png)

<em>Figure 18-7. Creating a new notebook</em>

<a id="ref-jupyter_notebook_solving_the_fibonacci_se"></a>

![The Jupyter notebook solving the Fibonacci Sequence.](assets/ssre_1808.png)

<em>Figure 18-8. The Jupyter notebook solving the Fibonacci sequence</em>

<a id="ref-decision_trees"></a>

#### Decision trees

<a id="ref-ch18.html8"></a><a id="ref-ch18.html9"></a>To give concrete examples, let’s now look at some demonstrations. The first one uses a simple <em>decision tree</em> to determine whether a server is healthy or not, based on our sample data against the current CPU, RAM, and storage percent usage over the past six hours. These algorithms have always influenced a wide area of machine learning and are used both in classification and regression. In this kind of analysis, we can use a decision tree to visually and explicitly represent decisions and decision making. The model follows the branching structure of a tree as it makes decisions and is frequently used in data mining in order to reach a particular goal.

First, you need to install NumPy, SciPy, and scikit-learn from the command line:

~~~
pip install numpy scipy scikit-learn graphviz
~~~

Running the following Python code in the notebook, we will train a decision tree:

~~~
from sklearn import tree
import graphviz

# training data:
# Status,CPU,RAM,STORAGE
data = [
 ['healthy',45, 32, 65],
 ['unhealthy', 87, 67, 100],
 ['unhealthy', 100, 1, 1],
 ['unhealthy', 76, 70, 90],
 ['unhealthy', 1, 1, 100],
 ['unhealthy', 31, 100, 50],
 ['healthy', 12, 65, 39],
 ['healthy', 20, 10, 46],
 ['unhealthy', 100, 50, 50],
 ['healthy', 34, 70, 37],
 ['healthy', 1, 50, 50],
 ['unhealthy', 50, 50, 100],
 ['healthy', 50, 1, 50],
 ['unhealthy', 1, 100, 1],
 ['healthy', 50, 50, 1],
 ['healthy', 53, 53, 80],
]

metrics = [row[1:] for row in data]
states = [row[0] for row in data]
~~~

In this initial part of the code, notice that we begin by importing the tree model from `sklearn` library and also `graphviz` for the graph that you’ll see in [Figure 18-9](#ref-resulting_decision_treedot_blue_is_falsed). The data variable is populated with samples of several healthy servers. State names are given to the y-axis, and metrics to the x-axis:

~~~
mytree = tree.DecisionTreeClassifier()
mytree = mytree.fit(metrics, states)
~~~

After populating the dataset, we instantiate the `mytree` object with the decision tree classifier from scikit-learn and train the model with our previous data. `mytree.fit` takes (x-axis,y-axis) from earlier:

~~~
# is 10% cpu, 80% RAM, 10% Storage healthy?
print("10% CPU, 80% RAM, 10% Storage", (mytree.predict([[10, 80, 10]])))
# is 80% cpu, 10% RAM, 90% Storage healthy?
print("80% CPU, 10% RAM, 90% Storage (high)", mytree.predict([[80, 10, 90]]))
# is 60% cpu, 90% RAM, 10% Storage healthy?
print("60% CPU, 90% RAM (high), 10% Storage", mytree.predict([[60, 90, 10]]))
~~~

This results in the following output:

~~~
10% CPU, 80% RAM, 10% Storage ['healthy']
80% CPU, 10% RAM, 90% Storage (high) ['unhealthy']
60% CPU, 90% RAM (high), 10% Storage ['unhealthy']
~~~

Next, we test and print the results of the prediction, as illustrated in [Figure 18-9](#ref-resulting_decision_treedot_blue_is_falsed). Notice that decision tree was able to figure out that the unhealthy ones have high CPU and RAM usage, as we intended with our training:

~~~
# Visualize the decision tree
dot_data = tree.export_graphviz(mytree,
feature_names=['CPU','RAM','Storage'],
class_names=['healthy','unhealthy'],
filled=True, rounded=True,out_file=None)

graphviz.Source(dot_data)
~~~

<a id="ref-resulting_decision_treedot_blue_is_falsed"></a>

![Resulting decision tree: right side branches are false, and left side branches get closer to true until the last branch](assets/ssre_1809.png)

<em>Figure 18-9. Resulting decision tree: right side branches are false, and left side branches get closer to true until the last branch</em>

Finally, let’s briefly analyze how this works. [Figure 18-9](#ref-resulting_decision_treedot_blue_is_falsed) shows the decision tree we created with our training. The data upon which it made its decision passes through a series of Boolean decisions based on the values it has for comparison. If any of the checks return false, it returns `'unhealthy'`, but if all checks return true, we have `'healthy'`.

This demonstration has shown that by using a simple set of data and a decision tree, we can already do a lot.<a id="ref-idm45637751850536"></a><a id="ref-idm45637751846136"></a>

<a id="ref-neural_network_from_scratch"></a>

#### A neural network from scratch

<a id="ref-ch18.html10"></a><a id="ref-ch18.html11"></a>Next, let’s explore some more examples, like some simple Python code to train a three-layer neural network from scratch. First, just using NumPy, we can construct a simple neuron using a <a id="ref-ch18.html12"></a>“Sigmoid.” This is the activation of a neuron, a function that will map any value to a value between 0 and 1 so that it <em>creates probabilities</em> out of numbers:

~~~
import numpy as np

def nonlin(x,deriv=False):
  if(deriv==True):
    return (x*(1–x))
  return (1/(1+np.exp(-x)))
~~~

[Figure 18-10](#ref-sigmoid_function) shows the preceding code in action.

<a id="ref-sigmoid_function"></a>

![A Sigmoid function.](assets/ssre_1810.png)

<em>Figure 18-10. A Sigmoid function</em>

The artificial neuron that we saw in [Figure 18-4](#ref-biological_neuron_and_an_artificial_neuro) has different inputs (<em>x<sub>1</sub>...x<sup>n</sup></em>) with different weights (<em>w<sub>1</sub>...w<sub>n</sub></em>). The weighted sum of these inputs is then passed through a Sigmoid or a Heaviside step function <em>f</em>, as shown here:

~~~
# Initialize the dataset as a matrix with input Data:
X = np.array([[0,0,1],
             [0,1,1],
             [1,0,1],
             [1,1,1]])

# Output Data with one output neuron each:
Y = np.array([[1],
              [0.7],
              [1],
              [0]])
# Seed to make them deterministic
np.random.seed(1)
# Create synapse matrices.
synapse0 = 2 * np.random.random((3, 4)) - 1
synapse1 = 2 * np.random.random((4, 1)) - 1
~~~

Next, we initialize the dataset as a matrix with input data (x). Each row is a different training example and each column represents a different neuron. The output data (y) has one output neuron each, and we seed them to make them deterministic; this yields random numbers with the same starting point (useful for debugging), so we can get the same sequence of generated numbers every time we run the program. To complete this simple neural network, we create two <em>synapse matrices</em> and initialize the weights of the neural network. We have just created a neural network with two layers of weights:

~~~
# Training code (loop)
for j in xrange(100000):
    # Layers layer0,layer1,layer2
    layer0 = X
    # Prediction step
    layer1 = nonlin(np.dot(layer0, synapse0))
    layer2 = nonlin(np.dot(layer1, synapse1))
    # Get the error rate
    layer2_error = Y - layer2
    # Print the average error
    if(j % 10000) == 0:
        print "Error:" + str(np.mean(np.abs(layer2_error)))
    # Multiply the error rate
    layer2_delta = layer2_error * nonlin(layer2, deriv=True)
    # Backpropagation
    layer1_error = layer2_delta.dot(synapse1.T)
    # Get layer1's delta
    layer1_delta = layer1_error * nonlin(layer1, deriv=True)
    # Gradient Descent
    synapse1 += layer1.T.dot(layer2_delta)
    synapse0 += layer0.T.dot(layer1_delta)
~~~

The training code in the preceding example is a bit more involved, where we optimize the network for the given dataset. The first layer (`layer0`) is just our input data. The prediction step performs matrix multiplication between each layer and its synapse. We then run the Sigmoid function on the matrix to create the next layer. With the `layer1`/`layer2` prediction of the output in `layer2`, we can compare it to the expected output data by using subtraction to get an error rate. We then keep printing the average error at a set interval to make sure it goes down every time.

We multiply the error rate by the slope of the Sigmoid at the values in `layer2` and do <a id="ref-idm45637751813320"></a><em>backpropagation</em>,<sup><a id="ref-ch18fn7-marker"></a>[7](#ref-ch18fn7)</sup> which is short for “backward propagation of errors”—i.e., what `layer1` contributed to the error on `layer2`, and multiply `layer2` delta by synapses 1’s transpose.

Next, we get `layer1`’s delta by multiplying its error by the result of the Sigmoid function and do <a id="ref-idm45637751808152"></a><em>gradient descent</em>,<sup><a id="ref-ch18fn8-marker"></a>[8](#ref-ch18fn8)</sup> a first-order iterative optimization algorithm for finding the minimum of a function, where we finally update weights. Now that we have deltas for each of our layers, we can use them to update our synapse rates to reduce the error rate even more every time we iterate. This produces the following:

~~~
Error:0.434545246367
Error:0.00426490134801
Error:0.00285547679431
Error:0.00226684843815
Error:0.00192718684831
Error:0.00170049171577
Error:0.00153593455208
Error:0.00140973826096
Error:0.00130913223749
Error:0.00122657710472
~~~

This means the error is getting closer to zero, as our neural network learns. And if we print each `layer2` and our objective:

~~~
print "Output after training"
print layer2

Output after training
[[ 0.99998867]
 [ 0.69999105]
 [ 0.99832904]
 [ 0.00293799]]
~~~

~~~
print "Initial Objective"
print Y

Initial Objective
[[ 1. ]
 [ 0.7]
 [ 1. ]
 [ 0. ]]
~~~

we have successfully created a neural network using just NumPy and some math, and trained it to get closer to the initial objective by using backpropagation and gradient descent. This can be useful in bigger scenarios in which we teach a neural network to recognize patterns like anomaly detection, sound, images, or even certain occurrences in our platform, as we will see<a id="ref-idm45637751799128"></a>.<a id="ref-idm45637751797608"></a><a id="ref-idm45637751796184"></a>

<a id="ref-using_tensorflow_and_tensorboard"></a>

#### Using TensorFlow and TensorBoard

<a id="ref-ch18.html13"></a><a id="ref-ch18.html14"></a>Google’s TensorFlow is nothing but the NumPy we just looked at with a huge twist, as we will see now. The major difference is that TensorFlow first builds a graph of all the operations to be done, and then when a “session” is called, it “runs” the graph. It’s built to be scalable and takes advantage of the GPU via CUDA. Keras, another library, simplifies TensorFlow’s coding (see [Figure 18-11](#ref-tensordot9)).

<a id="ref-tensordot9"></a>

![A tensor.](assets/ssre_1811.png)

<em>Figure 18-11. A tensor<sup><a id="ref-ch18fn9-marker"></a>[9](#ref-ch18fn9)</sup></em>

Keep in mind that TensorFlow doesn’t have “neurons,” per se, but it does love linear algebra. The neuron is a past fixation on the biological metaphor. Everything is just <em>matrix math</em>—or, for arbitrary dimensions, <em>tensor math</em>. This is the choice TensorFlow makes. It makes TensorFlow really flexible and lets it achieve efficient computation that would be more difficult otherwise.

You can install TensorFlow from the `pip` package manager:

~~~
pip install tensorflow
~~~

To test the installation, you can run this set of commands:

~~~
import tensorflow as tf
a = tf.constant(1.0)
b = tf.constant(2.0)
c = a + b
sess = tf.Session()
print(sess.run(c))
~~~

The resulting operation is diagrammed in [Figure 18-12](#ref-resulting_operation).

<a id="ref-resulting_operation"></a>

![Resulting operation.](assets/ssre_1812.png)

<em>Figure 18-12. Resulting operation</em>

Ignore any warnings about the CPU. The result of our TensorFlow run should be `3.0`.

The preceding test, although not very impressive, shows how TensorFlow declares things, before actually running them in a session.

The following Python code,<sup><a id="ref-ch18fn10-marker"></a>[10](#ref-ch18fn10)</sup> although not using a real dataset, does some data neuron training using TensorFlow:

~~~
1  import tensorflow as tf
2 
3  x = tf.constant(1.0, name='input')
4  w = tf.Variable(0.8, name='weight')
5  y = tf.multiply(w, x, name='output')
6  y_ = tf.constant(0.0, name='correct_value')
7  loss = tf.pow(y – y_, 2, name='loss')
8  train_step = tf.train.GradientDescentOptimizer(0.025).minimize(loss)
9 
10 for value in[x, w, y, y_, loss]:
11     tf.summary.scalar(value.op.name, value)
12
13 session = tf.Session()
14
15 summaries = tf.summary.merge_all()
16 summary_writer = tf.summary.FileWriter('log_simple_stats', session.graph)
17
18 session.run(tf.global_variables_initializer())
19 for i in range(100):
20      summary_writer.add_summary(session.run(summaries), i)
21      session.run(train_step)
22      if (i % 10) == 0: print (session.run(y))
23
24 summary_writer.close()
~~~

This code imports TensorFlow and creates a graph on it using the definitions from lines 3 through 8.

Initially, the system takes the input 1.0 and returns 0.8, which is wrong because the `'correct_value'` is 0.0. We need a way to measure how wrong the system is. Let’s call that measure the “loss” and give our system the goal of minimizing the loss in the `training_step` using the gradient descent optimizer to make the neuron learn what the value should be.

On line 13, we start our TensorFlow session. Then, we prepare some summaries to visualize on the TensorBoard, and we finally run our session optimizing in a 100-step loop at line 19.

The run shows the output getting closer and closer to 0 as expected by the optimization:

~~~
0.76
0.45504
0.272449
0.163125
0.0976692
0.0584782
0.035013
0.0209636
0.0125517
0.00751515
~~~

<a id="ref-ch18.html15"></a>TensorBoard is a graphical dashboard that displays the summaries saved during the execution of one or more TensorFlow programs. You can obtain and visualize the graph and the values of this operation there:

~~~
25  !tensorboard --logdir=log_simple_stats
 
  Starting TensorBoard b'54' at http://localhost:6006
  (Press CTRL+C to quit)
~~~

Notice that we ran the preceding optimization before starting TensorBoard, while the values are kept on `log_simple_stats` for later usage by TensorBoard. The results are now as expected, as demonstrated in Figures [18-13](#ref-loss_function_being_minimized) and [18-14](#ref-neuronapostrophes_output_training_100_tim).

<a id="ref-loss_function_being_minimized"></a>

![The loss function being minimized.](assets/ssre_1813.png)

<em>Figure 18-13. The <em>loss</em> function being minimized</em>

<a id="ref-neuronapostrophes_output_training_100_tim"></a>

![The neuron’s output training 100 times.](assets/ssre_1814.png)

<em>Figure 18-14. The neuron’s <em>output</em> training 100 times</em>

Looking at the Graphs tab on TensorBoard, we see our Main graph and an auxiliary GradientDescent graph that was used to find the minimum of our function, as depicted in [Figure 18-15](#ref-main_graph_and_an_auxiliary_gradientdesce).

<a id="ref-main_graph_and_an_auxiliary_gradientdesce"></a>

![Main graph and an auxiliary GradientDescent graph in TensorBoard.](assets/ssre_1815.png)

<em>Figure 18-15. Main graph and an auxiliary GradientDescent graph in TensorBoard</em>

Besides visualizing graphs and scalars data, TensorBoard also allows you to see image data, audio data, distributions, histograms, embeddings, and text. That’s why I think it’s a great tool that you should include in your machine learning for SRE learning path. TensorBoard produces both powerful and somewhat complex graphs. However, using TensorFlow with graph visualization can help you understand and debug them.

There are a lot of ready-to-use TensorFlow models that you can find in the TensorFlow GitHub repository, together with a CPU and a GPU Dockerfile, at [<em>https://github.com/tensorflow/models</em>](https://github.com/tensorflow/models), including:

**Mnist**

A basic model to classify image digits from the MNIST dataset.

**Resnet**

A deep residual network that you can use to classify both CIFAR-10 and ImageNet’s dataset of 1,000 classes.

**Wide_deep**

A model that combines a wide model and deep network to classify census income data<a id="ref-idm45637751744520"></a>.<a id="ref-idm45637751742424"></a><a id="ref-idm45637751739928"></a>

<a id="ref-time_series_server_requests_waiting"></a>

#### Time series: server requests waiting

<a id="ref-ch18.html16"></a>Up to this point, we haven’t yet seen the best out of machine learning for SRE. In my opinion, I believe that distinction rests with time series. A time series is a signal that is measured in regular time steps. In this example, we see a set of server requests that experiences a huge jump around May 2017, as shown in [Figure 18-16](#ref-time_series_is_a_signal_that_is_measured).

<a id="ref-time_series_is_a_signal_that_is_measured"></a>

![A time series is a signal that is measured in regular time steps.](assets/ssre_1816.png)

<em>Figure 18-16. A time series example</em>

How nice would it be if we could do the following:

- Use anomaly detection to find and trigger responsive automation
- Forecast server requests a few hours in advance

Before we can use this data, there are a few important points to keep in mind:

- The estimation of future values in a time series is commonly done using past values of the same time series.
- Notice that the time step of a series may be of any length, for example seconds, hours, days, years, and so on.
- We need to choose a correct time step for what we want to predict, and, for that, it needs to be tested. It needs to be tried several times and with different values before we get to a final choice.
- Deep learning, despite being a data science, has a lot of trial and error before getting to a good solution, mostly because it deals with probabilities.

In the example that follows, shown in [Figure 18-17](#ref-recurrent_neural_network_with_sequential), we grab several months of nginx requests data and try to predict the tendency over the next 20 hours. This model is experimental right now, and like weather prediction, it can fail. This is a recurrent neural network with sequential model, used in the Keras code using TensorFlow backend, which is available online:

<a id="ref-recurrent_neural_network_with_sequential"></a>

![Recurrent neural network with sequential model.](assets/ssre_1817.png)

<em>Figure 18-17. Recurrent neural network with sequential model. (source: [<em>https://github.com/ricardoamaro/MachineLearning4SRE/blob/master/demo_predicting_nginx_requests-Final.ipynb</em>](https://github.com/ricardoamaro/MachineLearning4SRE/blob/master/demo_predicting_nginx_requests-Final.ipynb))</em>

The provided code in the repository loads the data, normalizes it, predicts sequences, and plots the results, which you can see in [Figure 18-18](#ref-time_series_forecasting_based_on_past_dat). The actual training is done in 100 epochs.

<a id="ref-time_series_forecasting_based_on_past_dat"></a>

![Time series forecasting based on past data.](assets/ssre_1818.png)

<em>Figure 18-18. Time series forecasting based on past data</em>

The output graph shows a sample of 160 hours of traffic from the past data we obtained, which we call the test set. The model was trained using 120 days of data against a cross-validation set of also 160 hours. This was the ratio that returned the best results. The black dashed lines represent around 20-hour predictions in the future, which are not perfect but clearly give an idea that the model was able to predict the tendency of the traffic.

In conclusion, these results clearly show good progress in forecasting within a certain time frame in the future, including a presence of a spike, such that we could actually provision new hardware if needed, avoiding an outage problem. For SRE, this type of analysis can be useful—for instance, in incident response and capacity planning<a id="ref-idm45637751716536"></a>.<a id="ref-idm45637751710232"></a>

<a id="ref-success_stories"></a>

## Success Stories

<a id="ref-idm45637751714120"></a>There are a few areas of enterprise IT for which AI has and will have a significant impact:

- Log analysis
- Capacity planning
- Infrastructure scaling
- Cost management
- Performance tuning
- Energy efficiency
- Security

<a id="ref-idm45637751703832"></a><a id="ref-idm45637751702648"></a>Recently, Google started managing data center cooling through DeepMind. In one instance, it managed to <em>reduce the amount of energy used by 40 percent</em>, as illustrated in [Figure 18-19](#ref-reduction_of_40percent_spent_on_datacente).

<a id="ref-reduction_of_40percent_spent_on_datacente"></a>

![Reduction of 40% spent on data center energy using DeepMind.](assets/ssre_1819.png)

<em>Figure 18-19. Reduction of 40% spent on data center energy using DeepMind (source: [<em>https://deepmind.com/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-40</em>](https://deepmind.com/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-40))</em>

It accomplished this by using the historical sensor data, such as temperatures, power, pump speeds, setpoints, and so on, that were already collected by thousands of units in the data center. This data was then used to train an ensemble of deep neural networks on the average future Power Usage Effectiveness (PUE), and the model was used and tested directly on the data center cooling system.

Neural networks are also being used extensively in image recognition. For example, data center security is using it to spot nonauthorized personnel by analyzing video frames from surveillance cameras in real time.

Apart from neural networks and deep learning, there are, of course, other machine learning success examples out there, such as Naive Bayes classifiers, that filter email spam automatically and have been used in the industry for a long time with great success. Your email provider is probably using this today.

Another field of IT where we have seen good results from machine learning is in security, where anomaly detection, for instance, is used for credit card fraud detection and many other applications that improve the security automation immensely with outlier detection.<a id="ref-idm45637751692456"></a><a id="ref-idm45637751694680"></a><a id="ref-idm45637751691208"></a>

<a id="ref-further_reading-id00007"></a>

## Further Reading

This chapter has taken a very light approach to the subjects of machine learning and AI. If you want to go deeper into your investigation, I suggest exploring some open source code, some of which you can find in my repository and two reference books. <em>Deep Learning</em> you can read online for free at [<em>deeplearningbook.org</em>](http://www.deeplearningbook.org), or get the print version. It’s time to apply machine learning in your organization.

<a id="ref-my_github_repository"></a>

### My GitHub Repository

- [<em>https://github.com/ricardoamaro/MachineLearning4SRE</em>](https://github.com/ricardoamaro/MachineLearning4SRE)

<a id="ref-recommended_books"></a>

### Recommended Books

- Russell, Stuart J., Peter Norvig, and John F. Canny. <em>Artificial Intelligence: A Modern Approach</em>. Upper Saddle River, NJ: Pearson International (2003).
- Goodfellow, Ian, Yoshua Bengio, and Aaron Courville. <em>Deep Learning</em>. Cambridge, MA: MIT Press (2016). [<em>www.mitpress.mit.edu/books/deep-learning</em>](http://www.mitpress.mit.edu/books/deep-learning).

<a id="ref-idm45637751677720"></a>

## Contributor Bio

Ricardo Amaro is currently performing senior site reliability engineering functions in Acquia, one of the largest companies in the world of Free Software with around 20,000 servers in production. Ricardo is president of ADP—Associação Drupal Portugal and had his first contact with open technologies and especially Linux in the ’90s. Ricardo started applying Agile techniques and encouraging the DevOps culture very early. He is also a passionate advocate of free software, digital rights, and is a frequent speaker at IT events.

## Notes

<a id="ref-ch18fn1"></a><sup>[1](#ref-ch18fn1-marker)</sup> Ben Treynor Sloss, Google Engineering.

<a id="ref-ch18fn2"></a><sup>[2](#ref-ch18fn2-marker)</sup> Russell, S. J. and Peter Norvig. <em>Artificial Intelligence—A Modern Approach.</em> Upper Saddle River, NJ: Pearson Education, 2003, Chapter 2.

<a id="ref-ch18fn3"></a><sup>[3](#ref-ch18fn3-marker)</sup> Definition proposed by Tom Mitchell in 1998, Machine Learning Research.

<a id="ref-ch18fn4"></a><sup>[4](#ref-ch18fn4-marker)</sup> DeepMind Technologies is a British artificial intelligence company founded in September 2010. It was acquired by Google in 2014.

<a id="ref-ch18fn5"></a><sup>[5](#ref-ch18fn5-marker)</sup> According to a report from IBM, “10 Key Marketing Trends For 2017,” every day we create 2.5 quintillion bytes of data and 90% of the data today has been created in the past two years alone. That corresponds to 10 million Blu-ray discs, which if stacked would be as tall as four Eiffel Towers.

<a id="ref-ch18fn6"></a><sup>[6](#ref-ch18fn6-marker)</sup> Nvidia GeForce GPU cards were initially ramped up in terms of GigaFlop (GFLOP)/s capabilities by games in need of good graphical performance to satisfy the greedy processing requirements of image rendering. GPUs surpassed CPUs in terms of GFLOP/s around 2004, and today the best graphical cards are much faster than 5,000 GFLOP/s, while CPUs are much slower at around 1,000 GFLOP/s.

<a id="ref-ch18fn7"></a><sup>[7](#ref-ch18fn7-marker)</sup> The primary algorithm for performing <em>gradient descent</em> on <em>neural networks</em>. First, the output values of each node are calculated (and cached) in a forward pass. Then, the partial derivative of the error with respect to each parameter is calculated in a backward pass through the graph.

<a id="ref-ch18fn8"></a><sup>[8](#ref-ch18fn8-marker)</sup> A technique to minimize <em>loss</em> by computing the gradients of loss with respect to the model’s parameters, conditioned on training data. Informally, gradient descent iteratively adjusts parameters, gradually finding the best combination of <em>weights</em> and bias to minimize loss.

<a id="ref-ch18fn9"></a><sup>[9](#ref-ch18fn9-marker)</sup> In mathematics, <em>tensors</em> are geometric objects that describe linear relations between geometric vectors, scalars, and other tensors. Elementary examples of such relations include the dot product, the cross product, and linear maps. (Source: [<em>https://en.wikipedia.org/wiki/Tensor</em>](https://en.wikipedia.org/wiki/Tensor).)

<a id="ref-ch18fn10"></a><sup>[10](#ref-ch18fn10-marker)</sup> [<em>https://www.oreilly.com/learning/hello-tensorflow</em>](https://www.oreilly.com/learning/hello-tensorflow); credit: Aaron Schumacher.
