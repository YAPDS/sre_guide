{
  "title": "第 17 章　面向数据持久性的工程实践",
  "heading": "第 17 章　面向数据持久性的工程实践",
  "weight": 24,
  "translationKey": "seeking-sre/17-engineering-for-data-durability",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch17.html",
  "previous": "16-database-reliability-engineering",
  "following": "18-introduction-to-machine-learning-for-sre",
  "math": true
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 17. Engineering for Data Durability
-->

<!-- English original
<a id="ref-engineering_for_data_durability"></a>
-->

<a id="ref-engineering_for_data_durability"></a>

<!-- English original
<em>James Cowling, Dropbox, Inc.</em>
-->

<em>James Cowling，Dropbox，Inc。</em>

<!-- English original
<a id="ref-ch17.html0"></a><a id="ref-ch17.html1"></a><a id="ref-ch17.html2"></a>SREs live and breathe reliability, but to many engineers the word <em>reliability</em> is synonymous with <em>availability</em>: “How do we keep the site up?” Reliability is a multifaceted concern, however, and an extremely important part of this is <em>durability</em>: “How do we avoid losing or corrupting our data?”
-->

<a id="ref-ch17.html0"></a><a id="ref-ch17.html1"></a><a id="ref-ch17.html2"></a>可靠性是 SRE 工程师每天关注的问题，但许多工程师把<em>可靠性</em>等同于<em>可用性</em>，关心的是“怎样让网站持续运行？”实际上，可靠性涉及多个方面，其中非常重要的一项是<em>持久性</em>，也就是“怎样避免数据丢失或损坏？”

<!-- English original
Engineering for durability is of paramount importance for any company that stores user data. Most companies can survive a period of downtime, but few can survive losing a significant fraction of user data. Building expertise in durable systems is particularly challenging, however; most companies improve availability over time as they grow and as their systems mature, but a single durability mistake can be a company-ending event. It’s therefore important to invest effort ahead of time to understand real-world durability threats and how to engineer against them.
-->

对于任何存储用户数据的公司来说，持久性工程是至关重要的。大多数公司可以在停机时间内幸存下来，但很少有人能在丢失大量用户数据的情况下幸存下来。然而，在耐用系统中建立专业知识尤其具有挑战性。大多数公司随着时间的推移和系统成熟而提高可用性，但一个持久性错误可能是公司结束的事件。因此，提前投入精力了解现实世界的持久性威胁以及如何对抗这些威胁非常重要。

<!-- English original
<a id="ref-replication_is_table_stakes"></a>
-->

<a id="ref-replication_is_table_stakes"></a>

<!-- English original
## Replication Is Table Stakes
-->

## 复制是基本要求

<!-- English original
<a id="ref-ch17.html3"></a>If you don’t want to lose your data, you should store multiple copies of it. You probably didn’t need a book to tell you this. We’ll breeze through most of this pretty quickly because this is really just the basic requirements when it comes to durability.
-->

<a id="ref-ch17.html3"></a>如果您不想丢失数据，则应存储多个副本。你可能不需要一本书来告诉你这一点。我们将很快完成其中的大部分工作，因为这实际上只是持久性方面的基本要求。

<!-- English original
<a id="ref-backups"></a>
-->

<a id="ref-backups"></a>

<!-- English original
### Backups
-->

### 备份

<!-- English original
<a id="ref-idm45637752391160"></a><a id="ref-idm45637752389368"></a>Back up your data. The great thing about backups is that they’re logically and physically disjointed from your primary data store: an operational error that results in loss or corruption of database state probably won’t impact your backups. Ideally, these should be stored both local to your infrastructure and also off-site, to provide both fast local access and to safeguard against local physical disasters.
-->

<a id="ref-idm45637752391160"></a><a id="ref-idm45637752389368"></a>备份您的数据。备份的好处在于它们与您的主要数据存储在逻辑上和物理上脱节：导致数据库状态丢失或损坏的操作错误可能不会影响您的备份。理想情况下，这些都应存储在您的基础设施的本地和场外，以提供快速的本地访问和保护免受当地物理灾害的影响。

<!-- English original
Backups have some major limitations, however, particularly with regard to recovery time and data freshness. Both of these can conspire to leave you vulnerable to more data loss or downtime than you might expect.
-->

然而，备份有一些主要限制，特别是在恢复时间和数据新鲜度方面。这两者都可能使您容易受到比您预期的更多的数据丢失或停机时间的影响。

<!-- English original
<a id="ref-restoration"></a>
-->

<a id="ref-restoration"></a>

<!-- English original
#### Restoration
-->

#### 恢复

<!-- English original
<a id="ref-idm45637752379848"></a>Restoring state from backups can take a surprisingly long time, especially if you haven’t practiced recovering from backup recently. In fact, if you haven’t tested your backups recently, it’s possible they don’t even work at all!
-->

<a id="ref-idm45637752379848"></a>从备份中恢复状态可能需要很长的时间，特别是如果您最近没有练习从备份中恢复。事实上，如果你最近没有测试过你的备份，它们甚至可能根本不起作用！

<!-- English original
In the early days of Dropbox, we were dismayed to discover that it was going to take eight hours just to restart a production database after a catastrophic failure. Even though all of the data was intact, we had set the `innodb_max_dirty_pages_pct` MySQL parameter too high, resulting in MySQL taking eight hours just to scan the redo log during crash recovery.<sup><a id="ref-ch18fn01-marker"></a>[1](#ref-ch18fn01)</sup> Fortunately, this database didn’t store critical data, and we were able bring [dropbox.com](http://dropbox.com) back online in a couple of hours by bypassing the database altogether, but this was certainly a wake-up call. Our operational sophistication has improved dramatically since then, which I outline later in this chapter.
-->

在 Dropbox 的早期，我们很沮丧地发现在灾难性故障后重新启动生产数据库需要 8 个小时。尽管所有数据都完好无损，但我们将 `innodb_max_dirty_pages_pct` mysql 参数设置得太高，导致 MySQL 在崩溃恢复期间扫描重做日志需要 8 小时。<sup><a id="ref-ch18fn01-marker"></a>[1](#ref-ch18fn01)</sup> 幸运的是，这个数据库没有存储关键数据，我们能够在几个小时内完全绕过数据库，将 [dropbox.com](http://dropbox.com) 重新联机，但这无疑是一个警钟。从那时起，我们的操作复杂性得到了显着改善，我将在本章后面概述。

<!-- English original
<a id="ref-freshness"></a>
-->

<a id="ref-freshness"></a>

<!-- English original
#### Freshness
-->

#### 新鲜

<!-- English original
<a id="ref-idm45637752377896"></a>Backups represent a previous snapshot in time and will usually result in loss of recent data when you restore from them. You typically want to store both full-snapshot backups for fast recovery and for historical versioning, along with incremental backups of more recent state to minimize staleness. Any stronger guarantees than this, however, require an actual replication protocol.
-->

<a id="ref-idm45637752377896"></a>备份代表先前的快照，并且在从中恢复时通常会导致丢失的数据。您通常希望存储完整快照备份以进行快速恢复和历史版本控制，以及最近状态的增量备份，以最大限度地减少陈旧。然而，任何比这更强大的保证都需要一个实际的复制协议。

<!-- English original
<a id="ref-replication"></a>
-->

<a id="ref-replication"></a>

<!-- English original
### Replication
-->

### 复制

<!-- English original
<a id="ref-ch17.html4"></a><a id="ref-ch17.html5"></a>Database replication techniques range from <em>asynchronous replication</em> to <em>semi-synchronous replication</em> to full <em>quorum</em> or <em>consensus</em> protocols. The choice of replication strategy will be informed by how much inconsistency you can tolerate and, to some extent, the performance requirements of the database. Although replication is often essential for durability, it can also be a source of inconsistency. You must take care with asynchronous replication schemes to ensure that stale data isn’t erroneously read from a replica database. A database promotion to a replica that is lagging from the master can also introduce permanent data loss.
-->

<a id="ref-ch17.html4"></a><a id="ref-ch17.html5"></a>数据库复制技术的范围从 <em>异步复制</em> 到 <em>半同步复制</em> 到完整 <em>Quorum</em> 或 <em>共识</em>协议。复制策略的选择将取决于您可以容忍多少不一致以及在某种程度上数据库的性能要求。尽管复制通常对于持久性至关重要，但它也可能是不一致的根源。您必须小心异步复制方案，以确保不会从副本数据库中错误地读取陈旧的数据。对滞后于主副本的数据库进行数据库提升也可能会引入永久数据丢失。

<!-- English original
Typically, a company will run one primary database and two replicas, and then just assume that the durability problem has been solved. More elaborate storage systems will often require more elaborate replication mechanisms, particularly when storage overhead is a serious concern. For a company like Dropbox that stores exabytes of data, there are more effective ways of providing durability than basic replication. Techniques like <em>erasure coding</em> are adopted instead, which store coded redundant chunks of data across many disks and achieve higher durability with lower storage overhead. Dropbox utilizes variants on erasure coding that are designed to distribute data across multiple geographical regions while minimizing the cross-region network bandwidth required to recover from routine disk failures.
-->

通常，一家公司将运行一个主数据库和两个副本，然后假设持久性问题已经解决。更精细的存储系统通常需要更精细的复制机制，特别是在存储开销是一个严重问题时。对于像 Dropbox 这样的公司，可以存储 Ebytes 的数据，有比基本复制更有效的方式来提供持久性。取而代之的是<em>擦除编码</em>等技术，它在许多磁盘上存储编码冗余的数据块，并以更低的存储开销实现更高的持久性。Dropbox 利用擦除编码的变体，旨在跨多个地理区域分布数据，同时最大限度地减少从常规磁盘故障中恢复所需的跨区域网络带宽。

<!-- English original
<a id="ref-estimating_durability"></a>
-->

<a id="ref-estimating_durability"></a>

<!-- English original
#### Estimating durability
-->

#### 估计持久性

<!-- English original
<a id="ref-ch17.html6"></a><a id="ref-ch17.html7"></a>Regardless of the choice of replication technique, an obvious question you might have is, “How much durability do I actually have?” Do you need one database replica? Two? More?
-->

<a id="ref-ch17.html6"></a><a id="ref-ch17.html7"></a>无论复制技术的选择如何，您可能遇到的一个明显问题是，“我实际上有多少持久性？” 您需要一份数据库副本吗？二？更多？

<!-- English original
<a id="ref-idm45637752368008"></a>One convenient way of estimating durability is to plug some numbers into a <em>Markov model</em>. Let’s jump into some (simplified) math here, so take a deep breath—or just skip to the end of this section.
-->

<a id="ref-idm45637752368008"></a>估计持久性的一种方便方法是将一些数字插入 <em>马尔可夫模型</em>。让我们在这里跳入一些（简化的）数学，所以深呼吸——或者只是跳到本节的末尾。

<!-- English original
<a id="ref-idm45637752357064"></a>Let’s assume that each disk has a given mean time to failure (MTTF) measured in hours and that we have operational processes in place to replace and re-replicate a failed disk with a given mean time to recovery (MTTR) in hours. We’ll represent these as failure and recovery rates of $\lambda =\frac{1}{\mathit{MTTF}}$ and $\mu =\frac{1}{\mathit{MTTR}}$, respectively. This means that we assume that each disk fails at a rate of λ failures per hour on average, and that each individual disk failure is replaced at a rate of μ recoveries per hour.
-->

<a id="ref-idm45637752357064"></a>假设每块磁盘都有一个以小时计的平均失效时间（MTTF）。磁盘失效后，我们有一套运维流程来更换磁盘并重新复制数据，平均恢复时间（MTTR）也以小时计。故障率和恢复率分别表示为 $\lambda =\frac{1}{\mathit{MTTF}}$ 和 $\mu =\frac{1}{\mathit{MTTR}}$。也就是说，在模型中，每块磁盘平均以每小时 λ 次的速率失效，每次磁盘故障则以每小时 μ 次的速率恢复。

<!-- English original
For a given replication scheme, let’s say that we have <em>n</em> disks in our replication group, and that we lose data if we lose more than <em>m</em> disks; for example, for three-way database replication we have <em>n</em> = 3 and <em>m</em> = 2; for <em>RS</em>(9,6) erasure coding, we have <em>n</em> = 9 and <em>m</em> = 3.
-->

对于给定的复制方案，假设我们的复制组中有 <em>n</em> 磁盘，如果丢失超过 <em>m</em> 磁盘，我们将丢失数据；例如，对于三向数据库复制，我们有 <em>n</em> = 3 和 <em>m</em> = 2；对于 <em>RS</em>(9,6) 擦除编码，我们有 <em>n</em> = 9 和 <em>m</em> = 3。

<!-- English original
We can take these variables and model a Markov chain, shown in [Figure 17-1](#ref-durability_markov_model), in which each state represents a given number of failures in a group and the transitions between states indicate the rate of disks failing or being recovered.
-->

我们可以采用这些变量并对马尔可夫链进行建模，如 [图 17-1](#ref-durability_markov_model)，其中每个状态代表一个组中给定的失败次数，状态之间的转换表示磁盘的故障或被恢复的速率。

<!-- English original
<a id="ref-durability_markov_model"></a>
-->

<a id="ref-durability_markov_model"></a>

<!-- English original
![Durability Markov model.](assets/ssre_1701.png)
-->

![持久性马尔可夫模型。](assets/ssre_1701.png)

<!-- English original
<em>Figure 17-1. Durability Markov model</em>
-->

<em>图 17-1　持久性马尔可夫模型</em>

<!-- English original
In this model, the flow from the first to second state is equal to <em>nλ</em> because there are <em>n</em> disks remaining that each fail at a rate of λ failures per hour. The flow from the second state back to the first is equal to μ because we have only one failed disk, which is recovered at a rate of μ recoveries per hour, and so on.
-->

在该模型中，从第一状态到第二状态的流量等于 <em>nλ</em>，因为剩余的 <em>n</em> 磁盘以每小时 λ 的故障率失效。从第二状态到第一个状态的流量等于 μ，因为我们只有一个失败的磁盘，以每小时 μ 的恢复率恢复，依此类推。

<!-- English original
The rate of data loss in this model is equivalent to the rate of moving from the second-last state to the data-loss state. This flow can be computed as
-->

该模型中的数据丢失率相当于从第二个状态到数据丢失状态的移动速率。这个流程可以计算为

<!-- English original
$R(loss)=n\lambda \times \frac{(n-1)\lambda }{\mu }\times \dots \times \frac{(n-m)\lambda }{m\mu }=\frac{n!}{m!(n-m-1)!}\times \frac{{\lambda }^{m+1}}{{\mu }^{m}}$
-->

$$
\begin{aligned}
R(\mathit{loss})
&= n\lambda
   \times \frac{(n-1)\lambda}{\mu}
   \times \dots
   \times \frac{(n-m)\lambda}{m\mu} \\
&= \frac{n!}{m!(n-m-1)!}
   \times \frac{\lambda^{m+1}}{\mu^m}
\end{aligned}
$$

<!-- English original
for a data loss rate of <em>R(loss)</em> replication groups per hour.
-->

对于 <em>R(loss)</em> 每小时复制组的数据丢失率。

<!-- English original
This simplified failure model allows us to plug in some numbers and estimate how likely we are to lose data.
-->

这种简化的故障模型允许我们插入一些数字并估计我们丢失数据的可能性。

<!-- English original
Let’s say our disks have an Annualized Failure Rate (AFR) of 3%. We can compute MTTF from AFR by using $\mathit{MTTF}=\frac{-8,766}{\ln (1-\mathit{AFR})}$ (this is approximately $\frac{8,766}{\mathit{AFR}}$); in this case <em>MTTF</em> = 287,795 hours. Let’s say we have some reasonably good operational tooling that can replace and re-replicate a disk within 24 hours after failure, so <em>MTTR</em> = 24. If we adopt three-way data replication we have <em>n</em> = 3, <em>m</em> = 2, $\lambda =\frac{1}{287,795}$, and $\mu =\frac{1}{24}$.
-->

假设磁盘的年化故障率（AFR）为 3%。可以用 $\mathit{MTTF}=\frac{-8{,}766}{\ln (1-\mathit{AFR})}$ 根据 AFR 计算 MTTF（近似式为 $\frac{8{,}766}{\mathit{AFR}}$）。在这个例子中，<em>MTTF</em> = 287,795 小时。假设运维工具能在磁盘失效后 24 小时内更换磁盘并重新复制数据，那么 <em>MTTR</em> = 24 小时。若采用三副本策略，则 <em>n</em> = 3、<em>m</em> = 2、$\lambda =\frac{1}{287{,}795}$ 和 $\mu =\frac{1}{24}$。

<!-- English original
Plugging these into the equation earlier, we get <em>R(loss)</em> = 7.25 × 10<sup>–14</sup> data loss incidents per hour or 6.35 × 10<sup>–10</sup> incidents per year. This means that a given replication group is safe in a given year with probability 0.9999999994.
-->

将这些插入到等式中，我们会得到 <em>r(loss)</em> = 7.25 × 10<sup>–14</sup> 每小时的数据丢失事件或每年 6.35 × 10<sup>–10</sup> 的事件。这意味着给定的复制组在给定的年份是安全的，概率为 0.9999999994。

<!-- English original
Wait, that’s pretty safe, right?
-->

等等，这很安全，对吧？

<!-- English original
Well, nine 9s of durability is pretty decent. If you have a huge number of replication groups, however, failure becomes more likely than this, because each <em>individual</em> group has nine 9s of durability, but in aggregate it’s more likely that one will fail. If you’re a big consumer storage company, you’ll likely want to push durability further than this. If you reduce recovery delay or buy better disks or increase replication factor, it’s pretty easy to push durability numbers <em>much</em> higher. Dropbox achieves theoretical durability numbers well beyond <em>twenty-four 9s</em>, aided by some fancy erasure coding and automatic disk recovery systems. According to these models, it’s practically impossible to lose data. Does that mean we get to pat ourselves on the back and go home?
-->

嗯，九个 9 的持久性相当不错。但是，如果您有大量的复制组，那么失败变得更有可能，因为每个 <em>个体</em> 组具有 9 个 9 的持久性，但总的来说，它更有可能失败。如果您是一家大型消费者存储公司，您可能希望将持久性推得比这更进一步。如果您减少恢复延迟或购买更好的磁盘或增加复制系数，那么将持久性数字推高 <em>就很容易</em>。Dropbox 的理论持久性数字远远超出了 <em>24 9s</em>，这得益于一些花哨的擦除编码和自动磁盘恢复系统。根据这些模型，几乎不可能丢失数据。这是否意味着我们可以拍拍自己的后背回家？

<!-- English original
Unfortunately not…
-->

不幸的是……

<!-- English original
<em>Your durability estimate is only an upper bound!</em>
-->

<em>您的持久性估计只是一个上限！</em>

<!-- English original
It’s fairly easy to design a system with astronomically high durability numbers. Twenty-four 9s is an MTTF of 1,000,000,000,000,000,000,000,000 years. When your MTTF dwarfs the age of the universe, it might be time to reevaluate your priorities.
-->

设计一个理论持久性高得惊人的系统并不难。持久性有 24 个 9，意味着 MTTF 达到 1,000,000,000,000,000,000,000,000 年。如果算出的平均失效时间远超宇宙年龄，或许该重新考虑把精力花在哪里了。

<!-- English original
Should we trust these numbers, though? Of course not, because the secret truth is that <em>adherence to theoretical durability estimates is missing the point</em>. They tell you how likely you are to lose data due to routine disk failure, but routine disk failure is easy to model for and protect against. If you lose data due to routine disk failure, you’re probably doing something wrong.
-->

这些数字值得相信吗？问题在于，<em>只盯着理论持久性估算会偏离重点</em>。估算只说明常规磁盘故障导致数据丢失的概率，而这类故障本来就相对容易建模和防范。如果常规磁盘故障就会让你丢失数据，说明防护措施很可能有问题。

<!-- English original
What’s the most likely way you’re going to lose data? Is it losing a specific set of half a dozen different disks across multiple geographical regions within a narrow window of time? Or, is it an operator accidentally running a script that deletes all your files, or a firmware bug that causes half your storage nodes to fail simultaneously, or a software bug that silently corrupts 1% of your objects? Protecting against these threats is where the real SRE work comes <a id="ref-idm45637752293768"></a><a id="ref-idm45637752288888"></a>in<a id="ref-idm45637752289512"></a><a id="ref-idm45637752286168"></a>.<a id="ref-idm45637752280760"></a>
-->

您丢失数据的最有可能的方式是什么？它是否在狭窄的时间窗口内在多个地理区域中丢失了一组特定的六个不同磁盘？或者，是操作员不小心运行了一个删除所有文件的脚本，还是导致一半存储节点同时失败的固件错误，还是静默损坏了 1% 对象的软件错误？抵御这些威胁是真正的 SRE 工作发生的地方 <a id="ref-idm45637752293768"></a><a id="ref-idm45637752288888"></a>in<a id="ref-idm45637752289512"></a><a id="ref-idm45637752286168"></a>。<a id="ref-idm45637752280760"></a>

<!-- English original
<a id="ref-real-world_durability"></a>
-->

<a id="ref-real-world_durability"></a>

<!-- English original
## Real-World Durability
-->

## 现实中的数据持久性

<!-- English original
<a id="ref-ch17.html8"></a>In the real world, the incidents that affect you worst are the ones that you don’t see coming: the “unknown unknowns.” If you saw something coming and didn’t protect against it, you weren’t doing your job anyway! Because we never know when a truck will plow into a data center or when someone will let an intern loose on production infrastructure, we need to devote our efforts to not only reducing the scope of bad things that can happen, but also being able to recover from the things that do. <em>Bad things will happen</em>. Reliable companies are the ones that are able to respond and recover before a user is impacted.
-->

<a id="ref-ch17.html8"></a>在现实世界中，对你影响最严重的事件是你看不到的：“未知的未知数”。如果你看到有什么东西来了，但没有防御它，你就没有做好你的工作！因为我们永远不知道卡车何时会进入数据中心，或者何时有人让实习生在生产基础设施上放松，我们需要努力减少可能发生的坏事的范围，而且能够从这些事情中恢复过来。<em>坏事会发生</em>。可靠的公司是能够在用户受到影响之前做出响应和恢复的公司。

<!-- English original
So, where do we start when guarding against the unknown? We’re going to devote the rest of this chapter to durability strategies that span the four pillars of durability engineering:
-->

那么，在防御未知的情况下，我们从哪里开始呢？我们将把本章的其余部分用于跨越持久性工程的四大支柱的持久性策略：

<!-- English original
- Isolation
- Protection
- Verification
- Automation
-->

- 隔离
- 保护
- 验证
- 自动化

<!-- English original
<a id="ref-isolation"></a>
-->

<a id="ref-isolation"></a>

<!-- English original
### Isolation
-->

### 隔离

<!-- English original
<em><a id="ref-ch17.html9"></a><a id="ref-ch17.html10"></a>Strong isolation is the key to failure independence.</em>
-->

<em><a id="ref-ch17.html9"></a><a id="ref-ch17.html10"></a>强烈的隔离是失败独立的关键。</em>

<!-- English original
Durability on the basis of replication hinges entirely on these replicas failing independently. Even though this might seem pretty obvious, there is usually a large correlation between failure of individual components in a system. A data center fire might destroy on-site backups; a bad batch of hard drives might fail within a short timeframe; a software bug might corrupt all your replicas simultaneously. In these situations, you’ve suffered from a lack of isolation.
-->

复制能提高数据持久性，靠的是各副本独立发生故障。这个前提看似理所当然，但系统组件的故障往往高度相关。数据中心失火可能烧毁现场的备份，同一批有缺陷的硬盘可能在短期内陆续损坏，软件缺陷也可能一次破坏所有副本。这些情况都暴露出隔离不足。

<!-- English original
Physical isolation is an obvious concern, but perhaps even more important are investments in <em>logical</em> and <em>operational</em> isolation.
-->

物理隔离是一个明显的问题，但也许更重要的是投资于 <em>逻辑</em> 和 <em>操作</em> 隔离。

<!-- English original
<a id="ref-physical_isolation"></a>
-->

<a id="ref-physical_isolation"></a>

<!-- English original
#### Physical isolation
-->

#### 物理隔离

<!-- English original
<a id="ref-idm45637752268392"></a><a id="ref-idm45637752267144"></a>To put it succinctly, store your stuff on different stuff.
-->

<a id="ref-idm45637752268392"></a><a id="ref-idm45637752267144"></a>简而言之，将您的东西存放在不同的东西上。

<!-- English original
There’s a wide spectrum of physical failure domains that spans from disks to machines, to racks, to rows, to power feeds, to network clusters, to data centers, to regions or even countries. Isolation improves as you go up the stack, but usually comes with a significant cost, complexity, or performance penalty. Storing state across multiple geographic regions often comes with high network and hardware costs, and often entails a big increase in latency. At Dropbox, we design data placement algorithms taking into consideration the power distribution schematics in the data center to minimize the impact of a power outage. For many companies this is clearly overkill.
-->

有广泛的物理故障域，从磁盘到机器，再到机架，到行，电源，到网络集群，数据中心，区域甚至国家。随着堆栈的增加，隔离度会提高，但通常会带来显着的成本、复杂性或性能损失。跨多个地理区域的存储状态通常会带来高昂的网络和硬件成本，并且通常会导致延迟大幅增加。在 Dropbox，我们设计数据放置算法，考虑到数据中心的配电原理图，以尽量减少停电的影响。对于许多公司来说，这显然是多余的。

<!-- English original
Every company needs to pick an isolation level that matches its desired guarantees and technical feasibility, but after a level is chosen, it’s important to <em>own it</em>. “If this data center burns down, we’re going to lose all of our data and the company is over” is not necessarily an irresponsible statement, but it is irresponsible to be caught by surprise when you’re unsure of what isolation guarantees you actually have.
-->

每家公司都需要选择一个与其所需保证和技术可行性相匹配的隔离级别，但在选择了一个级别后，<em>拥有它</em>很重要。“如果这个数据中心被烧毁，我们将丢失我们所有的数据，公司已经结束”不一定是一个不负责任的说法，但当你不确定你的隔离保证了什么样的孤立保证时，不负责任是不负责任的。

<!-- English original
There are other dimensions to physical isolation, like dual-sourcing your hardware or operating multiple hardware revisions of disks and storage devices. Although this is outside the scope of many companies, large infrastructure providers will usually buy hardware components from multiple suppliers to minimize the impact of a production shortage or a hardware bug. You’d likely be surprised how often bugs show up in components like disk drivers, routing firmware, and RAID cards. Judicious adoption of hardware diversity can reduce the impact of catastrophic failures and provide a backup option if a new hardware class doesn’t pass production validation testing.
-->

物理隔离还有其他维度，例如双源硬件或操作磁盘和存储设备的多个硬件版本。尽管这超出了许多公司的范围，但大型基础设施供应商通常会从多个供应商处购买硬件组件，以尽量减少生产短缺或硬件错误的影响。您可能会惊讶于磁盘驱动程序、路由固件和 RAID 卡等组件中出现的错误频率。如果新的硬件类未通过生产验证测试，明智地采用硬件多样性可以减少灾难性故障的影响，并提供备份选项。

<!-- English original
<a id="ref-logical_isolation"></a>
-->

<a id="ref-logical_isolation"></a>

<!-- English original
#### Logical isolation
-->

#### 逻辑隔离

<!-- English original
<a id="ref-idm45637752261400"></a><a id="ref-idm45637752259752"></a>Failures tend to cascade and bugs tend to propagate. If one system goes down, it will often hose everything else in the process. If one bad node begins writing corrupt data to another node, that data can propagate through the system and corrupt an increasingly large share of your storage. These failures happen because distributed systems often have strong logical dependencies between components.
-->

<a id="ref-idm45637752261400"></a><a id="ref-idm45637752259752"></a>失败倾向于级联，错误倾向于传播。如果一个系统出现故障，它通常会在此过程中对其他所有内容进行软管。如果一个坏节点开始将损坏的数据写入另一个节点，则该数据可以通过系统传播并破坏越来越多的存储空间。这些故障的发生是因为分布式系统通常在组件之间具有很强的逻辑依赖性。

<!-- English original
The key to logical isolation is to build loosely coupled systems.
-->

逻辑隔离的关键是构建松耦合的系统。

<!-- English original
Logical isolation is difficult to achieve. Database replicas will happily store corrupt data issued to them by the primary database. A quorum consensus protocol like Zookeeper will also suffer the same fate. These systems are not only tightly coupled from a durability perspective, they’re tightly coupled from an availability perspective: if a load spike leads to a failure of one component, there is usually an even greater load applied to the other components, which subsequently also fail.
-->

逻辑隔离不容易做到。主库发出损坏的数据，副本也会照样存下来。ZooKeeper 一类基于法定人数的共识系统同样会遇到这个问题。这类系统在数据持久性和可用性方面都存在紧耦合。突发负载让一个组件失效后，其他组件通常会承受更大压力，也可能随之失效。

<!-- English original
Strong logical isolation usually needs to be designed into the underlying architecture of a system.
-->

强大的逻辑隔离通常需要设计到系统的底层架构中。

<!-- English original
One example at Dropbox is region isolation within the storage system. File objects at Dropbox are replicated extensively within a single geographical region, but also duplicated in a completely separate geographical region on the other side of the country. The replication protocols within a region are quite complicated and designed for high storage efficiency, but the API between the two regions is extremely simple: primarily just `put` and `get`, as illustrated in [Figure 17-2](#ref-isolated_multiregion_storage_architecture).
-->

Dropbox 的一个例子是存储系统中的区域隔离。Dropbox 的文件对象在一个地理区域内被广泛复制，但也在该国另一边完全独立的地理区域中复制。区域内的复制协议非常复杂，并且设计用于高存储效率，但两个区域之间的 API 非常简单：主要是 `put` 和 `get`，如 [图 17-2](#ref-isolated_multiregion_storage_architecture) 所示。

<!-- English original
<a id="ref-isolated_multiregion_storage_architecture"></a>
-->

<a id="ref-isolated_multiregion_storage_architecture"></a>

<!-- English original
![Isolated multiregion storage architecture.](assets/ssre_1702.png)
-->

![孤立的多区域存储架构。](assets/ssre_1702.png)

<!-- English original
<em>Figure 17-2. Isolated multiregion storage architecture</em>
-->

<em>图 17-2　隔离多区域存储架构</em>

<!-- English original
Strong isolation between regions is a nice way to use modularity to hide complexity, but it comes at a significant cost in terms of replication overhead. So why would a company spend more than it needs to for storage?
-->

区域之间的强隔离是使用模块化隐藏复杂性的好方法，但就复制开销而言，它付出了巨大的代价。那么，为什么一家公司在存储方面的支出会超过它的需要呢？

<!-- English original
The abstraction boundary between storage regions makes it extremely hard for cascading issues to propagate across regions. The loose logical coupling and simple API makes it difficult for a bug or inconsistency in one region to impact the other. The loose coupling also makes it possible to take an entire region down in an emergency without impacting our end users; in fact, we take a region down every week as a test exercise. This architecture results in a system that is extremely reliable from an availability and durability perspective, without imposing a significant operational burden on the engineers who run the system.
-->

存储区域之间的抽象边界使得级联问题很难跨区域传播。松散的逻辑耦合和简单的 API 使一个区域的错误或不一致难以影响另一个区域。松耦合还可以在不影响我们最终用户的情况下在紧急情况下将整个区域击落；事实上，我们每周都会将一个区域作为测试练习。这种架构从可用性和持久性的角度来看，系统非常可靠，不会给运行该系统的工程师带来巨大的操作负担。

<!-- English original
<a id="ref-operational_isolation"></a>
-->

<a id="ref-operational_isolation"></a>

<!-- English original
#### Operational isolation
-->

#### 操作隔离

<!-- English original
<a id="ref-ch17.html11"></a><a id="ref-ch17.html12"></a>The most important dimension to isolation is operational isolation, yet it is one that is often overlooked. You can build one of the world’s most sophisticated distributed storage systems, with extensive replication and physical and logical isolation, but then let someone run a fleet-wide firmware upgrade that causes disk writes to fail, or to accidentally reboot all your machines. These aren’t academic examples; we’ve seen both happen in the early days of Dropbox.
-->

<a id="ref-ch17.html11"></a><a id="ref-ch17.html12"></a>隔离最重要的维度是操作隔离，但它是经常被忽视的。您可以构建世界上最复杂的分布式存储系统之一，具有广泛的复制和物理和逻辑隔离，但随后让某人运行全队的固件升级，导致磁盘写入失败，或者意外重新启动所有机器。这些不是学术例子。我们已经看到这两者都发生在 Dropbox 的早期。

<!-- English original
Typically, the most dangerous component of a system is the people who operate it. Mature SRE organizations recognize this and build systems to protect against themselves. I elaborate more on protections in the next section, but one critical set of protections is isolation across release process, tooling, and access controls. This means implementing restrictions to prevent potentially dangerous batch processes from running across multiple isolation zones simultaneously.
-->

通常，系统中最危险的组件是操作它的人。成熟的 SRE 组织认识到这一点并建立系统以防御自己。我在下一节中详细阐述了保护，但一组关键的保护是跨发布过程、工具和访问控制的隔离。这意味着实施限制以防止潜在危险的批处理同时跨多个隔离区运行。

<!-- English original
Operational isolation is enforced at many layers of the Dropbox stack, but one particular example is isolation in the code release process for the storage system. Some parts of the Dropbox code base are pushed to production every day, in use cases for which correctness or durability aren’t at stake, but for the underlying storage system, we adopt a multiweek release process that ensures that at least one fully replicated copy of data is stored on a thoroughly vetted version of the code at all times, as depicted in [Figure 17-3](#ref-storage_system_code_release_process).
-->

Dropbox 在技术栈的许多层面都采用了运维隔离，存储系统的代码发布流程就是一个例子。Dropbox 代码库中不涉及关键正确性或数据持久性的部分可以每天发布到生产环境。底层存储系统则采用持续数周的发布流程，确保始终至少有一份完整复制的数据由经过充分审查的代码版本保存，如[图 17-3](#ref-storage_system_code_release_process) 所示。

<!-- English original
<a id="ref-storage_system_code_release_process"></a>
-->

<a id="ref-storage_system_code_release_process"></a>

<!-- English original
![Storage system code release process.](assets/ssre_1703.png)
-->

![存储系统代码发布流程。](assets/ssre_1703.png)

<!-- English original
<em>Figure 17-3. Storage system code release process.</em>
-->

<em>图 17-3　存储系统代码发布流程。</em>

<!-- English original
All new versions of storage code go through an extensive unit testing and integration testing process to catch any trivial errors, followed by overnight end-to-end durability testing on a randomized synthetic workload. We also run a set of long-running version-skew tests during which different code versions are run simultaneously on different nodes in the system; code pushes aren’t atomic, so we need to ensure that old and new versions of code are compatible with each other. After these tests have all passed, the release is automatically marked as “green” and is ready to be pushed to the staging cluster.
-->

所有新版本的存储代码都经过广泛的单元测试和集成测试过程，以捕获任何琐碎的错误，然后对随机合成工作负载进行一夜之间的端到端持久性测试。我们还运行了一组长时间运行的版本偏差测试，在此期间，不同的代码版本在系统中的不同节点上同时运行；代码推送不是原子的，因此我们需要确保新旧版本的代码相互兼容。在这些测试全部通过后，版本会自动标记为“绿色”，并准备被推送到暂存集群。

<!-- English original
The staging cluster is an actual production deployment of the storage system that stores a mirror of a subset of production data. This is a relatively large cluster storing many tens of petabytes across multiple geographical regions. The code runs on this cluster for a full week and is subjected to the same workloads, monitoring, and verification as the rest of the storage system. After a week in staging the individual “DRIs” (directly responsible individuals—the engineers who “own” each subsystem) sign off that each software component is operating correctly and without any significant performance degradation. At this point, the software is ready to be pushed to the first real production region.
-->

分级集群是存储系统的实际生产部署，它存储生产数据子集的镜像。这是一个相对较大的集群，在多个地理区域中存储了数十 PB 的字节。该代码在该集群上运行整整一周，并与存储系统的其余部分相同，受到相同的工作负载、监控和验证。在对单个“DRIS”进行一周后（直接负责的个人——“拥有”每个子系统的工程师）签署每个软件组件的运行正常，并且没有任何显着的性能下降。此时，该软件已准备好推送到第一个真正的生产区域。

<!-- English original
Code is pushed to the first production region and runs for another week before it can be safely pushed to the remaining regions. Recall that the multiregion architecture of the storage system ensures that all data in one region is replicated in at least one other region, avoiding any risk of data loss from a single code push. Internal verification systems are tuned to detect any anomalies within this one-week timeframe, but in practice, any potential durability issues are caught well before making it this far. The multiregion deployment model is tremendously valuable, however, at catching any performance or availability issues that arise only at large scale.
-->

代码被推送到第一个生产区域并运行一周，然后才能安全地将其推送到剩余区域。回想一下，存储系统的多区域架构确保了一个区域中的所有数据至少在另一个区域中复制，从而避免了单个代码推送中任何数据丢失的风险。内部验证系统经过调整，可在这一周的时间范围内检测任何异常情况，但实际上，在实现这一目标之前，任何潜在的持久性问题都被很好地捕获。然而，多区域部署模型在捕获仅大规模出现的任何性能或可用性问题方面非常有价值。

<!-- English original
The release process is pipelined so that there are always multiple versions of code rolling out to production. The process itself is also automated to a large extent to avoid any operator errors. For practical reasons, we also support a “break-glass” procedure to allow sign-off on any emergency changes that need to be fast-tracked to production, along with extensive logging.
-->

发布过程是流水线的，因此总是有多个版本的代码推出到生产中。该过程本身在很大程度上也是自动化的，以避免任何操作员错误。出于实际原因，我们还支持“防碎玻璃”程序，以允许对任何需要快速生产的紧急变化以及广泛的伐木进行签字。

<!-- English original
The thoroughness in this release process allows us to provide an extremely high level of durability, but it’s clearly overkill for the vast majority of use cases. Operational isolation comes at a cost, which is usually measured in inconvenience or engineer frustration. At a small company, it can be incredibly convenient to run a batch job across all machines simultaneously, or for engineers to be able to SSH into any server in the fleet. As a company grows, though, investments in operational isolation not only guard against major disasters, but also allow a team to move faster by providing guardrails within which to iterate and develop quickly<a id="ref-idm45637752242344"></a><a id="ref-idm45637752228200"></a>.<a id="ref-idm45637752226792"></a><a id="ref-idm45637752234024"></a>
-->

此发布过程的彻底性使我们能够提供极高的持久性，但对于绝大多数用例来说，这显然是多余的。操作隔离是有代价的，通常以不便或工程师的挫折来衡量。在一家小公司，同时在所有机器上运行批量作业或让工程师能够通过 SSH 进入车队中的任何服务器可能非常方便。然而，随着公司的发展，在运营隔离方面的投资不仅可以防止重大灾难，而且还可以通过提供护栏来更快地移动，从而使团队能够在其中快速迭代和发展<a id="ref-idm45637752242344"></a><a id="ref-idm45637752228200"></a>。<a id="ref-idm45637752226792"></a><a id="ref-idm45637752234024"></a>

<!-- English original
<a id="ref-protection"></a>
-->

<a id="ref-protection"></a>

<!-- English original
## Protection
-->

## 保护

<!-- English original
<em><a id="ref-ch17.html13"></a>Your biggest durability threat is yourself.</em>
-->

<em><a id="ref-ch17.html13"></a>您最大的持久性威胁是您自己。</em>

<!-- English original
In an ideal world, we would always catch bad things before they happen. This is an unrealistic goal, of course, but still worth investing significant effort in attempting to achieve. In addition to safeguards to prevent disasters, you need a well-thought-out set of recovery mechanisms to mitigate any issues that slip through the cracks.
-->

在一个理想的世界里，我们总是会在坏事发生之前抓住它们。当然，这是一个不切实际的目标，但仍然值得投入大量精力来实现。除了防止灾害的保障措施外，您还需要一套经过深思熟虑的恢复机制来缓解任何从裂缝中溜走的问题。

<!-- English original
<a id="ref-testing"></a>
-->

<a id="ref-testing"></a>

<!-- English original
### Testing
-->

### 测试

<!-- English original
<a id="ref-idm45637752216504"></a>The first protection most engineers think of is simply <em>testing</em>. Everyone knows that you need good tests to produce reliable software. Companies often invest significant effort in unit testing to catch basic logic errors but underinvest in comprehensive end-to-end integration testing. Mocking out parts of the software stack allows fine-grained testing but can hide complex race conditions or cross-system interactions that occur in a real production deployment. In any distributed system, there is no substitute for running the full software stack in a test environment and validating correctness on long-running workloads. In more advanced use cases, you can use <em>fault-injection</em> to trigger failures of system components during this integration testing. In our experience, codepaths that handle failures and corner cases are far more error-prone than more common flows.
-->

<a id="ref-idm45637752216504"></a>大多数工程师想到的第一个保护只是<em>测试</em>。每个人都知道您需要良好的测试才能生产出可靠的软件。公司经常在单元测试上投入大量精力来捕捉基本的逻辑错误，但在全面的端到端集成测试中投资不足。模拟软件堆栈的各个部分可以进行细粒度的测试，但可以隐藏在实际生产部署中发生的复杂的竞争条件或跨系统交互。在任何分布式系统中，在测试环境中运行完整的软件堆栈并验证长期运行的工作负载的正确性是无可替代的。在更高级的用例中，您可以使用 <em>fault-injection</em> 在本集成测试中触发系统组件的故障。根据我们的经验，处理故障和拐角情况的代码路径比更常见的流更容易出错。

<!-- English original
<a id="ref-safeguards"></a>
-->

<a id="ref-safeguards"></a>

<!-- English original
### Safeguards
-->

### 保障

<!-- English original
<a id="ref-idm45637752239304"></a>As mentioned previously, the biggest durability risk in a system is often yourself. So how do you guard against your own fallibility? Let’s begin with an example of one of the worst production issues in the history of Dropbox.
-->

<a id="ref-idm45637752239304"></a>如前所述，系统中最大的持久性风险通常是您自己。那么，如何防范自己的错误呢？让我们以 Dropbox 历史上最糟糕的生产问题之一的例子开始。

<!-- English original
Many years ago, an operator accidentally left out a set of quotation marks when running a distributed shell operation across a set of databases. The operator intended to run
-->

许多年前，一个操作员在一组数据库中运行分布式外壳操作时意外地遗漏了一组引号。运营商打算运行

<!-- English original
~~~
dsh --group "hwclass=database lifecycle=reinstall" reimage.sh
~~~
-->

~~~
dsh --group "hwclass=database lifecycle=reinstall" reimage.sh
~~~

<!-- English original
but instead typed the following:
-->

但却输入了以下内容：

<!-- English original
~~~
dsh --group hwclass=database lifecycle=reinstall reimage.sh
~~~
-->

~~~
dsh --group hwclass=database lifecycle=reinstall reimage.sh
~~~

<!-- English original
This is an easy mistake to make, but the end result was disastrous. This command caused the command `lifecycle=reinstall reimage.sh` to attempt to run on every database in the fleet instead of just running `reimage.sh` on databases that were slated for reinstall, taking down a large fraction of our production databases. The immediate impact of this was a widely publicized two-day outage during which a number of Dropbox services were unavailable, but the long-term impact was a process of significant investment to prevent any such events from ever happening again.
-->

这是一个容易犯的错误，但最终的结果是灾难性的。此命令导致命令 `lifecycle=reinstall reimage.sh` 尝试在舰队中的每个数据库上运行，而不是仅在计划重新安装的数据库上运行 `reimage.sh`，从而删除我们的大部分生产数据库。其直接影响是广为人知的为期两天的中断，在此期间无法使用许多 Dropbox 服务，但长期影响是一项重大投资过程，以防止任何此类事件再次发生。

<!-- English original
The immediate point of reflection following an outage such as this is that <em>the operator is not to blame</em>. If it’s possible for a simple mistake to cause a large-scale outage, that’s a process failure, not a personnel failure. Don’t hate the player, hate the game.
-->

像这样的中断后的直接反射点是 <em>操作员不应该受到责备</em>。如果一个简单的错误可能导致大规模中断，那是过程失败，而不是人员故障。不要讨厌玩家，讨厌游戏。

<!-- English original
There are many obvious safeguards to implement in a situation like this. We added access controls that prevent rebooting a live database host—a very basic protection, but one that’s often overlooked. We changed the syntax of the distributed shell command to make it less vulnerable to typos. We added isolation-based restrictions within our tooling that reject any distributed command that is run simultaneously across multiple isolation domains. Most important, however, we significantly invested in automation to obviate the need for an operator to ever need to run a script like this, and instead relied on systems more reliable than a human at a keyboard.
-->

在这种情况下，有许多明显的保障措施可以实施。我们添加了防止重新启动实时数据库主机的访问控制——这是一种非常基本的保护，但经常被忽视。我们更改了分布式 shell 命令的语法，使其不容易受到错字的影响。我们在我们的工具中添加了基于隔离的限制，以拒绝在多个隔离域中同时运行的任何分布式命令。然而，最重要的是，我们在自动化方面投入了大量资金，以消除运营商需要运行这样的脚本的需要，而是依赖于比键盘上的人更可靠的系统。

<!-- English original
The need for protections must be maintained as an engineering principle so that safeguards are developed alongside initial deployment of the systems they protect.
-->

必须保持对保护的需求作为工程原则，以便在它们保护的系统的初始部署中制定保护措施。

<!-- English original
<a id="ref-recovery_ch17"></a>
-->

<a id="ref-recovery_ch17"></a>

<!-- English original
### Recovery
-->

### 恢复

<!-- English original
<a id="ref-idm45637752196232"></a>Failures will happen. The mark of a strong operational team is the ability to recover from disasters quickly and without long-term impact on customers.
-->

<a id="ref-idm45637752196232"></a>失败会发生。强大的运营团队的标志是能够快速从灾难中恢复，并且不会对客户产生长期影响。

<!-- English original
An important design consideration is to attempt to <em>always have an undo button</em>—that is, to design systems such that there is sufficient state to reverse an unintended operation or to recover from an unexpected corruption. Logs, backups, and historical versions can greatly aid in recoverability following an incident, particularly when accompanied by a well-rehearsed procedure for actually performing the recovery.
-->

一个重要的设计考虑是尝试 <em>始终有一个撤消按钮</em>——即设计系统，使有足够的状态可以逆转意外操作或从意外损坏中恢复。日志、备份和历史版本可以极大地帮助事件发生后的可恢复性，特别是在伴随着用于实际执行恢复的精心排练的程序时。

<!-- English original
One technique for mitigating the impact of dangerous transformations is to buffer the underlying mutation for sufficient time to run verification mechanisms on the new state. The file deletion life cycle at Dropbox is designed in such a way so as to prevent live-deleting any object in the system, and instead wraps these transformations with comprehensive safeguards, as demonstrated in [Figure 17-4](#ref-object_deletion_flow).
-->

减轻危险转换影响的一种技术是缓冲潜在的突变有足够的时间在新状态上运行验证机制。Dropbox 中的文件删除生命周期的设计方式是为了防止系统中的任何对象实时删除，而是用全面的保护措施包装这些转换，如 [图 17-4](#ref-object_deletion_flow) 所示。

<!-- English original
<a id="ref-object_deletion_flow"></a>
-->

<a id="ref-object_deletion_flow"></a>

<!-- English original
![Object deletion flow.](assets/ssre_1704.png)
-->

![对象删除流程。](assets/ssre_1704.png)

<!-- English original
<em>Figure 17-4. Object deletion flow</em>
-->

<em>图 17-4　对象删除流程</em>

<!-- English original
Application-level file deletion at Dropbox is a relatively complex process involving user-facing restoration features, version tracking, data retention policies, and reference counting. This process has been extensively tested and hardened over many years, but the inherent complexity poses a risk from a recovery perspective. As a final line of defense, we protect against deletions on the storage disks themselves, to guard against any potential issues in these higher layers.
-->

Dropbox 上的应用程序级文件删除是一个相对复杂的过程，涉及面向用户的恢复功能、版本跟踪、数据保留策略和引用计数。多年来，这一过程经过广泛测试和硬化，但从恢复的角度来看，固有的复杂性带来了风险。作为最后一道防线，我们可以防止存储磁盘本身的删除，以防止这些更高层中的任何潜在问题。

<!-- English original
When a delete is issued to a physical storage node, the object isn’t immediately unlinked. Instead, it is moved to a temporary “trash” location on the disk for safe-keeping while we perform further verification. A system called the Trash Inspector iterates over all volumes in trash and ensures that all objects have either been legitimately deleted or safely moved to other storage nodes (in the course of internal filesystem operations). Only after trash inspection has passed and a given safety period has elapsed is the volume eligible for unlinking from disk via an asynchronous process that can be disabled during an emergency.
-->

向物理存储节点发出 DELETE 时，该对象不会立即取消链接。相反，它被移动到磁盘上的临时“垃圾箱”位置，以便在我们进行进一步验证时进行安全保管。一个称为垃圾检查器的系统遍历垃圾箱中的所有卷，并确保所有对象都已合法删除或安全地移动到其他存储节点（在内部文件系统操作过程中）。只有在垃圾检查通过并且经过给定的安全期后，才有资格通过异步进程从磁盘中取消链接，该过程可以在紧急情况下被禁用。

<!-- English original
Recovery mechanisms are often expensive to implement and maintain, especially in storage use cases in which they impose additional storage overhead and higher hardware utilization. It’s thus important to analyze where irrevocable transformations occur in the stack and to make informed decisions about where recovery mechanisms need to be inserted to provide comprehensive risk mitigation.<a id="ref-idm45637752204568"></a>
-->

恢复机制的实施和维护通常很昂贵，特别是在它们带来额外的存储开销和更高的硬件利用率的存储用例中。因此，重要的是要分析堆栈中发生不可撤销的转换，并就需要插入恢复机制以提供全面的风险降低做出明智的决定非常重要。<a id="ref-idm45637752204568"></a>

<!-- English original
<a id="ref-verification"></a>
-->

<a id="ref-verification"></a>

<!-- English original
## Verification
-->

## 验证

<!-- English original
<em><a id="ref-ch17.html14"></a><a id="ref-ch17.html15"></a>You will mess up; prioritize failure detection</em>.
-->

<em><a id="ref-ch17.html14"></a><a id="ref-ch17.html15"></a>你会搞砸的；优先故障检测</em>。

<!-- English original
In a large, complex system the best protection is often the ability to detect anomalies and recover from them as soon as they occur. This is clearly true when you are monitoring availability of a production system or when tracking performance characteristics, but it is also particularly relevant when you’re engineering for durability.
-->

在一个大型复杂的系统中，最好的保护通常是能够检测到异常并在它们发生后立即从中恢复。当您监控生产系统的可用性或跟踪性能特征时，这显然是正确的，但当您为持久性进行工程设计时，这一点也特别重要。

<!-- English original
<a id="ref-power_of_zero"></a>
-->

<a id="ref-power_of_zero"></a>

<!-- English original
### The Power of Zero
-->

### 零的力量

<!-- English original
<a id="ref-idm45637752188456"></a><a id="ref-idm45637752187208"></a><a id="ref-idm45637752185992"></a>Is your storage system correct? Is it really, <em>really</em> correct? Can you say with 100% confidence that the data in your system is consistent and none of it is missing? In many storage systems this is certainly not the case. Maybe there was a bug five years ago that left some dangling foreign key relations in your database. Maybe Bob ran a bad database split a while ago that resulted in some rows on the wrong shards. Maybe there’s a low background level of mysterious 404s from the storage system that you just keep an eye on and make sure the rate doesn’t go up. Issues like this exist in systems everywhere, but they come at a huge operational cost. They obscure any new errors that occur, they complicate monitoring and development, and they can compound over time to further compromise the integrity of your data.
-->

<a id="ref-idm45637752188456"></a><a id="ref-idm45637752187208"></a><a id="ref-idm45637752185992"></a>您的存储系统是否正确？真的，<em>真的</em>正确吗？你能 100% 置信地说你系统中的数据是一致的，没有一个丢失吗？在许多存储系统中，情况肯定不是这样。也许五年前有一个错误，在你的数据库中留下了一些悬而未决的外键关系。也许 Bob 不久前运行了一个糟糕的数据库拆分，导致了错误的分片上的一些行。也许您只需密切关注并确保速度不会上升，存储系统中的神秘 404 的背景就会很低。任何地方的系统都存在这样的问题，但它们付出了巨大的运营成本。它们掩盖了发生的任何新错误，它们使监控和开发变得复杂，并且随着时间的推移它们可能会复合以进一步损害数据的完整性。

<!-- English original
Knowing with high certainty that a system has zero errors is a tremendously empowering concept. If a system has an error today but didn’t yesterday, something bad happened between then and now. It allows teams to set tight alert thresholds and respond rapidly to issues. It allows developers to build new features with the confidence that any bugs will be caught quickly. It minimizes the mental overhead of having to reason about corner cases regarding data consistency. Most important, however, it allows a team to sleep well at night knowing that they are being worthy of their users’ trust.
-->

非常确定地知道系统的错误是一个极大的授权概念。如果系统今天有错误但昨天没有，那么从那时到现在就发生了一些不好的事情。它允许团队设置紧密的告警阈值并快速响应问题。它允许开发人员构建新功能，相信任何错误都会被快速捕获。它最大限度地减少了不得不推理有关数据一致性的极端情况的心理开销。然而，最重要的是，它可以让团队在晚上睡得好觉，因为他们知道他们值得用户信任。

<!-- English original
The first step toward having zero errors is knowing whether you have any errors to begin with. This insight often requires significant technical investment but pays heavy dividends.
-->

零错误的第一步是知道您是否有任何错误一开始。这种洞察力通常需要大量的技术投资，但会带来丰厚的回报。

<!-- English original
<a id="ref-verification_coverage"></a>
-->

<a id="ref-verification_coverage"></a>

<!-- English original
### Verification Coverage
-->

### 验证覆盖率

<!-- English original
<a id="ref-ch17.html16"></a>At Dropbox, we built a highly reliable geographically distributed storage system that stores multiple exabytes of data. It’s a completely custom software stack from the ground up, all the way from the disk scheduler to the frontend nodes servicing external traffic. Although developing this system in-house was a huge technical undertaking, the largest part of the project wasn’t actually writing the storage system itself. Significantly more time and effort were devoted to developing verification systems than the underlying system they are verifying! This might seem surprising outside the context of a system that is required to be absolutely correct at all times.
-->

<a id="ref-ch17.html16"></a>在 Dropbox 中，我们构建了一个高度可靠的地理分布存储系统，用于存储多个 EB 的数据。它是一个完全定制的软件堆栈，从磁盘调度程序到为外部流量提供服务的前端节点。尽管在内部开发这个系统是一项巨大的技术工作，但该项目的最大部分实际上并不是编写存储系统本身。与他们正在验证的底层系统相比，开发验证系统的时间和精力要多得多！这在一个系统的上下文之外似乎是令人惊讶的，在任何时候都需要绝对正确的系统。

<!-- English original
We operate a deep stack of verification systems at Dropbox. In aggregate, these systems generate almost as much system load as the production traffic generated by our users! Some of these verifiers cover individual critical system components and some provide end-to-end coverage, with the full stack designed to provide immediate detection of any serious data correctness issues.
-->

我们在 Dropbox 上运行大量验证系统。总的来说，这些系统产生的系统负载几乎与用户生成的生产流量一样多！其中一些验证器涵盖各个关键系统组件，一些提供端到端覆盖，全栈旨在提供对任何严重数据正确性问题的即时检测。

<!-- English original
<a id="ref-disk_scrubber"></a>
-->

<a id="ref-disk_scrubber"></a>

<!-- English original
#### Disk Scrubber
-->

#### 磁盘洗涤器

<!-- English original
<a id="ref-idm45637752162776"></a>The Disk Scrubber runs on every storage node and continually reads each block on disk, validating the contents against our application-level checksums. Internal disk checksums and S.M.A.R.T. status reporting provide the illusion of a reliable storage medium, but corruptions routinely slip through these checks, especially in storage clusters numbering hundreds of thousands or millions of disks. Blocks on disk become silently corrupted or go missing, disks fail without notice, and fsyncs don’t always fsync.
-->

<a id="ref-idm45637752162776"></a>磁盘清理器在每个存储节点上运行，并不断读取磁盘上的每个块，根据我们的应用程序级校验和验证内容。内部磁盘校验和和 S.M.A.R.T. 状态报告提供了可靠存储介质的错觉，但经常会通过这些检查，特别是在数十万或数百万个磁盘的存储集群中。磁盘上的块被静默损坏或丢失，磁盘在没有通知的情况下发生故障，fsync 并不总是 fsync。

<!-- English original
The Disk Scrubber finds errors on disks every single day at Dropbox. These errors trigger an automated mechanism that re-replicates the data and remediates the disk failure. Rapid detection and recovery from disk corruption is crucial to achieving durability guarantees. Recall that the durability formula for <em>R(loss)</em> given earlier in this chapter depends heavily on MTTR from failure. If MTTR is estimated at 24 hours but it takes a month to notice a silent disk corruption, you will have missed your durability targets by several orders of magnitude.
-->

磁盘清理器每天在 Dropbox 上发现磁盘上的错误。这些错误触发了一种自动机制，可以重新复制数据并修复磁盘故障。快速检测和从磁盘损坏中恢复对于实现持久性保证至关重要。回想一下，本章前面给出的 <em>R(loss)</em> 的持久性公式在很大程度上取决于故障的 MTTR。如果 MTTR 估计为 24 小时，但需要一个月的时间才能注意到无声磁盘损坏，那么您将错过几个数量级的持久性目标。

<!-- English original
<a id="ref-index_scanner"></a>
-->

<a id="ref-index_scanner"></a>

<!-- English original
#### Index Scanner
-->

#### 索引扫描仪

<!-- English original
<a id="ref-idm45637752180136"></a>The Index Scanner continually iterates over the top-level storage indices, looks up the set of storage nodes that are meant to be storing a given block, and then checks each of these nodes to make sure the block is there. The scanner provides an end-to-end check within the storage system to ensure that the storage metadata is consistent with the blocks stored by the disks themselves. The scanner itself is a reasonably large system totaling many hundreds of processes, generating over a million checks per second.
-->

<a id="ref-idm45637752180136"></a>索引扫描器不断迭代顶级存储索引，查找要存储给定块的存储节点集，然后检查每个节点以确保该块存在。扫描仪在存储系统中提供端到端检查，以确保存储元数据与磁盘本身存储的块一致。扫描仪本身是一个相当大的系统，总计数百个进程，每秒产生超过一百万个检查。

<!-- English original
<a id="ref-storage_watcher"></a>
-->

<a id="ref-storage_watcher"></a>

<!-- English original
#### Storage Watcher
-->

#### 存储观察者

<!-- English original
<a id="ref-idm45637752175272"></a>One challenge we faced when building verifiers was that if the same engineer who wrote a component also implements the corresponding verifier, they can end up baking any of their broken assumptions into the verifier itself. We wanted to ensure that we had true end-to-end black-box coverage, even if an engineer misunderstood an API contract or an invariant.
-->

<a id="ref-idm45637752175272"></a>在构建验证器时，我们面临的一个挑战是，如果编写组件的同一位工程师也实现了相应的验证器，他们最终可能会将他们的任何错误假设都烘焙到验证器本身中。我们希望确保我们拥有真正的端到端黑盒覆盖，即使工程师误解了 API 合同或不变的。

<!-- English original
The Storage Watcher was written by an SRE who wasn’t involved in building the storage system itself. It samples 1% of all blocks written to the system and attempts to fetch them back from storage after a minute, an hour, a day, a week, and a month. This provides full-stack verification coverage if all else fails and alerts us to any potential issues that might arise late in the lifetime of a block.<a id="ref-idm45637752177768"></a>
-->

Storage Watcher 是由一个不参与构建存储系统本身的 SRE 编写的。它对写入系统的所有块的 1% 进行采样，并尝试在一分钟、一小时、一天、一周和一个月后从存储中取回它们。如果所有其他问题都失败并提醒我们在区块生命周期后期可能出现的任何潜在问题，这将提供全栈验证覆盖。<a id="ref-idm45637752177768"></a>

<!-- English original
<a id="ref-watching_the_watchers"></a>
-->

<a id="ref-watching_the_watchers"></a>

<!-- English original
### Watching the Watchers
-->

### 验证监控机制本身

<!-- English original
<a id="ref-idm45637752156104"></a>There’s nothing more comforting than an error graph that is literally a zero line, but how do you know that the verifier is even running? It might sound silly, but a verification system that never reports any errors looks a lot like a verifier system that isn’t working at all.
-->

<a id="ref-idm45637752156104"></a>没有什么比一个字面上是零线的错误图更令人欣慰的了，但是你怎么知道验证器甚至正在运行？这可能听起来很愚蠢，但从不报告任何错误的验证系统看起来很像一个根本无法工作的验证器系统。

<!-- English original
At steady state, the Index Scanner mentioned earlier doesn’t actually report any errors, because there aren’t any errors to report. At one point early in the development of the system the scanner actually stopped working, and it took us a few days to notice! Clearly this is a problem. Untested protections don’t protect anything.
-->

在稳定状态下，前面提到的索引扫描仪实际上并没有报告任何错误，因为没有任何错误需要报告。在系统开发的早期，扫描仪实际上停止了工作，我们花了几天时间才注意到！显然这是一个问题。未经测试的保护不会保护任何东西。

<!-- English original
You should use a verification stack in conjunction with disaster recovery training to ensure that durability issues are quickly detected, appropriate alerts fire, and failover mechanisms provide continual service to customers. In our production clusters, these tests involve nondestructive changes like shutting down storage nodes, failing databases, and black-holing traffic from entire clusters. In our staging clusters, this involves much more invasive tests like manually corrupting blocks on disk or forcing recovery of metadata from backup state on the storage nodes themselves. These tests not only demonstrate that the verification systems are working, but allow operators to train in the use of recovery mechanisms.<a id="ref-idm45637752150024"></a><a id="ref-idm45637752151656"></a>
-->

您应该将验证堆栈与灾难恢复培训结合使用，以确保快速检测到持久性问题，适当的告警触发，故障转移机制为客户提供持续的服务。在我们的生产集群中，这些测试涉及非破坏性更改，例如关闭存储节点、失败的数据库以及来自整个集群的黑洞流量。在我们的分级集群中，这涉及更多的侵入性测试，例如手动损坏磁盘上的块或强制从存储节点本身的备份状态中恢复元数据。这些测试不仅证明了验证系统正在工作，而且允许操作员在使用恢复机制方面进行培训。<a id="ref-idm45637752150024"></a><a id="ref-idm45637752151656"></a>

<!-- English original
<a id="ref-automation-two"></a>
-->

<a id="ref-automation-two"></a>

<!-- English original
## Automation
-->

## 自动化

<!-- English original
<em>You don’t have time to babysit</em>.
-->

<em>你没有时间保姆</em>。

<!-- English original
<a id="ref-ch17.html17"></a><a id="ref-ch17.html18"></a>One of the highest-leverage activities an SRE can engage in is investing in strong automation. It’s important not to automate <em>too</em> fast: after all, you need to understand the problem before attempting to solve it. But days or weeks of automation work can save many months of time down the track. Automation isn’t just an efficiency initiative, however; it has important implications for correctness and durability.
-->

<a id="ref-ch17.html17"></a><a id="ref-ch17.html18"></a>SRE 可以从事的最高杠杆活动之一是投资于强大的自动化。重要的是不要自动化 <em>太快</em>：毕竟，在尝试解决之前，您需要了解问题。但是几天或几周的自动化工作可以节省数月的时间。然而，自动化不仅仅是一项效率计划。它对正确性和持久性具有重要意义。

<!-- English original
<a id="ref-window_of_vulnerability"></a>
-->

<a id="ref-window_of_vulnerability"></a>

<!-- English original
### Window of Vulnerability
-->

### 数据易受损的时间窗口

<!-- English original
<a id="ref-idm45637752147000"></a><a id="ref-idm45637752145368"></a><a id="ref-idm45637752143800"></a><a id="ref-idm45637752139816"></a>As discussed previously, MTTR has a significant impact on durability because it defines the <em>window of vulnerability</em> within which subsequent failures might cause a catastrophic incident. There is a limit to how tight you can set pager thresholds, though, and to how many incidents an operator can respond to immediately. Automation is needed to achieve sufficiently low response times.
-->

<a id="ref-idm45637752147000"></a><a id="ref-idm45637752145368"></a><a id="ref-idm45637752143800"></a><a id="ref-idm45637752139816"></a>如前所述，MTTR 对数据持久性影响很大，因为它决定了<em>故障易损窗口</em>有多长。在这段时间内，接踵而来的故障可能酿成灾难。值班告警的阈值不能无限收紧，运维人员能立即响应的事件也有上限。想把响应时间降到足够短，就需要自动化。

<!-- English original
<a id="ref-idm45637752138248"></a>One illustrative example is to compare a traditional Redundant Array of Independent Disks (RAID) array to a distributed storage system that automatically re-replicates data to other nodes if a disk fails. In the case of a RAID array, it might take a few days for an operator to show up on-site and replace a specific disk, whereas in an automated system, this data might be re-replicated in a small number of hours. The same comparison applies to primary-backup database replication: smaller companies will often require an operator to manually trigger a database promotion if the primary fails, whereas in larger infrastructure footprints, automatic tooling is used to ensure that the availability and durability impact from a database failure is kept to a minimum.
-->

<a id="ref-idm45637752138248"></a>一个说明性的例子是将传统的独立磁盘冗余阵列（RAID）阵列与在磁盘发生故障时自动将数据重新复制到其他节点的分布式存储系统进行比较。对于 RAID 阵列，操作员可能需要几天时间才能在现场显示并更换特定磁盘，而在自动化系统中，这些数据可能会在少量小时内重新复制。同样的比较也适用于主备份数据库复制：如果主备份失败，较小的公司通常会要求操作员手动触发数据库升级，而在较大的基础架构足迹中，使用自动工具来确保将数据库故障的可用性和持久性影响降至最低。

<!-- English original
<a id="ref-operator_fatigue"></a>
-->

<a id="ref-operator_fatigue"></a>

<!-- English original
### Operator Fatigue
-->

### 操作员疲劳

<!-- English original
<a id="ref-idm45637752135448"></a><a id="ref-idm45637752132872"></a><a id="ref-idm45637752131768"></a>Operator fatigue is a real problem, and not just because your team will eventually all quit if they keep getting paged all day. Excessive alerting can cause <em>alert blindness</em> by which operators end up overlooking legitimate issues. We’ve observed situations in which an operator has been tempted just to pipe the Unix `yes` command into a command-line tool that asked hundreds of times whether various maintenance operations were authorized, which defeated the purpose of the checks to begin with.
-->

<a id="ref-idm45637752135448"></a><a id="ref-idm45637752132872"></a><a id="ref-idm45637752131768"></a>操作员疲劳是一个真正的问题，而不仅仅是因为如果你的团队整天都在寻呼，你的团队最终都会退出。过度告警可能会导致 <em>告警失明</em>，运营商最终忽略了合法问题。我们观察到操作员被诱惑只是将 Unix `yes` 命令管道输送到命令行工具中的情况，该工具询问数百次是否被授权进行各种维护操作，这违背了检查的目的。

<!-- English original
Rules and training can go only so far. Good automation is ultimately a necessary ingredient to allow operators to focus on high-leverage work and on critical interrupts rather than become bogged down in error-prone busy-work.
-->

规则和培训只能到目前为止。良好的自动化最终是使操作员能够专注于高杠杆工作和关键中断的必要因素，而不是陷入容易出错的繁忙工作中。

<!-- English original
As a system scales in size, the operational processes that accompany it also need to scale. It would be impossible for a team running many thousands of nodes to manually intervene any time there was a minor hardware issue or a configuration problem. Management of core systems at Dropbox are almost entirely automated by a system that supports plug-ins both for detecting problems within the fleet and for safely resolving them, with extensive logging for analysis of persistent issues.
-->

随着系统规模的扩展，随之而来的操作流程也需要扩展。一个运行数千个节点的团队不可能在有轻微的硬件问题或配置问题的任何时候手动干预。Dropbox 核心系统的管理几乎完全由一个支持插件的系统完全自动化，该系统支持检测车队中的问题并安全地解决问题，并通过广泛的日志记录来分析持续性问题。

<!-- English original
Systems that have the ability to automatically remediate alerts need to be implemented extremely carefully, given that they have the power to accidentally sabotage the infrastructure that they’re designed to protect. Automatic remediation systems at Dropbox are subject to the same isolation protections discussed earlier in this chapter, along with stringent rate limits to ensure that no runaway changes are performed before an operator can intervene and recover. It is also important to implement significant monitoring for any trends in production issues—it is very easy for a system such as this to hide issues by automatically fixing them, obscuring any emergent negative trends in hardware or software reliability.
-->

有能力自动修复告警的系统需要非常小心地实施，因为它们有能力意外破坏它们旨在保护的基础设施。Dropbox 的自动修复系统受到本章前面讨论的相同隔离保护以及严格的速率限制，以确保在操作员进行干预和恢复之前不会进行失控的更改。对生产问题中的任何趋势进行重要监控也很重要——例如，这样的系统很容易通过自动修复问题来隐藏问题，掩盖硬件或软件可靠性中的任何紧急负面趋势。

<!-- English original
<a id="ref-reliability"></a>
-->

<a id="ref-reliability"></a>

<!-- English original
### Reliability
-->

### 可靠性

<!-- English original
<a id="ref-idm45637752125336"></a>The primary motivation for automation is simply reliability; you are not as reliable as a shell script. You can test, audit, and run automation systems continuously in ways in which you can’t rely on an operator.
-->

<a id="ref-idm45637752125336"></a>自动化的主要动机是可靠性；你不像 shell 脚本可靠。您可以以您不能依赖操作员的方式连续测试、审计和运行自动化系统。

<!-- English original
One example of a critical automation system at Dropbox is the disk remediation workflow, shown in [Figure 17-5](#ref-automatic_disk-remediation_process), which is designed to safely manage disk failures without operator intervention.
-->

Dropbox 关键自动化系统的一个例子是磁盘修复工作流，如图所示[图 17-5](#ref-automatic_disk-remediation_process)，它旨在安全地管理磁盘故障而无需操作员干预。

<!-- English original
<a id="ref-automatic_disk-remediation_process"></a>
-->

<a id="ref-automatic_disk-remediation_process"></a>

<!-- English original
![Automatic disk-remediation process.](assets/ssre_1705.png)
-->

![自动磁盘修复过程。](assets/ssre_1705.png)

<!-- English original
<em>Figure 17-5. Automatic disk-remediation process</em>
-->

<em>图 17-5　自动磁盘修复过程</em>

<!-- English original
When a minor disk issue such as a corrupt block or a bad sector is detected, the data is recovered from other copies in the system and re-replicated elsewhere, and then the storage node is just allowed to continue running. Issues like this are sufficiently routine such that they don’t justify further action unless disk failure rates begin shifting over time. After a certain number of errors, however, the system determines that there are serious problems with the disk or filesystem, recovers and re-replicates data that was on the disk, and then reprovisions the disk with a new clean filesystem. If this cycle repeats multiple times, the disk is marked as bad, the data is recovered and re-replicated, and a ticket is filed for data center operators to physically replace the disk. Because the data is immediately re-replicated, the replacement of the physical disk can happen any time down the track, and usually happens in infrequent batches. After a disk is removed from the machine it is kept for a safe-keeping period before eventually being physically shredded on-site.
-->

当检测到诸如损坏的块或坏扇区之类的次要磁盘问题时，数据将从系统中的其他副本中恢复并在其他地方重新复制，然后存储节点就可以继续运行。像这样的问题是足够常规的，除非磁盘故障率开始随着时间的推移而改变，否则它们不会证明进一步的行动是合理的。但是，在一定数量的错误之后，系统会确定磁盘或文件系统存在严重问题，恢复并重新复制磁盘上的数据，然后使用新的干净文件系统重新配置磁盘。如果此循环重复多次，则磁盘被标记为坏，数据被恢复并重新复制，并为数据中心操作员提交了票证以物理替换磁盘。由于数据会立即重新复制，因此物理磁盘的更换可能会发生在轨道上的任何时间，并且通常以不频繁的批次发生。从机器上取下磁盘后，它会被保存一段安全期，然后最终在现场进行物理切碎。

<!-- English original
This entire process is completely automatic and involves no human intervention up until the disk is physically pulled from the machine. The process also maintains the invariant that no operator is ever allowed to touch a disk that holds critical production data. Disks stay in the system until all the data that they held has been reconstructed from other copies and re-replicated elsewhere. Investing in development of this automation system allows seamless operation of an enormous storage system with only a handful of engineers<a id="ref-idm45637752117384"></a><a id="ref-idm45637752116152"></a>.<a id="ref-idm45637752108952"></a>
-->

整个过程是完全自动的，直到磁盘从机器上物理拉出之前，才不需要人工干预。该过程还保持不允许任何操作员接触保存关键生产数据的磁盘的不变性。磁盘保留在系统中，直到它们保存的所有数据都从其他副本中重建并在其他地方重新复制。投资于该自动化系统的开发可以实现一个只有少数工程师的庞大存储系统的无缝操作<a id="ref-idm45637752117384"></a><a id="ref-idm45637752116152"></a>。<a id="ref-idm45637752108952"></a>

<!-- English original
<a id="ref-wrap-up"></a>
-->

<a id="ref-wrap-up"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
There was a lot of stuff proposed in this chapter, and not every company needs to go as far as geo-distributed replication or complete alert autoremediation. The important point to remember is that the issues that will bite you aren’t the disk failure or database outage you expect, but the <em>black swan</em> event that no one saw coming. Replication is only one part of the story and needs to be coupled with isolation, protection, recovery, and automation mechanisms. Designing systems with failure in mind means that you’ll be ahead of the game when the next unknown-unknown threatens to become the next unforeseen catastrophe.<a id="ref-idm45637752113112"></a><a id="ref-idm45637752104632"></a><a id="ref-idm45637752106360"></a>
-->

本章提出了很多东西，并不是每个公司都需要进行地理分布的复制或完全告警自动修复。要记住的重要一点是，会咬住你的问题不是你期望的磁盘故障或数据库中断，而是<em>黑天鹅</em>事件，没有人看到。复制只是故事的一部分，需要与隔离、保护、恢复和自动化机制相结合。考虑到失败的系统意味着当下一个未知未知的威胁将成为下一个不可预见的灾难时，您将领先于游戏。<a id="ref-idm45637752113112"></a><a id="ref-idm45637752104632"></a><a id="ref-idm45637752106360"></a>

<!-- English original
<a id="ref-idm45637752120184"></a>
-->

<a id="ref-idm45637752120184"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
James Cowling is a principal engineer at Dropbox and served as technical lead on the project to build and deploy the multi-exabyte geo-distributed storage system that stores Dropbox file data. James has also served as team lead for the Filesystem and Metadata storage teams. Before joining the industry, James received his PhD at MIT specializing in large-scale distributed transaction processing and consensus protocols.
-->

James Cowling 是 Dropbox 的首席工程师，并担任该项目的技术负责人，以构建和部署存储 Dropbox 文件数据的多 Exabyte 地理分布存储系统。James 还担任过文件系统和元数据存储团队的团队负责人。在加入行业之前，James 获得了 MIT 的博士学位，专门从事大规模分布式交易处理和共识协议。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch18fn01"></a><sup>[1](#ref-ch18fn01-marker)</sup> We were running MySQL 5.1 at the time; this is much less of a problem with versions 5.5 and above.
-->

<a id="ref-ch18fn01"></a><sup>[1](#ref-ch18fn01-marker)</sup> 当时我们正在运行 MySQL 5.1；对于 5.5 及以上版本，这不是一个问题。
