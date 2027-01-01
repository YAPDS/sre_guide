{
  "title": "第 24 章　不可变基础设施与 SRE",
  "heading": "第 24 章　不可变基础设施与 SRE",
  "weight": 32,
  "translationKey": "seeking-sre/24-immutable-infrastructure-and-sre",
  "source": "https://learning.oreilly.com/library/view/seeking-sre/9781491978856/ch24.html",
  "previous": "23-sre-antipatterns",
  "following": "25-scriptable-load-balancers"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 24. Immutable Infrastructure and SRE
-->

<!-- English original
<a id="ref-immutable_infrastructure_and_sre"></a>
-->

<a id="ref-immutable_infrastructure_and_sre"></a>

<!-- English original
<em>Jonah Horowitz, formerly Netflix and Stripe</em>
-->

<em>Jonah Horowitz，前身为 Netflix 和 Stripe</em>

<!-- English original
<a id="ref-ch24.html0"></a><a id="ref-ch24.html1"></a>Immutable infrastructure can significantly reduce the amount of toil required to maintain a large fleet of production servers. It does this by reducing the number of variables in the system and making it easier to swap pieces out because all instances of a service are identical.
-->

<a id="ref-ch24.html0"></a><a id="ref-ch24.html1"></a>不可变基础设施可以显着减少维护大量生产服务器所需的琐碎事务数量。它通过减少系统中的变量数量并更容易交换碎片来做到这一点，因为服务的所有实例都是相同的。

<!-- English original
<a id="ref-scalabilitycomma_reliabilitycomma_and_per"></a>
-->

<a id="ref-scalabilitycomma_reliabilitycomma_and_per"></a>

<!-- English original
## Scalability, Reliability, and Performance
-->

## 可扩展性、可靠性和性能

<!-- English original
SRE has perhaps become overloaded, but at its core, the definition boils down to a few things: driving scalability, reliability, and performance for web operations at scale. A challenging, but incredibly powerful, piece of that is through <em>immutable infrastructure</em>.
-->

SRE 可能已经超载，但其核心定义归结为一些因素：推动 Web 操作的可扩展性、可靠性和性能。一个具有挑战性但令人难以置信的功能是通过 <em>不可变基础设施</em>。

<!-- English original
<a id="ref-idm45637750491432"></a><a id="ref-idm45637750496472"></a>Immutable infrastructure is the practice of starting each build of a software component with a small base image and then installing your software onto that image. For every release, this image is rebuilt before being released to production. After it is released, the image is never changed or updated. It is only replaced with a new image. The process is called “immutable” because the released software is frozen and never changed, only replaced. The running instances are never updated via a tool like Puppet, Chef, or even Secure Shell (SSH) after they are launched (they might still have SSH running for debugging purposes).
-->

<a id="ref-idm45637750491432"></a><a id="ref-idm45637750496472"></a>不可变基础设施是一种以小的基础映像启动软件组件，然后将软件安装到该映像上的做法。对于每个版本，此图像在发布到生产之前都会重新构建。发布后，图像永远不会更改或更新。它只被一个新的图像所取代。这个过程被称为“不可变”，因为发布的软件被冻结，从未改变，只是更换。运行的实例永远不会通过 Puppet、Chef 甚至安全 shell (SSH) 之类的工具进行更新（它们可能仍会运行 SSH 以进行调试）。

<!-- English original
Immutable infrastructure delivers scalability and performance by allowing horizontal scaling of your infrastructure. One of the challenges of adding and removing nodes from a running cluster is making sure that every node has the correct and identical configuration. It is possible to manage a 10-node cluster when you log in and hand-configure each node, but it is toilsome and prone to error. It is silly to hand-administer 100 nodes, and with 1,000 nodes or more, it becomes literally impossible for one person if they have to spend more than 10 minutes per machine per week. In the face of such toil, organizations turn to a configuration management tool to handle large clusters of servers. Chef and Puppet are two of the more popular choices, but there are many more—including writing one from scratch (which I do not recommend).
-->

不可变基础设施允许横向扩展您的基础设施，从而提供可扩展性和性能。从正在运行的集群中添加和删除节点的挑战之一是确保每个节点具有正确且相同的配置。当您登录并手动配置每个节点时，可以管理 10 节点集群，但它很麻烦且容易出错。手动管理 100 个节点是愚蠢的，并且拥有 1,000 个或更多节点，如果一个人每周必须花费超过 10 分钟的时间，他们几乎不可能做到这一点。面对这样的琐碎事务，组织会转向配置管理工具来处理大型服务器集群。Chef 和 Puppet 是两种比较受欢迎的选择，但还有更多——包括从头开始写一种（我不推荐）。

<!-- English original
Configuration management systems like Chef and Puppet work well initially, but they ultimately fall short when the cluster size grows, particularly when you start needing to scale it dynamically. When each node must boot and run another tool—first, to install and afterward to configure your software—you end up wasting considerable time. If the nodes already have the software ready to go, they are constrained only by their boot time. With the movement to containers, the boot times become even faster.
-->

像 Chef 和 Puppet 这样的配置管理系统最初运行良好，但当集群规模增长时，它们最终会达不到要求，尤其是当您开始需要动态扩展时。当每个节点必须启动并运行另一个工具时——首先，安装和之后配置你的软件——你最终会浪费相当多的时间。如果节点已经准备好了软件，则它们仅受启动时间的约束。随着容器的移动，引导时间变得更快。

<!-- English original
If you can rapidly add nodes when you need capacity, this allows you to save resources, because you need only enough capacity online at any given time to support your current traffic load. Most websites serve significantly less traffic at 3 AM than at 7 PM. If you can expand capacity within minutes of seeing increased load, you can run with a smaller buffer, and you can be more confident in scaling down when your load is lower.
-->

如果您可以在需要容量时快速添加节点，这允许您节省资源，因为您在任何给定时间都需要足够的在线容量来支持您当前的流量负载。大多数网站在凌晨 3 点提供的流量明显少于晚上 7 点。如果您可以在看到负载增加的几分钟内扩展容量，则可以使用较小的缓冲区运行，并且您可以在负载较低时更有信心缩小规模。

<!-- English original
<a id="ref-failure_recovery"></a>
-->

<a id="ref-failure_recovery"></a>

<!-- English original
## Failure Recovery
-->

## 故障恢复

<!-- English original
<a id="ref-idm45637750474136"></a><a id="ref-idm45637750480360"></a>Another thing enabled by immutable infrastructure is the ability to recover quickly from failure. If the hardware underlying an individual node fails, you can rapidly start another node with the immutable image to replace it. This new node does not need additional configuration or software installation because it boots from the same image that every node in your cluster already uses. Also, this allows you to take advantage of tools like Netflix’s Chaos Monkey to induce failure into your system, ensuring your ability to handle that failure.
-->

<a id="ref-idm45637750474136"></a><a id="ref-idm45637750480360"></a>不可变基础设施支持的另一件事是能够从故障中快速恢复。如果单个节点下的硬件出现故障，您可以使用不可变映像快速启动另一个节点以替换它。这个新节点不需要额外的配置或软件安装，因为它是从集群中每个节点已经使用的相同映像引导的。此外，这使您可以利用 Netflix 的 Chaos Monkey 等工具来诱导您的系统出现故障，从而确保您处理故障的能力。

<!-- English original
<a id="ref-simpler_operations"></a>
-->

<a id="ref-simpler_operations"></a>

<!-- English original
## Simpler Operations
-->

## 更简单的操作

<!-- English original
<a id="ref-idm45637750487240"></a>Simplicity is a fundamental component of velocity. An advantage of an immutable system is that it makes changes simpler. Components are replaced instead of modified, so you no longer need to manage careful state transitions between an old state and a new state. That is regardless of whether you are rolling out a new release of the application that runs on your servers, a configuration change to your operating system, or an update to an underlying library. In any case, you run through the same process to release the change into production.
-->

<a id="ref-idm45637750487240"></a>简单是速度的基本组成部分。不可变系统的一个优点是它使更改更简单。替换组件而不是修改，因此您不再需要管理旧状态和新状态之间的仔细状态转换。无论您是推出在服务器上运行的应用程序的新版本、对操作系统的配置更改还是对底层库的更新，这无关。无论如何，您运行相同的过程以将更改发布到生产环境中。

<!-- English original
This simplicity is an important point to stress. Not needing to worry about modifying state in place increases the velocity and reliability of your deployments. When your infrastructure is managed traditionally, so much code is dedicated to checking the current state before a change and then making sure that a change influenced that state in the way you expected it would.
-->

这种简单性是强调的一个重要点。无需担心修改状态会提高部署的速度和可靠性。当您的基础设施传统上管理时，有很多代码专门用于在更改之前检查当前状态，然后确保更改以您预期的方式影响该状态。

<!-- English original
Consider a simple update of a DNS server in <em>/etc/resolv.conf</em>. Without immutable infrastructure, you must make sure that the line for the old DNS server is removed, and then make sure that the line for the new DNS server is inserted in the correct place. With immutable infrastructure, you just release a new build that points to the updated DNS server—a significantly simpler operation.
-->

考虑在 <em>/etc/resolv.conf</em> 中对 DNS 服务器进行简单的更新。如果没有不可变的基础架构，您必须确保删除旧 DNS 服务器的行，然后确保将新 DNS 服务器的行插入正确的位置。借助不可变的基础架构，您只需发布一个指向更新的 DNS 服务器的新版本——这是一个非常简单的操作。

<!-- English original
<a id="ref-faster_startup_times"></a>
-->

<a id="ref-faster_startup_times"></a>

<!-- English original
## Faster Startup Times
-->

## 更快的启动时间

<!-- English original
<a id="ref-idm45637750482264"></a>When I started working in tech, it took us about a day to get a new server into the rotation in the load balancer. With configuration management, I was able to get that down to less than an hour, but with immutable infrastructure, it is down to 5 minutes. There’s a trade-off. It takes longer to build a new image, but each image launches significantly faster. It mirrors a lot of other trade-offs we make; for example, we exchange compilation time with runtime using `gcc -O2`.<sup><a id="ref-ch27ftnref1-marker"></a>[1](#ref-ch27ftnref1)</sup>
-->

<a id="ref-idm45637750482264"></a>当我开始在 Tech 工作时，我们花了大约一天的时间才让一台新服务器进入负载均衡器的旋转中。通过配置管理，我能够将其缩短到不到一个小时，但使用不可变基础设施，它减少到 5 分钟。有一个权衡。构建新图像需要更长的时间，但每个图像的启动速度要快得多。它反映了我们做出的许多其他权衡；例如，我们使用 `gcc -O2` 与运行时交换编译时间。<sup><a id="ref-ch27ftnref1-marker"></a>[1](#ref-ch27ftnref1)</sup>

<!-- English original
Faster startup times allow us to scale our systems more efficiently. If your startup time is an hour, you need to anticipate the load that your system will be under at least an hour in advance and start scaling to anticipate that. If your startup time is only 5 minutes, you need to predict only 5 minutes into the future. As with all predictions, the shorter your time horizon, the more accurate you are likely to be. This gives you the ability to scale down confidently, too. If your traffic is trending downward and you expect it has peaked for the evening, you can confidently scale down your cluster, knowing that you can get capacity back online quickly if your predictions were incorrect.
-->

更快的启动时间使我们能够更有效地扩展我们的系统。如果您的启动时间是一个小时，您需要提前至少一个小时预测您的系统将承载的负载，并开始扩展以预测这一点。如果您的启动时间仅为 5 分钟，您只需预测未来 5 分钟。与所有预测一样，您的时间范围越短，您的准确性可能就越准确。这也使您能够自信地缩小规模。如果您的流量呈下降趋势，并且您预计晚上的流量已经达到顶峰，您可以自信地缩小集群，因为您知道如果您的预测不正确，您可以快速恢复在线容量。

<!-- English original
Faster startup time allows more real-time or immediate capacity management, but what it really gives us is added resilience to failure. The ability to replace nodes quickly means that when they die, either due to external events like a node going offline, or internal events like a Chaos exercise, we can promptly and automatically replace the node without manual intervention. Without immutable infrastructure, adding deliberate failure to your infrastructure can end in true chaos.
-->

更快的启动时间允许更多的实时或即时容量管理，但它真正给我们提供的是增加了对故障的弹性。快速替换节点的能力意味着当它们死亡时，无论是由于节点下线的外部事件，还是像混沌练习这样的内部事件，我们可以在没有人工干预的情况下立即自动替换节点。如果没有不可变基础设施，故意向基础设施的故障可能会以真正的混乱告终。

<!-- English original
<a id="ref-known_state"></a>
-->

<a id="ref-known_state"></a>

<!-- English original
## Known State
-->

## 已知状态

<!-- English original
<a id="ref-idm45637750476696"></a><a id="ref-idm45637750468184"></a>One of the biggest concerns of both SRE teams and security teams is unknown dark corners in their infrastructure. If a machine has been up long enough, you never really know its true state. Without immutable infrastructure, a machine can stay in production for years, receiving upgrades and patches and getting new software installed, and old software can be removed without a full reimage. You cannot know the full state of an instance like this.
-->

<a id="ref-idm45637750476696"></a><a id="ref-idm45637750468184"></a>SRE 团队和安全团队最大的担忧之一是其基础设施中未知的黑暗角落。如果一台机器的运行时间足够长，你永远不会真正知道它的真实状态。如果没有不可变基础设施，机器可以保持生产数年，接收升级和修补程序并安装新软件，而旧软件可以在没有完全重新映像的情况下删除。您无法知道这样的实例的完整状态。

<!-- English original
This is scary from a security perspective because you do not know whether the machine was compromised long ago and has a persistent piece of malware on it. It is also scary from an SRE perspective because you do not know whether there’s a latent bug lurking on the system. Maybe one of your libraries was not upgraded, or one of your patches was not installed. Maybe another engineer at your company manually installed a package or an individual binary. With immutable infrastructure, you never have an instance running for more than a few weeks, optimally less than a few days.
-->

从安全角度来看，这很可怕，因为您不知道这台机器是否很久以前就遭到了破坏，并且上面有一个持久的恶意软件。从 SRE 的角度来看，这也很可怕，因为您不知道系统上是否存在潜在的错误。也许您的库之一没有升级，或者您的补丁之一没有安装。也许贵公司的另一位工程师手动安装了一个软件包或一个单独的二进制文件。借助不可变的基础架构，您的实例运行时间不会超过几周，最少少于几天。

<!-- English original
Like everything in complex systems, configuration management itself is not perfect. It sometimes fails, so even with the best-maintained infrastructure, you end up with a few systems that didn’t receive the latest updates. This could be because the agent on the box crashed in a bad state or because there was a network problem, but regardless of the reason, it does not deliver on the promise that all systems are configured in the way you expect.
-->

就像复杂系统中的所有内容一样，配置管理本身并不完美。它有时会失败，因此即使使用维护最完善的基础设施，您最终还是会得到一些没有收到最新更新的系统。这可能是因为盒子上的代理在不良状态下崩溃了，或者因为存在网络问题，但无论出于何种原因，它都无法兑现所有系统都按照您期望的方式配置的承诺。

<!-- English original
With immutable infrastructure, you can be sure that machines booted from the image, and that the configuration is correct and up to date, because there’s only one configuration for the entire life cycle of the instance. If an instance is misbehaving for any reason, you can just shut it down and replace it with a new instance.
-->

使用不可变的基础架构，您可以确保从映像启动的机器，并且配置是正确和最新的，因为实例的整个生命周期只有一种配置。如果某个实例因任何原因行为不端，您可以将其关闭并用新实例替换它。

<!-- English original
<a id="ref-continuous_integrationsoliduscontinuous_d"></a>
-->

<a id="ref-continuous_integrationsoliduscontinuous_d"></a>

<!-- English original
## Continuous Integration/Continuous Deployment with Confidence
-->

## 充满信心的持续集成/持续部署

<!-- English original
<a id="ref-idm45637750454472"></a><a id="ref-idm45637750460536"></a><a id="ref-idm45637750458440"></a>In a traditional infrastructure, your software is installed on Dev, then Test, then maybe Staging, and then Prod. In each case, the software can be deployed slightly differently, particularly if the servers are reused between installations. The cruft and differences between servers compound over time. You cannot trust that a change that works in Test or Staging will perform the same way when it gets into Production. When you move to immutable infrastructure, this risk is significantly reduced. The image used is exactly the same for each environment, and you never hear a developer saying, “It worked fine in Test!”
-->

<a id="ref-idm45637750454472"></a><a id="ref-idm45637750460536"></a><a id="ref-idm45637750458440"></a>在传统的基础设施中，您的软件安装在开发人员上，然后进行测试，然后可能是暂存，然后是 Prod。在每种情况下，软件的部署方式都可能略有不同，特别是在服务器之间重复使用服务器时。随着时间的推移，服务器之间的混乱和差异会复合。您不能相信在测试或分期中工作的更改在投入生产时会以相同的方式执行。当您迁移到不可变基础设施时，这种风险会显着降低。每个环境使用的图像完全相同，您永远不会听到开发人员说“它在测试中工作正常！”

<!-- English original
<a id="ref-idm45637750456872"></a>The best way of deploying immutable infrastructure is to use a blue/green deployment. The way this works is that if you have a cluster of 200 instances delivering a service, which we’ll label blue, you spin up 200 instances of the new release image, which we’ll label green. When the 200 new instances are up and serving traffic, you stop the traffic to the old instances. After a waiting period to determine that they’re healthy, perhaps an hour, you terminate the old instances. This process allows for very smooth rollouts and rollbacks. If there’s an increase in errors with the new release, you just move the traffic back to the old release.
-->

<a id="ref-idm45637750456872"></a>部署不可变基础设施的最佳方法是使用蓝/绿部署。这样做的方式是，如果您有一个由 200 个实例提供的服务（我们将标记为 Blue）的集群，您将生成 200 个新版本图像的实例，我们将其标记为绿色。当 200 个新实例启动并提供服务时，您将停止流量到旧实例。在等待时间确定它们健康（可能一个小时）后，您会终止旧实例。此过程允许非常顺畅的展开和回滚。如果新版本的错误增加，您只需将流量移回旧版本即可。

<!-- English original
<a id="ref-security"></a>
-->

<a id="ref-security"></a>

<!-- English original
## Security
-->

## 安全

<!-- English original
<a id="ref-idm45637750443704"></a><a id="ref-idm45637750442264"></a>Immutable infrastructure has advantages when it comes to security as well. Because each instance is built from scratch every time, you have a far lower risk of cruft accumulating on a node. This means that programs installed for temporarily troubleshooting an issue or old libraries that aren’t in use anymore won’t increase your attack surface.
-->

<a id="ref-idm45637750443704"></a><a id="ref-idm45637750442264"></a>不可变基础设施在安全方面也具有优势。因为每个实例都是从头开始构建的，因此您在节点上积累的 cruft 的风险要低得多。这意味着为暂时排除问题或不再使用的旧库而安装的程序不会增加您的攻击面。

<!-- English original
If an attacker gains control of a node, they have a limited window where they can utilize the node before it is replaced, so they cannot install long-running exploits.
-->

如果攻击者获得了对节点的控制权，他们有一个有限的窗口，他们可以在节点之前利用该节点，因此他们无法安装长期运行的漏洞利用。

<!-- English original
When rolling out a security patch, you can use the same release process as for application code changes. This minimizes risk because a well-exercised and understood process is less likely to fail.
-->

推出安全补丁时，您可以使用与应用程序代码更改相同的发布流程。这最大限度地减少了风险，因为一个很好的锻炼和理解的过程不太可能失败。

<!-- English original
One of the more painful types of security updates is kernel patches. In a traditional infrastructure, they are risky because you must reboot each server and hope that the server comes back online. This can fail for any number of reasons. You can have a configuration problem that went unnoticed until you attempted the upgrade, you can also find latent hardware problems that you did not know were there. With immutable infrastructure, you build new server images with the kernel patch already applied and then push that through your normal release pipeline. It is safer, it is faster, and it does not require the manual tending (or painful scripting) of your servers as they reboot.
-->

更痛苦的安全更新类型之一是内核补丁。在传统的基础设施中，它们是有风险的，因为您必须重新启动每台服务器并希望服务器重新联机。这可能因任何原因而失败。在您尝试升级之前，您可能会遇到一个配置问题，但您还可以发现您不知道存在的潜在硬件问题。使用不可变的基础架构，您可以在已经应用内核补丁的情况下构建新的服务器映像，然后将其推送到您的正常发布管道中。它更安全，速度更快，并且不需要在服务器重新启动时手动调理（或痛苦的脚本编写）。

<!-- English original
<a id="ref-multiregion_operations"></a>
-->

<a id="ref-multiregion_operations"></a>

<!-- English original
## Multiregion Operations
-->

## 多区域运营

<!-- English original
<a id="ref-idm45637750439480"></a><a id="ref-idm45637750449704"></a>Immutable infrastructure simplifies multiregion operations. Instead of having to propagate a different configuration management stack to all of your regions and keep them synchronized, you can deploy a single image to all of your regions. Deploying configuration management to multiple regions can be challenging to manage on its own. Each configuration management master node must maintain synchronization with the master nodes in other regions, which is an additional level of complexity. This is still true if you deploy a masterless configuration management tool because you still need to copy and keep some management artifact like a <em>.tar</em> file synchronized.
-->

<a id="ref-idm45637750439480"></a><a id="ref-idm45637750449704"></a>不可变基础设施简化了多区域操作。不必将不同的配置管理堆栈传播到所有区域并保持同步，您可以将单个映像部署到所有区域。将配置管理部署到多个区域可能很难自行管理。每个配置管理主节点必须与其他区域的主节点保持同步，这是一个额外的复杂程度。如果您部署无主配置管理工具，这仍然是正确的，因为您仍然需要复制并保持一些管理工件，例如 <em>.tar</em> 文件同步。

<!-- English original
When using immutable infrastructure, you need to add only a step to your deployment pipeline that copies your new image out to each region before launching servers based on that image. With blue/green deployment, you can have confidence that your deployment succeeded in one region before you roll it to additional regions. If your architecture requires that you run the same exact version in all regions at all times, you can accomplish that, too, by synchronizing the blue/green flips.
-->

使用不可变基础架构时，您只需在部署管道中添加一个步骤，在基于该映像启动服务器之前将新映像复制到每个区域。通过蓝/绿部署，您可以确信您的部署在将其推送到其他区域之前在一个区域中成功。如果您的架构要求始终在所有区域中运行相同的版本，您也可以通过同步蓝色/绿色翻转来实现这一点。

<!-- English original
<a id="ref-release_engineering"></a>
-->

<a id="ref-release_engineering"></a>

<!-- English original
## Release Engineering
-->

## 发布工程

<!-- English original
<a id="ref-idm45637750432312"></a><a id="ref-idm45637750427592"></a><a id="ref-idm45637750430296"></a>Configuration management tools are scary to developers and organizations because of how powerful they are. One misconfiguration and you can disable your entire infrastructure. Because of this, many companies do not trust their developers to roll out changes to their configuration management without review by an operations team. Every configuration management software also uses its own domain-specific language, which developers are not as familiar with as their primary language. It is an additional burden on these developers to ask them to learn and use this language, and they’ll never be fully fluent in it because they don’t use it often.
-->

<a id="ref-idm45637750432312"></a><a id="ref-idm45637750427592"></a><a id="ref-idm45637750430296"></a>配置管理工具对开发人员和组织来说是可怕的，因为它们功能强大。一种配置错误，您可以禁用整个基础设施。正因为如此，许多公司不相信他们的开发人员会在没有运营团队审查的情况下推出对配置管理的更改。每个配置管理软件还使用自己的特定领域语言，开发人员不像他们的主要语言那样熟悉。要求他们学习和使用这种语言对这些开发人员来说是一个额外的负担，他们永远不会完全流利，因为他们不经常使用它。

<!-- English original
With immutable infrastructure, you remove these concerns. You never alter the state of any running instance. This significantly reduces the risk to your infrastructure of a bad change, even more so because all changes will affect only one type of instance, and with blue/green deployments, changes are trivial to roll back in the event of a problem.
-->

使用不可变的基础架构，您可以消除这些问题。您永远不会更改任何正在运行的实例的状态。这大大降低了基础架构的不良变化的风险，因为所有更改只会影响一种类型的实例，并且在蓝/绿部署中，在出现问题时，更改是微不足道的。

<!-- English original
With these changes, you can enable developers to deploy code and configuration changes to production with confidence that you can trivially repair any damage caused by an unforeseen bug.
-->

通过这些更改，您可以让开发人员放心地将代码和配置更改部署到生产中，以确保您可以轻松修复因不可预见的错误而造成的任何损坏。

<!-- English original
<a id="ref-building_the_base_image"></a>
-->

<a id="ref-building_the_base_image"></a>

<!-- English original
## Building the Base Image
-->

## 构建基础镜像

<!-- English original
<a id="ref-idm45637750420536"></a><a id="ref-idm45637750419368"></a>The first step to implementing immutable infrastructure is to create a good base image. This image is then used for every running instance in your infrastructure. If you run a small shop, you might do this by using a default release image from an upstream Linux distribution and then installing the latest security updates. That would be the easiest option.
-->

<a id="ref-idm45637750420536"></a><a id="ref-idm45637750419368"></a>实现不可变基础设施的第一步是创建良好的基础映像。然后将此映像用于基础设施中的每个正在运行的实例。如果您经营一家小商店，您可能会使用上游 Linux 发行版中的默认版本映像，然后安装最新的安全更新。这将是最简单的选择。

<!-- English original
If you have a team with a little more bandwidth, you can optimize the base image by doing some of the following:
-->

如果您有一个团队带宽较多，您可以通过执行以下一些操作来优化基本映像：

<!-- English original
- Removing packages that you know you do not need in your production environment
- Hardening the image by changing the security settings
- Tuning the network stack
- Installing common libraries and internal packages that are used throughout your infrastructure
-->

- 删除您知道在生产环境中不需要的软件包
- 通过更改安全设置来强化图像
- 调整网络堆栈
- 安装在整个基础架构中使用的通用库和内部软件包

<!-- English original
Taken to the extreme, the base image can be entirely built from signed source code using a dedicated build and release pipeline that is immutable as well. Building an image in this way produces a bit-for-bit reproducible image that you can trust and verify. This exceeds the requirements of most organizations, though.
-->

到了极端，基本映像可以完全从签名的源代码中使用，也可以使用专用的构建和发布管道，该管道也是不可变的。以这种方式构建图像会产生您可以信任和验证的位对位可重现图像。不过，这超出了大多数组织的要求。

<!-- English original
After you have an image you are happy with, you use that image to build all other images that you release to production. The cadence for rebuilding this image is up to you, but I recommend doing it weekly, and having an exception process so that you can build and deploy this image immediately after a security vulnerability affecting your systems is discovered.
-->

拥有您满意的图像后，您可以使用该图像来构建您发布到生产中的所有其他图像。重建此映像的节奏取决于您，但我建议您每周进行一次，并有一个异常过程，以便您可以在发现影响系统的安全漏洞后立即构建和部署此映像。

<!-- English original
For releasing your new image, you should find a few applications in your organization that are less critical and have more capable operations teams to <em>canary</em> each release before you roll it to your mission-critical applications. A canary is a small subset of your systems that you can deploy new code on to see whether there are issues that were not caught by your automated testing. In this way, you have both a canary and a release version available at any given time.
-->

为了发布您的新镜像，您应该在您的组织中找到一些不太重要的应用程序，并且在您将其发布到关键任务应用程序之前有更有能力的运营团队来 <em>Canary</em> 发布。金丝雀是您系统的一小部分，您可以在其上部署新代码以查看是否存在自动化测试未发现的问题。通过这种方式，您可以在任何给定时间同时使用 Canary 和 Release 版本。

<!-- English original
You can configure the base image by using a configuration management tool or even just a shell script. This is completely different than running a configuration management tool in production because you are using it only as part of the deployment pipeline, and not on your running infrastructure. Optimally, you should need to run the tool only once, bringing the upstream image into compliance with your desired configuration before the image is frozen. The team that is responsible for building and maintaining the base image should take input and collaborate with the developers who will build applications that run on the base image. The developers in your company will never need to care or even know about the configuration management tools you use to build your base image.
-->

您可以使用配置管理工具甚至仅使用 shell 脚本来配置基本映像。这与在生产中运行配置管理工具完全不同，因为您仅将其用作部署管道的一部分，而不是在运行的基础设施上。最佳地，您应该只需要运行一次该工具，在图像被冻结之前使上游映像符合您想要的配置。负责构建和维护基本映像的团队应接受输入并与将构建在基本映像上运行的应用程序的开发人员协作。贵公司的开发人员永远不需要关心甚至了解用于构建基本映像的配置管理工具。

<!-- English original
<a id="ref-deploying_applications"></a>
-->

<a id="ref-deploying_applications"></a>

<!-- English original
## Deploying Applications
-->

## 部署应用程序

<!-- English original
<a id="ref-idm45637750412632"></a><a id="ref-idm45637750415944"></a>When each developer is ready to deploy, each application should go through an automated multistep deployment process. First, you should compile and package the code using either the packaging system for your operating system (OS) or a language-specific packaging system. After that is complete, the package, along with its dependencies, can be installed on the base image. HashiCorp has an open source tool for this called Packer. Netflix also released an open source tool called Aminator. If you are running a container infrastructure, there are many tools to build <a id="ref-idm45637750414728"></a>Docker images. Docker images still need to run on a base OS. You should launch this base OS from an immutable system image. The Docker images should be pulled at runtime with the version managed by your container orchestration tools. When you deploy this way, you’ll have immutable Docker images running on immutable system images.
-->

<a id="ref-idm45637750412632"></a><a id="ref-idm45637750415944"></a>当每个开发人员准备好部署时，每个应用程序都应该经历一个自动化的多步骤部署过程。首先，您应该使用操作系统 (OS) 的打包系统或特定语言的打包系统来编译和打包代码。完成后，可以将软件包及其依赖项安装在基本映像上。HashiCorp 有一个开源工具，用于此称为 Packer。Netflix 还发布了一个名为 Aminator 的开源工具。如果您正在运行容器基础设施，有许多工具可以构建 <a id="ref-idm45637750414728"></a>Docker 映像。Docker 镜像仍然需要在基本操作系统上运行。您应该从不可变的系统映像启动此基础操作系统。Docker 镜像应在运行时使用由您的容器编排工具管理的版本来提取。以这种方式部署时，您将在不可变的系统映像上运行不可变的 Docker 映像。

<!-- English original
When the image or Docker container is ready, you need to test it before deployment. Initially, you will want to launch it in a development or integration environment. After it passes your tests, run it in your Test or Staging environments before launching a canary instance taking production traffic. Finally, you can either launch a new autoscaling group or Docker cluster with the new image or grow the canary cluster into the target of your next blue/green deployment.
-->

当映像或 Docker 容器准备就绪时，您需要在部署之前对其进行测试。最初，您需要在开发或集成环境中启动它。在通过测试后，在测试或暂存环境中运行它，然后启动 Canary 实例获取生产流量。最后，您可以使用新映像启动新的自动缩放组或 Docker 集群，也可以将 Canary 集群扩展到下一个 Blue/Green 部署的目标中。

<!-- English original
The idea is for the SRE team to enable any developer to deploy a new version of a service safely and quickly.
-->

这个想法是让 SRE 团队能够安全、快速地部署新版本的服务。

<!-- English original
<a id="ref-disadvantages"></a>
-->

<a id="ref-disadvantages"></a>

<!-- English original
## Disadvantages
-->

## 缺点

<!-- English original
<a id="ref-idm45637750407976"></a>So far, this chapter has covered the advantages and techniques for deploying immutable infrastructure, but there are cases when it is not a good fit. It can be hard, if not impossible, to use immutable infrastructure on your persistent data layer. Some databases like Cassandra are designed to work in an immutable environment. <a id="ref-idm45637750404152"></a><a id="ref-idm45637750406344"></a>It requires that you use a rolling release, in which you replace one node at a time instead of a blue/green release. Other databases are hard to use in an immutable way without significant modification. Depending on the application, it might be easier to run immutable on nodes outside the data layer, and a more traditional configuration-managed infrastructure for the data layer.
-->

<a id="ref-idm45637750407976"></a>到目前为止，本章已经介绍了部署不可变基础设施的优势和技术，但在某些情况下它不适合。在持久数据层上使用不可变基础设施可能会很困难（如果不是不可能的话）。像 Cassandra 这样的一些数据库旨在在不可变的环境中工作。<a id="ref-idm45637750404152"></a><a id="ref-idm45637750406344"></a>它要求您使用滚动版本，在该版本中一次替换一个节点，而不是蓝/绿版本。其他数据库很难以不可变的方式使用，而无需进行重大修改。根据应用程序的不同，在数据层之外的节点上运行不可变，以及用于数据层的更传统的配置管理基础设施可能更容易。

<!-- English original
Immutable infrastructure can also increase the iteration latency. Building a new image, even if it’s just a Docker image, takes much longer than just copying a few files of code to a development instance. This iteration latency can decrease developer productivity, chiefly when your code base can be run on only a server and can’t be developed locally on the developer’s workstation. One way to mitigate this is to facilitate synchronizing code from the developer workstation to a temporary dev server before the code is packaged and shipped to a Test or Staging environment. This approach balances the need for developer productivity with the advantages of immutable infrastructure.<a id="ref-idm45637750405208"></a><a id="ref-idm45637750393704"></a>
-->

不可变基础设施还可以增加迭代延迟。构建一个新的镜像，即使它只是一个 Docker 镜像，要比将一些代码文件复制到开发实例要花费的时间要长得多。这种迭代延迟可能会降低开发人员的工作效率，主要是当您的代码库只能在服务器上运行并且无法在开发人员的工作站上本地开发时。缓解这种情况的一种方法是在代码被打包并运送到测试或暂存环境之前，便于将开发人员工作站与临时开发服务器同步代码。这种方法平衡了对开发人员生产力的需求与不可变基础设施的优势。<a id="ref-idm45637750405208"></a><a id="ref-idm45637750393704"></a>

<!-- English original
<a id="ref-conclusion-id00007"></a>
-->

<a id="ref-conclusion-id00007"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
When adopted, immutable infrastructure reduces toil, allowing your developers to focus on product features; your SRE team can increase developer productivity and reduce time to deploy new code, leading to happier, more productive developers while simultaneously leading to a safer and more reliable infrastructure.
-->

采用时，不可变基础设施可减少琐碎事务，使您的开发人员能够专注于产品功能；您的 SRE 团队可以提高开发人员的工作效率并缩短部署新代码的时间，从而为更快乐、更高效的开发人员提供更安全、更可靠的基础设施。

<!-- English original
<a id="ref-idm45637750391656"></a>
-->

<a id="ref-idm45637750391656"></a>

<!-- English original
## Contributor Bio
-->

## 贡献者经历

<!-- English original
Jonah Horowitz is a senior site reliability engineer with 18 years’ experience building and scaling production applications. He’s worked at several startups and large companies including Quantcast, Netflix, and Stripe.
-->

Jonah Horowitz 是一名资深 SRE 工程师，拥有 18 年的生产应用和扩展生产应用经验。他曾在多家初创公司和大公司工作，包括 Quantcast、Netflix 和 Stripe。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch27ftnref1"></a><sup>[1](#ref-ch27ftnref1-marker)</sup> The `-O2` flag in `gcc` <em>increases both compilation time and the performance of the generated code</em> ([<em>https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html</em>](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)).
-->

<a id="ref-ch27ftnref1"></a><sup>[1](#ref-ch27ftnref1-marker)</sup> 那个`-O2`标记在`gcc` <em>增加编译时间和生成代码的性能</em> ([<em>https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html</em>](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)).
