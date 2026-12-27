{
  "title": "第 20 章　SRE 如何支持 AI",
  "heading": "第 20 章　SRE 如何支持 AI",
  "weight": 33,
  "translationKey": "sre-2e/20-how-sre-supports-ai",
  "original": false,
  "math": false,
  "previous": "19-sre-at-the-tipping-point",
  "following": "21-how-ai-supports-sre"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。 [参与人工审校](https://github.com/YAPDS/sre_guide/issues/33)

<!-- English original
# Chapter 20. How SRE Supports AI
-->


<!-- English original
<a id="ref-ch20"></a>
-->

<a id="ref-ch20"></a>

<!-- English original
*By Dan Dennison, Isaac Albarrán Muñoz, John Lunney, and Rita Lu<br> with Garrett Holthaus*
-->

*作者：Dan Dennison、Isaac Albarrán Muñoz、John Lunney、Rita Lu<br>协作者：Garrett Holthaus*

<!-- English original
This chapter is one of two in this book that discuss the intersection of AI and Site Reliability Engineering. Here, we focus on the application of the various aspects of the SRE discipline to the operation of AI services. [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21) concentrates on the application of AI to the SRE discipline.
-->

此章是本书中讨论 AI 和站点可靠性工程的交汇点的两篇之一。在此，我们着重将 SRE 学科的各个方面应用于 AI 服务的运作。[第 21 章](21-how-ai-supports-sre.md#ref-ch21)集中研究了 AI 对 SRE 纪律的适用。

<!-- English original
Artificial intelligence <a id="ref-id2724"></a>is the overarching field dedicated to creating machines capable of human-like reasoning and problem solving, encompassing everything from simple expert systems to autonomous agents that use large language models (LLMs) as reasoning engines. While machine learning<a id="ref-id2725"></a> (ML) is a specific subset of AI that allows systems to learn from data patterns without explicit programming—powering tasks such as image recognition and fraud detection—the two fields often overlap. This is most evident in technologies like<a id="ref-id2727"></a><a id="ref-id2728"></a> LLMs, which use deep learning (an ML technique) to achieve the sophisticated AI capability of understanding and generating human-like language, effectively blurring the lines between data-driven learning and broader intelligent behavior.
-->

人工智能<a id="ref-id2724"></a>是专用于创造能够像人一样推理和解决问题的机器的统称领域，包括从简单的专家系统到使用大语言模型（大语言模型）作为推理引擎的自主智能体等一切。虽然机器学习 <a id="ref-id2725"></a> （ML）是 AI 的一个特定子集，它允许系统在没有明确编程的情况下学习数据模式——赋予图像识别和欺诈检测等任务——这两个字段往往重叠。这在诸如<a id="ref-id2727"></a><a id="ref-id2728"></a>大语言模型等技术中最为明显，这些技术使用深层学习（一种 ML 技术）来实现精密的 AI 理解和生成人样语言的能力，有效地模糊了数据驱动的学习与更广泛的智能行为之间的界限。

<!-- English original
The wide proliferation of artificial intelligence and machine learning applications has not left the discipline of <a id="ref-ml_sre_erlsup"></a><a id="ref-ai_sre_erlsup"></a>SRE untouched. In fact, the first Google SRE team supporting ML applications was founded in 2009 to support the <a id="ref-id2729"></a>Smart Ad Selection System,<sup><a id="ref-id2730-marker"></a>[1](#ref-id2730)</sup> which had been created five years earlier to supply the Google Search ads auction with fresh predicted click-through rate data by training on log data. Since the formation of that first SRE team, the number of applications, use cases, systems developed, and SRE teams founded in support of AI and ML systems has expanded rapidly.
-->

人工智能和机器学习应用的广泛传播并没有使<a id="ref-ml_sre_erlsup"></a><a id="ref-ai_sre_erlsup"></a>SRE 的学科不受影响。事实上，第一个支持 ML 应用程序的 GoogleSRE 团队成立于 2009 年，以支持<a id="ref-id2729"></a>智能广告选择系统，<sup><a id="ref-id2730-marker"></a>[1](#ref-id2730)</sup>该系统是五年前创建的，通过日志数据培训，为 Google 搜索广告拍卖提供新的预测点击率数据。自那支 SRE 团队组建以来，为支持 AI 和 ML 系统而成立的应用，使用案例，系统开发，以及 SRE 团队的数量迅速扩大。

<!-- English original
Today, Google SRE supports both AI and underlying ML systems of all sorts, with differing engagement models. Some infrastructure teams specialize in distinct areas, including a significant focus on the LLM serving and agent stack, experiment infrastructure, and storage. Other teams are more consumer-focused in nature, while still others are more enterprise-focused.
-->

今天，GoogleSRE 支持 AI 和基础 ML 两种系统，具有不同的接触模式。一些基础设施团队专门从事不同的领域，包括相当注重大语言模型服务堆栈和智能体堆栈，实验基础设施和存储。其他团队在性质上更注重消费者，而其他团队则更注重企业。

<!-- English original
Teams that are focused primarily on supporting researcher workflows have adopted a hybrid SRE engagement model, aligning with the enterprise segment’s focus on long-term partnerships while embracing a consumer-style “mitigate first, communicate second” viewpoint to maintain the high <a id="ref-id2731"></a><a id="ref-id2732"></a>velocity the business requires.
-->

以支持研究人员工作流程为主要重点的团队采用了混合 SRE 协作模式，与企业部分对长期伙伴关系的关注保持一致，同时采用消费者式的“先行先行，后行”观点，以保持企业所需的高速度<a id="ref-id2731"></a><a id="ref-id2732"></a>。

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Core ML Concepts
-->

## 机器学习的核心概念

<!-- English original
Let’s start with a<a id="ref-ml_term"></a> few definitions, before we dive into the architecture and operational mechanics of delivering AI. This will ensure you have a clear reference point as we explore the stack. The following core ML-specific concepts are discussed in this chapter:
-->

让我们先从<a id="ref-ml_term"></a>几个定义开始，然后潜入交付 AI 的架构和运作力学。这将确保我们在探索堆栈时有一个明确的参考点。本章讨论以下核心 ML-具体概念：

<!-- English original
**Training (model creation)**
-->

**培训（模式创建）**

<!-- English original
The computationally <a id="ref-id2733"></a>intensive process of feeding vast amounts of prepared data into an algorithm. During this phase, the system learns patterns and adjusts its internal parameters (weights and biases) until it can accurately execute its intended task. To prevent a model from degrading over time, this process is frequently transformed into an automated, recurring production pipeline, often referred to as continuous training<a id="ref-id2734"></a> (CT).
-->

计算 <a id="ref-id2733"></a> 将大量已准备好的数据输入算法的密集过程。在这一阶段，系统学习规律，调整内部参数（加权和偏差），直至能准确执行预定任务。为防止模型随着时间的推移而退化，这一过程经常被转化为自动化的，反复出现的生产管道，常被称为连续培训<a id="ref-id2734"></a>（CT）。

<!-- English original
**Inference (model serving)**
-->

**推论（模型服务）**

<!-- English original
The phase in which a trained <a id="ref-id2735"></a>model is deployed to an environment where it can receive new, unseen input data and produce a prediction, classification, or generated response.
-->

训练有素的<a id="ref-id2735"></a>模型部署到一个环境的阶段，它可以接收新的，看不见的输入数据，并产生预测，分类或生成响应。

<!-- English original
**Model quality and performance**
-->

**模型质量和业绩**

<!-- English original
The measure of a <a id="ref-id2736"></a><a id="ref-id2737"></a>model’s effectiveness and reliability in performing its intended task. This encompasses its predictive accuracy, precision, and recall, as well as its adherence to fairness and safety constraints.
-->

<a id="ref-id2736"></a> <a id="ref-id2737"></a> 模型在履行其预定任务时的有效性和可靠性的衡量。这包括预测准确性、准确性和召回性，以及坚持公平和安全限制。

<!-- English original
**Online machine learning**
-->

**在线 机器学习**

<!-- English original
A paradigm where a system <a id="ref-id2738"></a>continuously updates its model using a stream of live data, allowing it to adapt to changing patterns in near real time. This is in contrast to models that are trained offline on a static dataset and then served, such as many LLMs.
-->

一个系统<a id="ref-id2738"></a>利用流的活数据不断更新其模型的范式，使其能在近实时内适应变化的规律。这与在静态数据集上接受离线训练，然后服务，如许多大语言模型的模型形成对比。

<!-- English original
**Tokens and context windows**
-->

**键和上下文窗口**

<!-- English original
In generative AI, a token <a id="ref-id2739"></a><a id="ref-id2740"></a>is the fundamental unit of data processed by the model. While often representing text (such as a word or subword), tokens can also represent discrete elements of images, audio, or video in multimodal models. The context window is the maximum number of tokens a model can process in a single request. This window is a composite: it typically contains the system prompt (the preamble and configuration that dictate the model’s behavior), the user’s current input, and the accumulated history of previous<a id="ref-id2741"></a> inputs and generated outputs from the ongoing session.
-->

在基因 AI 中，一个符号<a id="ref-id2739"></a><a id="ref-id2740"></a>是模型处理的数据的基本单位。符号虽然经常代表文字（如一个词或子词），但也能够代表多式联运模型中图像、音频或视频的离散要素。上下文窗口是模型在单个请求中可以处理的最大符号数量。这个窗口是一个复合体：它通常包含系统提示（决定模型行为的序言和配置），用户当前输入，以及之前<a id="ref-id2741"></a>输入的累积历史和正在进行的会话产生的产出。

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
## Delivering AI and ML Systems
-->

## 交付 AI 与机器学习系统

<!-- English original
AI systems, like <a id="ref-aisys_arch"></a><a id="ref-mlsysarch"></a><a id="ref-archi_aiml"></a>traditional systems, are structured in layers. An example reference architecture starts with specialized hardware, like GPUs or other accelerators such as TPUs and Trainiums, and is supported by high-performance networking and storage. Above this, a cluster management layer (e.g., Kubernetes or other proprietary cluster and job management systems) orchestrates these resources, handling complex scheduling needs such as topology awareness and gang scheduling—critical elements for large-scale training and inference.<sup><a id="ref-id2742-marker"></a>[2](#ref-id2742)</sup> The ML frameworks and systems layer manages the distributed math operations, ensuring that, regardless of the framework chosen (e.g., PyTorch plus custom kernels), compilation produces the correct architecture-specific code and job layout for the learning task.<sup><a id="ref-id2743-marker"></a>[3](#ref-id2743)</sup> As an example, with Google Cloud, either JAX<sup><a id="ref-id2744-marker"></a>[4](#ref-id2744)</sup> or PyTorch can compile to [Accelerated Linear Algebra (XLA)](https://oreil.ly/JqivA) for deployment to [Pathways](https://oreil.ly/lTyP2).
-->

AI 系统，如<a id="ref-aisys_arch"></a><a id="ref-mlsysarch"></a><a id="ref-archi_aiml"></a>传统系统，结构为层层。一个例子参考架构从专门的硬件开始，比如 GPUs 或者其他加速器，比如 TPUs 和 Trainiums，并且得到了高性能的网络和存储的支持。上面这个，集群管理层（例如：，Kubernetes 或其他专有集群和职务管理系统） 协调这些资源，处理复杂的调度需求，例如地形意识和帮派调度——大规模培训和推断的关键要素。<sup><a id="ref-id2742-marker"></a>[2](#ref-id2742)</sup> ML 框架和系统层管理分布式数学操作，确保，不论选择的框架（例如：，PyTorch 加上自定义内核），编译为学习任务的正确架构特定代码和工作布局。<sup><a id="ref-id2743-marker"></a>[3](#ref-id2743)</sup>，与 Google Cloud，或 JAX<sup><a id="ref-id2744-marker"></a>[4](#ref-id2744)</sup>或 PyTorch 可以编译为[加速线性代数 （XLA）](https://oreil.ly/JqivA)，用于部署至[途径](https://oreil.ly/lTyP2)。

<!-- English original
Adopting a vertically integrated platform such as the one shown in [Figure 20-1](#ref-ch20_fig01)—whether developed internally or accessed through advanced cloud services—allows organizations to achieve a higher baseline of reliability and efficiency across their AI workloads. By using platforms that unify hardware, libraries, and compilers, teams can move away from bespoke, unscalable solutions and benefit from centralized services that implement sophisticated resource management for expensive accelerators. This platform-based approach offers off-the-shelf components for model training and serving, creating a “flywheel effect” where infrastructure improvements benefit all users and allow product teams to focus on core logic rather than underlying systems. Ultimately, choosing an integrated AI stack where reliability is embedded from the outset ensures the environment is observable, scalable, and resilient enough to meet high-velocity requirements.
-->

采用纵向一体化平台，如[图 20-1](#ref-ch20_fig01)所示的平台——无论是内部开发的还是通过先进的云服务进入的——使各组织能够在其 AI 工作量中实现更高的可靠性和效率基线。通过使用统一硬件，库，编译器的平台，团队可以远离标语，无法扩展的解决方案，并从集中服务中受益，对昂贵的加速器实施精密的资源管理。这种基于平台的方法为模式培训和服务提供了现成的组件，创造了“飞轮效应”，使基础设施的改进惠及所有用户，并使产品团队能够注重核心逻辑而不是基础系统。最终选择一个集成的 AI 堆栈，从一开始就嵌入可靠性，确保环境可观测，可扩展，具有足够的韧性，以满足高速要求。

<!-- English original
<a id="ref-ch20_fig01"></a>
![Diagram of an ML system architecture stack showing layers from hardware to applications, illustrating integrated components for scalable AI workloads.](assets/sre2_2001.png)
-->

<a id="ref-ch20_fig01"></a>
![一张 ML 系统架构堆栈图显示从硬件到应用程序的层层，说明可扩展 AI 工作量的集成组件。](assets/sre2_2001.png)

<!-- English original
**Figure 20-1. Layers of the ML system architecture at Google**
-->

**图 20-1. Google 的 ML 系统架构层**

<!-- English original
Moving up the stack, the shared model inference layer, where a trained model makes a prediction given an input, provides a common set of primitives to enable serving models at scale. The data management systems layer handles lineage and policy enforcement for both the training data and the models themselves. While recommended, this layer is not always implemented as widely as it should be. Finally, the agents and applications layers consume the model outputs, ranging from direct API calls to sophisticated multistep agentic systems leveraging the agency framework for planning and tool use.
-->

向上移动堆栈，共享模型推论层，即训练有素的模型在输入时作出预测，提供一组共同的原始物，使服务模型能够规模化。数据管理系统层负责培训数据和模型本身的分界线和政策执行。虽然建议采用这一层，但实施范围并不总是像应该的那样广泛。最后，智能体和应用层消耗模型输出，从直接 API 呼叫到利用机构框架进行规划和工具使用的复杂的多步骤智能体系统。

<!-- English original
From an SRE perspective, reliable AI system architecture depends on these principles:

- A clear separation of control and data planes
- Robust resource management for coveted accelerators
- Excellent observability
- A seamless AI artifact management lifecycle (versioning, deployment, rollback)
-->

SRE 从一个角度，可靠的 AI 系统架构取决于这些原则：

- 控制机和数据机明确分离
- 贪婪加速器的有力资源管理
- 不错可观测性
- 无缝 AI 文物管理生命周期（版本，部署，回滚）。

<!-- English original
Since inference (and even training) demands fluctuate so much, scalability and elasticity are critical. AI inference loads benefit enormously from solid autoscaling and load-balancing designs. To ensure reliability, performance, and quick diagnosing of issues, the stack must also meet traditional requirements such as data flow reliability and failure<a id="ref-id2745"></a><a id="ref-id2746"></a><a id="ref-id2747"></a> domain isolation.
-->

由于推断（甚至培训）需求波动很大，可伸缩性和弹性至关重要。AI 推论载荷从固体自动缩放和负载平衡设计中大有裨益。为了确保可靠性，性能，以及快速诊断问题，堆栈还必须满足数据流可靠性和故障等传统要求<a id="ref-id2745"></a> <a id="ref-id2746"></a> <a id="ref-id2747"></a> 域隔离。

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Applications and Agents
-->

### 应用与智能体

<!-- English original
With their position<a id="ref-id2748"></a><a id="ref-id2749"></a><a id="ref-id2750"></a> at the top of the hierarchy, application and agent systems lean more toward the AI side of the AI–ML continuum. The applications themselves look just like any other systems that SRE delivers, complete with frontends, user state, and standard business logic. The distinction is in their backends, which embed agents and model serving infrastructure to implement their intelligent features.
-->

以他们的地位<a id="ref-id2748"></a><a id="ref-id2749"></a><a id="ref-id2750"></a>在等级体系的顶端，应用和智能体系统更倾向于 AI–ML 连续体的 AI 方。应用程序本身看起来就像任何其他系统 SRE 交付，完整地具有前端，用户状态，以及标准的业务逻辑。其区别在于它们的后端，它嵌入了智能体和模型服务基础设施，以落实其智能特性。

<!-- English original
An AI agent is a software entity that uses a model’s reasoning capabilities to independently plan and execute tasks—such as calling an API or querying a database—to achieve a high-level goal. It’s common for an application to have specialized agents that interact with the model and other application backends to execute the intended outcome. For example, a self-driving car will have agents or agent-like components corresponding to the steering, acceleration, and braking systems to drive to the user-requested destination. Reusable agent platform components and capabilities exist and are necessary for the rapid development of applications that can use AI technology. At the time of writing, recent advances in AI include memory management, cross-agent communication, and sandboxing, and these areas continue to evolve.
-->

An AI 智能体是一个软件实体，它利用模型的推理能力独立计划和执行任务——例如调用一个 API 或查询一个数据库——以实现一个高层次的目标。通常情况下，应用程序中会有专门的智能体，与模型和其他应用程序后端互动，例如，自驾车会拥有与方向盘，加速，制动系统相对应的智能体或代理式组件，以驱动前往用户要求的目的地。可再利用的智能体平台组件和能力存在，对于能够使用 AI 技术的应用的快速发展来说是必要的。在撰写时，近期的进步 AI 包括内存管理，跨智能体通信，以及沙箱，这些地区继续演化。

<!-- English original
Because agents contain specialized code tailored to products, Google has found it helpful to align with the existing SRE team to support a new AI application within their product scope rather than implementing a specialized team just for AI use cases in the application. This is also true for any application-specific agents that are needed, since the expertise required to keep them running is specific to the subject matter area.
-->

由于智能体包含针对产品定制的专门代码，Google 认为与现有的 SRE 团队配合，支持在其产品范围内的新 AI 应用，而不是实施专门团队，仅仅用于 AI 应用中的情况，是有用的。任何需要的应用特定智能体也都是如此，因为保持其运行所需的专门知识是主题领域特有的。

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Model Serving
-->

### 模型服务

<!-- English original
A model serving <a id="ref-id2751"></a><a id="ref-id2752"></a>stack that can intelligently route queries based on a set of constraints is required to make inferences and provide answers to calling applications and agents. For example, many model serving stacks serve multiple sizes and families of models with different configurations (e.g., context window sizes). This routing layer also acts as a lever for reliability. If a primary model experiences a capacity shortfall or latency spike, the infrastructure can seamlessly fall back to a smaller, less resource-intensive alternative, intentionally trading a slight degradation in response quality for continued system availability. Similarly, this routing capability facilitates live A/B testing, allowing SREs to cautiously shift traffic to new model weights without jeopardizing the user experience.
-->

一个服务<a id="ref-id2751"></a><a id="ref-id2752"></a>堆栈，可以基于一组约束的智能路由查询，需要进行推论，并提供调用应用程序和智能体的答案。例如，许多服务堆栈的模型服务于多个大小和具有不同配置的模型的家族（例如上下文窗口大小）。这种路由层也起到可靠性的杠杆作用。如果一个初级模型出现能力短缺或延迟激增，基础设施可以无缝地回归到一个较小、资源密集程度较低的替代品，故意将反应质量的轻微下降换成持续系统可用性。同样，这种路由能力也方便了 A/B 直播测试，允许 SRE 谨慎地将流量转移到新的模型重量，而不损害用户体验。

<!-- English original
Managing this variety of routing constraints, along with the highly variable computational cost and latency of AI inference, requires a multilayered frontend infrastructure. This layer employs specialized distributed load-balancing techniques and frequently manages streaming connections,<sup><a id="ref-id2753-marker"></a>[5](#ref-id2753)</sup> returning generated tokens in real time to maintain a responsive user experience. Because of the complexity of this environment, model serving infrastructure is usually managed by one or more specialized SRE teams. Despite the wide variety of applications, Google has found that a unified model serving system works for the vast majority of use cases, ranging from small fraud detection and click-through rate models to the largest LLMs.<sup><a id="ref-id2755-marker"></a>[6](#ref-id2755)</sup>
-->

管理这种种类繁多的路由限制，加上高度可变的计算成本和 AI 推论的延迟，需要多层次的前端基础设施。这个层采用了专门的分布式负载平衡技术，并经常管理流线连接，<sup><a id="ref-id2753-marker"></a>[5](#ref-id2753)</sup>实时返回生成的代币，以保持一个响应的用户体验。由于这种环境的复杂性，服务于模型基础设施通常由一个或多个专业 SRE 团队管理。尽管应用种类繁多，Google 发现统一的模型服务系统对绝大多数使用案例都有效，从小的欺诈检测和点击率模型到最大的大语言模型. <sup><a id="ref-id2755-marker"></a>[6](#ref-id2755)</sup>。

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
### Model Creation
-->

### 模型创建

<!-- English original
Delivering <a id="ref-mod_stgcreat"></a><a id="ref-mlmod_stgcreat"></a>high-quality models for production serving involves several key stages.<sup><a id="ref-id2756-marker"></a>[7](#ref-id2756)</sup> First, a foundation of high-quality input data needs to be established. Robust data processing pipelines ingest streams of raw data; clean up inaccuracies, duplicates, and outliers; and format the data for model consumption. This is essential for both online and batch learning systems. Because an ML model is fundamentally defined by its training set, data is compiled into the system’s core logic. Consequently, any pipeline failure that introduces anomalies, bias, or stale information may result in regressions that lead to degraded user experiences, confident but incorrect outputs, or cascading logic failures in downstream agent workflows.
-->

交付<a id="ref-mod_stgcreat"></a> <a id="ref-mlmod_stgcreat"></a> 生产服务的高质量模式涉及几个关键阶段。 <sup><a id="ref-id2756-marker"></a>[7](#ref-id2756)</sup> 首先，需要建立高质量输入数据的基础。强有力的数据处理管道吸收了原始数据流；清理不准确、重复和输出；以及将数据格式化，以供模型消耗。这对在线和批量学习系统都至关重要。由于一个 ML 模型由它的训练集从根本上定义，所以数据被汇编到系统的核心逻辑中。因此，任何引入异常、偏差或陈旧信息的管道故障都可能导致倒退，导致用户体验退化、有自信但产出不正确、或下游智能体工作流程中连锁逻辑故障。

<!-- English original
Second, the model <a id="ref-mod_trn"></a><a id="ref-trn_mod"></a>is trained using this prepared data. The training process can range from fully automated pipelines for online machine learning models that continuously incorporate new data to interactive, experimentation-driven model training by engineers. Finally, newly trained models must be rigorously evaluated. This validation assesses not only predictive quality and performance but also other critical attributes, such as [fairness](https://oreil.ly/N7n6S), [safety](https://oreil.ly/OF43d), and resource efficiency.
-->

第二，模型<a id="ref-mod_trn"></a><a id="ref-trn_mod"></a>是利用这个已准备好的数据来训练的。培训过程可以包括在线机器学习的全自动化管道，这些模型不断纳入新数据，也可以包括工程师进行的互动性，实验性模型培训。最后，必须严格评价新培训的模式。这一验证不仅评估了预测的质量和性能，而且还评估了其他关键属性，如[公平性](https://oreil.ly/N7n6S)，[安全保护](https://oreil.ly/OF43d)，以及资源效率。

<!-- English original
Model training is much less standardized than model serving, in part because the structure of the tasks is much more complex and in part because researchers are constantly experimenting with different approaches. That said, different products tend to use different types of frameworks or infrastructure for model training. The trigger for deep SRE engagement typically occurs when a model transitions from a researcher’s experimental sandbox into an automated, recurring production pipeline—the continuous training mentioned earlier. Where there is a commonly used automated system for data ingestion or model training, as is the case at Google in Ads, SRE is able to defend the SLOs of the end-to-end system (see [“Service Level Objectives in AI Systems”](#ref-ch20_service_level_objectives_in_ai_systems)). In these mature pipelines, a failure to generate a fresh model within a specified time frame is treated as a production outage. However, for the initial research phases or manually driven model training, SRE usually takes a more limited<a id="ref-id2757"></a><a id="ref-id2758"></a><a id="ref-id2759"></a><a id="ref-id2760"></a> advisory role, delivering on strategic efforts to make the work more efficient and cost-effective across a large number of products.
-->

模式培训比模式服务标准化得多，部分原因是任务结构复杂得多，部分原因是研究人员不断尝试不同的方法。尽管如此，不同的产品往往使用不同类型的框架或基础设施进行示范培训。深交 SRE 的触发因素通常发生在模型从研究人员的实验沙盒过渡到自动化的、经常性的生产管道——即前面提到的连续训练。在有常用的数据摄入或模型训练自动化系统的地方，如 Ads 的 Google，SRE 可以为端对端系统的 SLO 进行辩护（见[“服务等级目标在 AI 系统中”](#ref-ch20_service_level_objectives_in_ai_systems)。在这些成熟的管道中，在规定的时间范围内未能生成新模型，则被视为生产服务中断。然而，对于初始研究阶段或人工驱动的模型培训，SRE 通常需要发挥较为有限的<a id="ref-id2757"></a> <a id="ref-id2758"></a> <a id="ref-id2759"></a> <a id="ref-id2760"></a> 咨询作用，在大量产品中做出战略努力，使工作更有效率，更具有成本效益。

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
## How SRE Supports AI Workloads
-->

## SRE 如何支持 AI 工作负载

<!-- English original
While the<a id="ref-id2761"></a><a id="ref-id2762"></a> core mission of SRE remains unchanged, AI workloads introduce unique complexities compared to traditional software systems. The fast-paced nature of AI development, marked by constant iteration on models and infrastructure, demands a delicate balance between velocity and stability. Additionally, the nondeterministic nature of AI means that output quality itself becomes a primary measure of reliability.<sup><a id="ref-id2763-marker"></a>[8](#ref-id2763)</sup> This section explores how SRE principles are adapted to navigate these challenges across the entire ML lifecycle, from defining SLOs in probabilistic environments to managing the extreme capacity constraints of accelerator hardware.
-->

虽然 SRE 的<a id="ref-id2761"></a> <a id="ref-id2762"></a>核心任务保持不变，但与传统软件系统相比，AI 的工作量带来了独特的复杂性。AI 发展速度快，其特点是对模型和基础设施不断反复，这要求在速度和稳定性之间保持微妙的平衡。此外，AI 的非定型性质意味着输出质量本身成为可靠性的主要衡量标准。 <sup><a id="ref-id2763-marker"></a>[8](#ref-id2763)</sup> 本节探讨如何调整 SRE 项原则，以在整个 ML 生命周期中驾驭这些挑战，从在概率环境下定义 SLO 到管理加速器硬件的极端能力限制。

<!-- English original
<a id="ref-ch20_service_level_objectives_in_ai_systems"></a>
-->

<a id="ref-ch20_service_level_objectives_in_ai_systems"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
### Service Level Objectives in AI Systems
-->

### AI 系统的服务等级目标

<!-- English original
SLOs are critical<a id="ref-sre_aisyssup_slo"></a><a id="ref-aisys_sresup_slo"></a><a id="ref-slo_aisys"></a> for managing the reliability of any system, and AI systems are no exception. However, the unique characteristics of AI workloads, such as their nondeterministic nature and multidimensional complexity, require a tailored layer-by-layer approach to consistently define and measure them.
-->

SLO 是管理任何系统的可靠性的关键<a id="ref-sre_aisyssup_slo"></a><a id="ref-aisys_sresup_slo"></a><a id="ref-slo_aisys"></a>，AI 系统也不例外。然而，AI 工作量的独特性，如其非决定性性质和多层面的复杂性，需要一种量身定制的逐层方法来统一定义和衡量。

<!-- English original
To simplify this complexity, it is helpful to categorize AI SLOs into four primary pillars before applying them across the stack:

- *Availability* extends beyond basic uptime. In ML, this includes the availability of specialized hardware, the reliability of the control plane orchestrating training jobs, and the active enforcement of security attestations.
- *Throughput* is essential for long-running and resource-intensive workloads. The primary metric here is *ML goodput*, which measures the proportion of time allocated resources are effectively performing useful computation, accounting for disruptions and system overhead.
- *Latency* is a traditional request/response metric that must be augmented by generation-specific metrics, such as task scheduling latency for offline workloads and time to first token (TTFT) for streaming generative models. Alternatively, for online training, where freshness matters, latency SLOs can focus on the staleness of the data.
- *Quality* is the defining pillar for AI. Since models can return successfully generated but factually incorrect responses, SLIs must measure output correctness. This includes monitoring for prediction bias, validation against golden datasets, and the success rate of tool usage within agentic systems.
-->

为简化这种复杂性，在将 AISLO 分为四个主支柱之后，再把它们跨到堆叠处是有用的：

- *可用性* 延伸超过基本营业时间。在 ML 中，这包括可用性专用硬件，控制飞机管弦训练工作的可靠性，以及积极执行安全证明。
- *吞吐量* 对长期工作和耗资耗资的工作量至关重要。这里的主要衡量标准是*ML 运算*，衡量所分配的时间比例，有效地进行了有益的计算，计算了中断和系统间接费用。
- *延迟* 是一种传统的请求/响应度量，必须用特定世代的度量表加以扩充，例如离线工作量的任务排程延迟和流转基因模型第一标号的时间（TTFT）。或者，对于在线培训，新鲜度很重要，延迟 SLO 可以侧重于数据的陈旧。
- *质量*是 AI 的界定支柱。由于模型可以成功返回生成但事实错误的响应，SLI 必须测量输出正确性。这包括监控预测偏差、对照金色数据集进行验证以及代理系统中工具使用的成功率。

<!-- English original
Training workloads are generally throughput-oriented and can endure episodes of unavailability. On the other hand, they require the underlying hardware, its runtime, and the workloads themselves to work in synergy to execute as efficiently as possible. A widely accepted concept to measure this effectiveness is <a id="ref-id2764"></a><a id="ref-id2765"></a>ML goodput, which is consistently used to define SLOs at this layer.<sup><a id="ref-id2766-marker"></a>[9](#ref-id2766)</sup> Likewise, the cluster management layer has SLOs centered on reliable job orchestration, as well as control plane availability and scheduling latency guarantees.
-->

培训工作量一般以产出为导向，可以忍受无法完成的情况。另一方面，它们需要基本的硬件、运行时间和工作量，以便协同工作，尽可能有效地执行。一个被广泛接受的衡量这种有效性的概念是<a id="ref-id2764"></a><a id="ref-id2765"></a>ML goodput，它一直用于定义此层的 SLO. <sup><a id="ref-id2766-marker"></a>[9](#ref-id2766)</sup> 同样，集群管理层已经 SLO 以可靠的工作协调为中心，以及控制平面可用性和调度延迟 保证。

<!-- English original
For <a id="ref-oml_dqslo"></a>online machine learning especially, where models ingest live data, input quality directly impacts model reliability. SLOs must be strictly enforced on upstream data producers, such as data ingestion pipelines, feature stores, or raw telemetry systems. If an upstream data source degrades, this failure state must propagate through the system’s control plane to pause downstream consumers, including model training jobs or inference servers, before the model is corrupted. To defend these data quality SLOs without overwhelming compute budgets, SREs use a tiered approach to automated evaluation comprising:
-->

对于<a id="ref-oml_dqslo"></a>在线机器学习，特别是模型摄入实测数据的地方，输入质量直接影响到模型可靠性。SLO 必须严格执行上游数据生产者，如数据摄入管道，地物储存，或原始遥测系统。如果上游数据源退化，则这种故障状态必须通过系统的控制平面传播，以暂停下游消费者，包括模型培训工作或推论服务器，然后该模型才会被损坏。为了维护这些数据质量 SLO，而不压倒性计算预算，SRE 采用分级方法进行自动化评价，包括：

<!-- English original
**Dependency tracking**
-->

**依赖性跟踪**

<!-- English original
By analyzing data lineage, SREs map complex dependency trees. The system can automatically raise an alert and halt downstream ML processes if the freshness or volume of data in a critical upstream table drops below some threshold.
-->

通过分析数据行，SRE 绘制复杂的依赖树。如果关键上游表格中的数据新鲜度或数量低于一定阈值，系统可以自动提升一个告警，停止下游 ML 进程。

<!-- English original
**Statistical monitoring**
-->

**统计监控**

<!-- English original
To detect *prediction bias*—a drift between the model’s predicted output distribution and observed reality—we use statistical checks that continuously monitor the shape of incoming data and output distributions. These provide a cheap, real-time tripwire for model degradation.
-->

为了发现*预测偏差*——模型预测产出分布与观察到的现实之间的一种漂移——我们使用统计检查，不断监控进数据形状和产出分布。这些为模型退化提供了廉价的实时绊线。

<!-- English original
**AI-assisted evaluation**
-->

**AI- 协助评价**

<!-- English original
For nuanced quality analysis, systems employ AI mechanisms such as learning dynamic error thresholds from validation data or using secondary models to score outputs (model-as-a-judge).<sup><a id="ref-id2767-marker"></a>[10](#ref-id2767)</sup> Because these methods are computationally expensive, they are typically applied periodically or on a sampled subset of traffic, complementing the<a id="ref-id2768"></a> real-time statistical monitoring.
-->

对于细微的质量分析，系统采用 AI 机制，如从验证数据中学习动态误差阈值，或使用二级模型来评分输出（模型-as-a-judge）. <sup><a id="ref-id2767-marker"></a>[10](#ref-id2767)</sup> 由于这些方法计算成本昂贵，通常会定期或被选用在被选用的流量子集上，以补充<a id="ref-id2768"></a>实时统计监控。

<!-- English original
Once a model clears these rigorous data and quality gates, it enters production serving. At this stage, the SLO paradigm shifts dramatically: we move from measuring the throughput and statistical correctness of training pipelines to evaluating the application’s immediate, real-time performance.
-->

一旦一个模型清除了这些严格的数据和质量门，它便进入生产服务。在现阶段，SLO 范式发生了巨大的转变：我们从衡量培训管道的吞吐量和统计正确性转向评估应用程序的即时实时性能。

<!-- English original
Model serving workloads, which<a id="ref-msw_slo"></a><a id="ref-slos_modsrvwrklds"></a> often power real-time, user-facing applications, demand stringent SLOs focused on high availability and low latency. Unlike in training, even brief disruptions or delays can significantly degrade the user experience. At the hardware and cluster management layers, this translates into infrastructure-level SLOs focused on the health and responsiveness of the individual serving replicas (the backend model server tasks that make up the load-balanced pool), as well as low task scheduling latency. The most critical inference SLOs are defined at the inference platform level. A current example is Vertex AI Prediction, which serves models from a variety of frontier AI labs. These SLOs cover high prediction availability and low-latency targets. They typically measure platform overhead at various percentiles while also encompassing reliable, swift model deployment and scaling capabilities, as well as highly available control plane APIs for management.
-->

模式服务工作量，<a id="ref-msw_slo"></a><a id="ref-slos_modsrvwrklds"></a> 经常是电源实时，用户化的应用程序，要求严格 SLO 注重高可用性和低延迟。与培训不同，即使是短暂的中断或拖延也会大大降低用户体验。在硬件和集群管理层，这转化为基础设施层面 SLO，侧重于单个服务复制品的健康和反应能力（构成负载平衡池的后端模型服务器任务），以及低任务排程延迟。最关键的推论 SLO 在推论平台层面定义。目前的例子有 Vertex AI Prepecture，它服务于来自各种前沿 AI 实验室的模型。这些 SLO 覆盖了高预测可用性和低-延迟目标。它们通常测量各种百分位的平台管理费用，同时也包括可靠、快速的模型部署和缩放能力，以及供管理使用的高度可用的控制平面 API。

<!-- English original
The agentic and application layers, where the model outputs are consumed and combined with other business logic, also require SLOs that reflect the end-to-end user experience. Model serving–specific metrics such as time to first token (TTFT) are a crucial foundation to form SLOs around to ensure a fluid user interaction. On top of the usual availability and latency guarantees, ML-specific quality SLOs representing correctness, accuracy, and quality are required. Because AI agents frequently execute complex, multistep reasoning chains, a single hallucination early in the sequence can cascade and derail the entire workflow. To safeguard these workflows, SREs must track the success rate of tool usage within agentic systems—for instance, how reliably an agent formulates a valid search against a vector database, invokes an internal API to retrieve user state, or triggers a downstream mutation such as filing a ticket. Other critical quality indicators include the structural validity of response formats (e.g., ensuring a model returns parsable JSON) and the rate of workflow errors or divergences from the user’s intended task.
-->

智能体和应用层，即模型输出被消耗并与其他业务逻辑结合的层，也要求 SLO 反映端到端用户体验。模式服务-特定衡量标准，如时间到第一标码（TTFT），是形成 SLO 周围确保流畅的用户互动的关键基础。在通常可用性和延迟保证之外，ML-要求具有具体质量 SLO，代表正确性，准确性和质量。因为 AI 智能体经常执行复杂，多步推理链，序列早期的单一幻觉可以连锁，使整个工作流程脱轨。为了保障这些工作流程，SRE 必须跟踪智能体系统内工具使用的成功率——例如，智能体如何可靠地针对矢量数据库进行有效的搜索，援引内部 API 检索用户状态，或触发下游突变，如提交罚单。其他关键的质量指标包括响应格式的结构有效性（例如确保模型返回可解析 JSON）和工作流程错误率或与用户预定任务的差异。

<!-- English original
While these metrics are not typically referred to using these terms in the literature, model evaluation scores themselves form a kind of SLI. Evaluations are defined to pass or fail relative to a threshold. In SRE terms, that minimum threshold is the SLO. Forming a model quality SLO is thus drawing a line using automated evaluation tooling at a particular score. SRE can then “defend the SLO” by troubleshooting and fixing these quality events when they occur.
-->

虽然这些衡量标准在文献中通常不使用这些术语，但模型评价分数本身却形成了一种 SLI。评价被定义为通过或失败，相对于某一阈值。SRE 术语中，该最低阈值为 SLO。形成模型质量 SLO 因此是使用特定分数的自动评价工具绘制线条。SRE 然后，可以通过在出现这些质量事件时排除和修复这些质量事件来“保护 SLO。

<!-- English original
Finally, as AI systems are increasingly used in sensitive and regulated domains, SLOs must also be extended to cover security, privacy, and compliance guarantees. This encompasses the entire process flow from the throughput-oriented workloads of training up through the inference, agentic, and application layers. This is where evidence and attestation come into play. *Evidencing* is the process of disclosing the security and compliance posture to the customer, providing a transparent “declaration of state” that includes model lineage and measurements of the environment state. *Attestation* provides the cryptographic assurance that this evidence is actively enforced. By utilizing hardware roots of trust, attestation ensures that the model and software stack have not been tampered with since the evidence was generated. For some products, like Private AI Compute, attestation failures are equivalent to outages from an end user’s perspective.<sup><a id="ref-id2769-marker"></a>[11](#ref-id2769)</sup> In these situations, it is crucial to define SLOs for the attestation systems themselves. Such SLOs cover the freshness of the evidence, the latency of the attestation process, and the availability of the attested serving environment. For example, a client might refuse to send data to a system that cannot provide a valid attestation, which makes attestation availability<a id="ref-id2770"></a><a id="ref-id2771"></a><a id="ref-id2772"></a><a id="ref-id2773"></a><a id="ref-id2774"></a> a key component of the overall service reliability.
-->

最后，由于 AI 系统越来越多地用于敏感和受管制的领域，SLO 还必须扩大范围，以涵盖安全、隐私和遵守保障。这包括整个过程，从通过推断、代理和应用层的培训工作量中产生。证据和证明就在这里发挥作用。*释放* 是向客户披露安全和合规态势的过程，提供透明的“状态声明”，其中包括环境状态的模范分界线和测量。*证明*提供了这种证据被积极执行的密码学保证。通过利用信任的硬件根，证明确保模型和软件堆栈自证据产生以来没有被篡改。对于一些产品，比如 Private AI 计算，从最终用户的角度来看，证明失败相当于服务中断。<sup><a id="ref-id2769-marker"></a>[11](#ref-id2769)</sup> 在这种情况下，关键是定义 SLO 验证系统本身。SLO 包括证据的新鲜性、证明过程的延迟和经证明的可用环境的可用性。例如，客户端可能拒绝将数据发送给无法提供有效证明的系统，这使得证明可用性<a id="ref-id2770"></a><a id="ref-id2771"></a><a id="ref-id2772"></a><a id="ref-id2773"></a><a id="ref-id2774"></a>成为整体服务可靠性的关键组成部分。

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
### AI Reliability
-->

### AI 可靠性

<!-- English original
AI reliability, <a id="ref-aisys_rel_measur"></a>in its simplest terms, refers to the ability of an AI system to consistently perform its intended task while maintaining acceptable levels of accuracy, consistency, and dependability. An AI system is considered reliable when it delivers expected outcomes regardless of the operating conditions. Despite all the novelty brought by AI, the traditional SRE discipline still applies, meaning core practices like SLOs, monitoring and alerting, capacity planning, release and change management, automation, and incident response are all still required.
-->

AI 可靠性，<a id="ref-aisys_rel_measur"></a>最简单的术语是指 AI 系统在保持可接受的准确性，一致性和可靠性水平的同时，能够持续地完成预定任务的能力。一种 AI 系统在提供预期结果时，无论操作条件如何，都被认为可靠。尽管 AI 带来了各种新奇之处，传统的 SRE 纪律仍然适用，意指核心做法如 SLO，监控和告警，容量规划，发布和变革管理，自动化，事件响应仍然需要全部。

<!-- English original
That said, a significant difference with AI applications is that the responses are evaluated along a spectrum ranging from outright server errors, through the AI “choosing” to give up or return low-quality responses, to high-quality responses. While a server error should be a `500`, we see inconsistency in the error codes used for giving up on queries and degraded queries (especially when there are many layers to the serving stack). As a result, it’s possible to return responses that are successful at the API layer but don’t satisfy users because they don’t deliver the intended outcome.
-->

尽管如此，与 AI 应用程序的一个显著区别是，这些响应按照从直接服务器错误到 AI“选择”放弃或返回低质量响应到高质量响应的频谱来评价。虽然服务器错误应该是`500`，但我们看到用于放弃查询和退化查询（特别是当服务堆栈有许多层）的错误代码不一致。也因此有可能回回回在 API 层成功但因用户不提供预期结果而不能满足的回复。

<!-- English original
To systematically measure these degraded responses, we must look beyond traditional HTTP status codes. This requires instrumenting the serving layer to log when a system intentionally degrades a response (e.g., by routing the request to a smaller, less capable model during a capacity shortfall) or when a request hits a safety filter. At the application layer, we capture proxy metrics for quality by tracking explicit user feedback (such as downvotes) and implicit behavioral signals (such as immediate prompt rewrites or session abandonment). Finally, by routing a sample of these technically successful responses through asynchronous automated evaluations (such as structural validation or model-as-a-judge scoring), we can convert subjective degradation into a measurable SLI.
-->

为了系统地衡量这些退化的对策，我们必须超越传统的 HTTP 状态规范。这要求当一个系统有意降解一个响应时（例如，在能力不足时将请求引向一个较小、能力较差的模型）或当请求击中安全过滤器时，对服务层进行仪器记录。在应用程序层，我们通过跟踪明确的用户反馈（如下投影）和隐含的行为信号（如即时重写或会议废弃），捕捉质量的代理度量。最后，通过同步自动评价（如结构验证或模型-现判分）来引导这些技术上成功的响应的样本，我们可以将主观降解转化为可测量的 SLI。

<!-- English original
One of the causes for these responses is related to probabilistic outputs or retraining cycles. The same input might generate different outputs, making traditional approaches relying upon exact outputs ineffective. This unpredictability makes it challenging to consistently measure performance and complicates reliability observability efforts. Instead, monitoring frameworks must accommodate acceptable ranges of outputs and focus on validating behavioral patterns.
-->

这些反应的原因之一是概率产出或再培训周期。同样的投入可能产生不同的产出，使依赖准确产出的传统办法失去效力。这种不可预测性使得持续衡量性能和使可靠性复杂化的工作可观测性成为挑战。相反，监控框架必须顾及可接受的产出范围，并注重验证行为模式。

<!-- English original
As indicated earlier, another common cause of poor responses is degradation to compensate for a capacity shortfall. This raises the question of whether these conditions should be surfaced differently. Often, when capacity is constrained, free users and requests that exceed available capacity can be routed to alternative models, which may lead to lower-quality results. SRE’s definition of reliability and our SLO definitions take capacity-related degradations into account so that they are visible through the stack, enabling the creation of an end-to-end SLO. During the engagement process, SREs align with product engineering leadership on the reliability objective. Once they’re on the same page, that objective cascades down the stack to define SLOs for the underlying infrastructure services. As always, these SLOs must be achievable and iterative. While the <a id="ref-id2775"></a>initial values may not match the ultimate product objective, they converge over time.
-->

如前所述，反应不良的另一个常见原因是为弥补能力不足而退化。这就提出了这些条件是否应以不同方式出现的问题。通常，在能力受到限制时，可以将超过现有能力的免费用户和请求引向其他模式，这可能导致质量低下的结果。SRE 可靠性的定义和我们的 SLO 定义考虑到了能力方面的退化，以便通过堆栈来可见，从而能够创建端到端 SLO。在接触过程中，SRE 与产品工程领导层在可靠性目标上保持一致。目标一旦在同一页上，就会逐渐向下延伸，定义 SLO 基本基础设施服务。一如既往，这些 SLO 必须是可实现的，是反复的。虽然<a id="ref-id2775"></a>初始值可能与最终产品目标不符，但它们随时间而趋同。

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
### Practical Observability and Capacity Challenges
-->

### 可观测性与容量方面的实际挑战

<!-- English original
Although generative AI product features<a id="ref-id2776"></a><a id="ref-id2777"></a><a id="ref-id2778"></a><a id="ref-id2779"></a> typically serve requests at a much lower rate than traditional features, the high cost of each request means SREs must apply the same attention to reliability here as they would to high-request-rate systems. This has implications for monitoring rules and observability practices that include thresholding features to limit noise or have assumptions around the uniform distribution of query cost. Because query size, latency, and computational cost can vary significantly from one request to the next, these dimensions must be tracked closely to prevent resource contention. Without this granular observability, a sudden influx of complex, token-heavy queries can easily saturate a backend, causing severe latency spikes, timeouts, or degraded response quality for all users sharing the service. This extreme variance requires creative solutions for efficient provisioning and fair capacity sharing across the user base.
-->

虽然基因 AI 产品特征<a id="ref-id2776"></a><a id="ref-id2777"></a><a id="ref-id2778"></a><a id="ref-id2779"></a>通常服务请求的速度比传统特征低得多，但每项请求的高成本意味着 SRE 必须在此对可靠性给予与高请求率系统同等的注意。这对监控规则和可观测性做法有影响，包括限制噪音的阈值特征，或对查询费用的统一分配有假设。由于查询大小延迟，计算成本因请求而异，因此这些维度必须密切跟踪以防止资源争议。没有这个颗粒可观测性，突然涌入的复杂，象征性的重置查询可以很容易地饱和后端，导致所有共享服务的用户出现严重的延迟突起，超时，或反应质量下降。这种极端差异要求采取创造性的解决办法，以便有效地提供和公平分享用户的能力。

<!-- English original
The current scarcity of accelerator resources forces a level of rigor in capacity planning that stands in sharp relief to traditional software products. For traditional systems, the combination of massive scale and sophisticated automation has made capacity planning a comparatively simpler, lower-friction process. In the AI context, however, expensive hardware means that standard reliability practices—such as *N* + 1 provisioning—must be scrutinized against their financial and opportunity costs. Simply put, accelerators are so costly compared to traditional compute infrastructure that most organizations simply cannot afford the same levels of spare capacity that they would for non-AI workloads. Furthermore, as these systems can serve degraded responses while remaining technically available, load testing must be evolved to include quality thresholds.
-->

目前加速器资源稀缺，迫使容量规划 的强度对传统软件产品大为缓解。对于传统系统，大规模和精密自动化的结合使得容量规划成为比较简单，较低的软体过程。然而，在 AI 方面，昂贵的硬件意味着，必须对照其财政和机会成本来审查标准可靠性做法——例如*N*+1 提供。简言之，加速器与传统的计算基础设施相比，费用如此昂贵，以至于大多数组织根本负担不起与非 AI 工作量相同的剩余能力。此外，由于这些系统可在技术可用的情况下为退化反应服务，因此必须逐步进行负荷测试，以包括质量阈值。

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
### Launching an AI Feature
-->

### 上线 AI 功能

<!-- English original
Those who’ve <a id="ref-aisys_pqfc_bp"></a><a id="ref-sre_aiftr_bp"></a>tinkered at home or taken part in an AI hackathon will attest that building a rough version of Gmail’s “Help me write” or Meet’s “Take notes for me” using an existing model is not that difficult. You can make a functional prototype in a few days. However, turning that prototype into a production-ready feature with sufficient quality, predictability, reliability, and scalability, especially at Google’s scale, is a very different matter.
-->

曾经<a id="ref-aisys_pqfc_bp"></a><a id="ref-sre_aiftr_bp"></a>在家修补或参加 AI 黑客将证明使用现有模式制作 Gmail“帮助我写”或“为我拿笔记”的粗略版本并不难。几天后就可以制作一个功能原型。然而，将原型转化为具有足够质量、可预测性、可靠性和可扩展性的生产准备特征，特别是在 Google 的尺度上，是一个截然不同的问题。

<!-- English original
A prototype or simple feature may use straightforward prompt engineering techniques on top of a large model to guide the generation to fit the target use case, but achieving production-grade quality requires more involved workflows that improve the model’s accuracy and performance. This is known as *hill climbing*, and it necessitates high-quality training data and multiple iteration cycles. The following SRE best practices are essential for derisking AI feature launches and ensuring their reliability:
-->

一个原型或简单的特性可能使用一个大模型之上的直截了当的即时工程技术来引导生成者适应目标使用案例，但实现生产级质量需要更多的参与的工作流程来提高模型的准确性和性能。这被称为*登山*，它需要高质量的培训数据和多个迭代周期。以下 SRE 最佳做法对于排除 AI 个特征发布的风险并确保其可靠性至关重要：

<!-- English original
**Phased rollouts and experimentation**
-->

**分阶段推出和试验**

<!-- English original
Gradually roll out AI features, starting with small experiments. Use frameworks that support A/B testing to compare different model versions or configurations. This allows for careful monitoring of performance, quality, and resource impact before full-scale deployment.
-->

逐渐推出 AI 特征，从小实验开始。使用支持 A/B 测试的框架来比较不同的模型版本或配置。这使得在全面实施前能够仔细监控性能，质量和资源影响部署。

<!-- English original
**Comprehensive monitoring**
-->

**全面监控**

<!-- English original
Implement monitoring that covers both system health (latency, error rates, resource utilization) and AI-specific metrics. This includes tracking model output quality, drift in data or predictions, and the frequency of fallback responses or errors.
-->

实施既涵盖系统健康（延迟、误差率、资源利用）又涵盖 AI-具体衡量标准的监控。这包括跟踪模型输出质量，数据或预测中的漂移，以及倒置回应或错误的频率。

<!-- English original
**Capacity management**
-->

**能力管理**

<!-- English original
AI features, especially those using large models, can have significant computational costs. Thorough load testing and capacity planning are critical to ensure smooth operation and cost efficiency, particularly for specialized hardware like GPUs or TPUs.
-->

AI 特征，特别是那些使用大模型的特征，可以具有显著的计算成本。彻底负载测试和容量规划对于确保运行的顺利和成本效率至关重要，对于像 GPUs 或 TPUs 这样的专门硬件来说尤其如此。

<!-- English original
**Rapid rollback mechanisms**
-->

**回滚 快速机制**

<!-- English original
Ensure that, if issues arise, there are well-tested procedures to quickly revert to a previous model version or to disable the feature. Model versioning and management systems are key enablers.
-->

确保一旦出现问题，有经过充分检验的程序迅速恢复到以前的模型版本或禁用该特性。模型的版本和管理系统是关键的促进因素。

<!-- English original
**Continuous feedback loops**
-->

**连续反馈循环**

<!-- English original
The launch is just the beginning. Establish pipelines for continuous evaluation and to feed user feedback and production data back into the hill-climbing process for ongoing improvement and adaptation.
-->

发布只是开始建立持续评价的管道，并将用户反馈和生产数据反馈到山地攀登过程中，以便不断改进和调整。

<!-- English original
By integrating these iterative <a id="ref-id2783"></a><a id="ref-id2784"></a>development and evaluation cycles with robust SRE launch practices, teams can more reliably transition AI features from promising concepts to valuable and dependable production services.
-->

通过将这些迭代<a id="ref-id2783"></a> <a id="ref-id2784"></a> 开发和评价周期与强力 SRE 发布做法相结合，团队可以更可靠地将 AI 特征从有希望的概念过渡到宝贵和可靠的生产服务。

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
## How SRE Qualifies New Architectures and Models
-->

## SRE 如何验证新架构和新模型

<!-- English original
Qualifying ML models <a id="ref-id2785"></a>for production introduces complexities beyond traditional software releases. While binary rollouts focus on code correctness and performance, ML models require additional scrutiny because of their intricate dependency on specific hardware, the often subtle nature of quality regressions, and their potential for wider impacts on system stability and user trust. These subtle regressions can be amplified by [Hyrum’s law](https://hyrumslaw.com), <a id="ref-id2786"></a>whereby a specific and undocumented behavior becomes crucial to correctness. The hybrid nature of SRE engagements supporting AI researchers creates a unique vulnerability to Hyrum’s law: while consumer SREs can often ignore the long tail of undocumented dependencies via statistical averages, some AI researchers may rely on those very behaviors for experimental integrity. Until AI-specific CI/CD processes mature to capture these implicit guarantees, velocity will remain in a natural, high-stakes tension with system stability.
-->

生产资格 ML 型号<a id="ref-id2785"></a>引入了传统软件发布之外的复杂问题。虽然二进制推出侧重于代码正确性和性能，但 ML 模型需要额外的审查，因为它们复杂地依赖于特定的硬件，质量回归往往具有微妙性，并且有可能对系统稳定性和用户信任产生更广泛的影响。这些微妙的回归可以通过[赫鲁姆的法律](https://hyrumslaw.com)，<a id="ref-id2786"></a>来放大，其中一种具体和无证的行为成为纠正的关键。支持 AI 研究者的 SRE 参与的混合性质造成了对 Hyrum 定律的独特脆弱性：虽然消费者 SRE 经常通过统计平均值忽略无证依赖的长尾巴，但一些 AI 研究者可能依赖这些行为来进行实验完整性。直到 AI- 特定的 CI /CD 过程成熟，能够捕捉这些隐含的保证，速度将保持自然的，高的承受力与系统稳定性的紧张。

<!-- English original
SREs play a crucial role in closing this gap by establishing robust qualification pipelines that ensure new models or versions are safe, reliable, efficient, and effective when deployed at scale. This involves a multifaceted approach, examining everything from hardware compatibility to the nuanced behavior of complex AI systems.
-->

SRE 通过建立强有力的资格认证管道，确保新的模式或版本在大规模部署时安全、可靠、高效和有效，从而在弥合这一差距方面发挥关键作用。这涉及到一个多方面的方法，从硬件兼容性到复杂 AI 系统细微行为，都加以审查。

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Product Lifecycle Integration
-->

### 融入产品生命周期

<!-- English original
Because accelerator hardware <a id="ref-id2787"></a><a id="ref-id2788"></a><a id="ref-hrdw_acc_qfp"></a>evolves so rapidly, production environments frequently host multiple generations of hardware—or even entirely different accelerator platforms—that must operate simultaneously while sharing the same foundational software libraries. Collective SRE experience demonstrates that platform qualification for accelerators is a continuous process. This is necessary because of the rapid pace of change and low levels of CI/CD integration test coverage for dependencies at many levels in the stack. What worked well for a given ML model under a specific hardware accelerator may lead to latency and/or correctness regressions with a new generation of models or with a different PyTorch release, XLA compiler, or CUDA library. SRE drives this process with SLOs to ensure that hardware and the software platforms the hardware depends on (e.g., XLA) are reliable and ready for production workloads. This qualification process is deeply integrated into the product lifecycle and continues throughout the life of the architecture. SRE’s involvement begins early in the lifecycle of a new accelerator architecture, often late during the engineering validation and test (EVT) stage.
-->

由于加速器硬件<a id="ref-id2787"></a><a id="ref-id2788"></a><a id="ref-hrdw_acc_qfp"></a>演化得如此迅速，生产环境经常托管多代硬件——甚至完全不同的加速器平台——这些硬件必须同时运行，同时共享相同的基础软件库。集体 SRE 经验表明，加速器的平台资格是一个连续的过程。之所以有必要，是因为变化速度快，且堆栈中许多层次的依赖性整合测试覆盖率低 CI/CD。在特定的硬件加速器下，什么对给定的 ML 模型效果好，可能导致延迟和/或用新一代模型或不同的 PyTorch 发布，XLA 编译器，或 CUDA 库进行正确回归。SRE 与 SLO 一起驱动这个过程，以确保硬件和硬件依赖的软件平台（如 XLA）是可靠的，并可以随时投入生产工作量。这种资格认证过程被深入地融入了产品生命周期，并贯穿整个建筑的生命周期。SRE 参与开始于新加速器建筑的生命周期早期，在工程验证和测试阶段（EVT）经常晚点。

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### Common testing strategy from EVT forward
-->

#### 从工程验证测试（EVT）开始的通用测试策略

<!-- English original
The tests used across all phases of the product lifecycle from EVT forward are the same. They break down roughly into three classes that focus on answering the following questions: Is the output performant (latency and throughput)? Does the output make sense (correctness)? How does the output compare along various metrics (relative quality of the output)? The tests themselves scale according to the differences in the scale of the system under test. That is, if only a single chip is being tested, microbenchmarks are preferred. If it’s a larger system, a complete integration test is used.
-->

从 EVT 向前进入产品生命周期的各个阶段所使用的测试方法相同。他们大致分为三个类别，侧重于回答以下问题：产出是否具有绩效（延迟和吞吐量）？输出是否合理（ 正确 ） ？产出如何按照各种衡量标准（产出的相对质量）进行比较？测试本身根据测试中系统规模的不同而进行规模化。也就是说，如果只测试一个芯片，则偏好微分标。如果这是一个更大的系统，则使用完整的整合测试。

<!-- English original
Validation naturally includes the shared platform that supports the models because of the deep vertical integration of the stack. This includes the frameworks like Pathways and compilers including XLA. SRE must ensure that these frameworks function correctly on the new hardware and that models compiled with TorchTPU or XLA produce both correct and performant results. This validation is critical for achieving hardware fungibility across different accelerator architectures, driving the core SRE goal of enabling seamless updates to maximize hardware utilization and efficiency.
-->

验证自然包括了由于堆栈的深度垂直集成而支持模型的共享平台。这包括路径和编译器等框架 XLA。SRE 必须确保这些框架在新硬件上正确运行，并确保与火炬 TPU 或 XLA 编译的模型既产生正确结果，也产生性能结果。这种验证对于实现硬件可互换性跨越不同的加速器架构至关重要，驱动核心 SRE 实现无缝更新以最大限度地利用硬件并提高效率的目标。

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Validation with first-party models
-->

#### 使用自研模型进行验证

<!-- English original
As the new accelerator matures and enters the pilot stage, SRE takes a leading role in acceptance testing. These acceptance tests leverage common testing strategies but use real production models to establish if a new chip is able to function as deployed. As the lifecycle approaches general availability (GA), testing expands to cover product-specific needs.
-->

随着新加速器的成熟并进入试制阶段，SRE 在验收测试中发挥主导作用。这些验收测试利用了通用的测试策略，但使用真实的生产模型来确定新芯片是否能够以部署的方式发挥作用。随着生命周期的临近一般可用性 （GA），测试范围扩大，以涵盖产品的特定需求。

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
### Continuous Hardware Qualification
-->

### 持续验证硬件

<!-- English original
Qualifying a new <a id="ref-id2789"></a><a id="ref-id2790"></a>hardware architecture is not a one-time event. The software stack that runs on it is constantly changing, with frequent updates to kernels, drivers, and ML frameworks. Each of these changes carries the risk of introducing regressions. These regressions can come from all parts of the stack, from the kernel and device drivers, to the XLA compiler, to the binaries and models. To mitigate this, SRE drives a continuous hardware qualification process that leverages the common testing strategy.
-->

限定新<a id="ref-id2789"></a><a id="ref-id2790"></a>硬件架构不是一次性事件。运行在其上的软件堆栈在不断变化，经常更新到内核，驱动器，和 ML 框架。每一个变化都有可能带来倒退。这些回归可以来自堆栈的所有部分，从内核和装置驱动程序，到 XLA 编译器，到二进制和模型。为缓解这种情况，SRE 推动一个持续硬件资格程序，利用共同测试策略。

<!-- English original
The core of the common testing strategy is a comprehensive testing matrix that covers workload, architecture, and topology. The workloads tested are chosen to be representative of real user journeys across inference and training. The architectures correspond to the various accelerators available, as well as the CPU architecture. Finally, the topologies correspond to the available arrangements of chips. To manage the high cardinality of the problem, SRE uses statistics from production systems to identify the most broadly used architectures and topologies, and focuses testing on those.
-->

共同测试战略的核心是涵盖工作量，架构，地形等内容的综合测试矩阵。所测试的工作量应代表真正的用户历程，跨越推论和培训。建筑与现有的各种加速器以及 CPU 建筑相对应。最后，地形与芯片的现有安排相对应。为了管理问题的重要程度，SRE 使用生产系统的统计数据来识别最广泛使用的建筑和地形，并集中测试这些建筑和地形。

<!-- English original
This continuous testing provides the data needed to confidently gate new software releases such as a kernel update or a new driver before they are rolled out to production. This unified strategy helps to catch incompatibilities or potential resource issues early and prevents regressions from reaching production.
-->

持续测试提供了在推出生产前自信地锁定新软件发布，如内核更新或新驱动程序所需的数据。这一统一战略有助于及早发现不兼容或潜在的资源问题，防止倒退现象达到生产。

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### What It Means for Accelerators to be SLO-Eligible
-->

### 加速器满足 SLO 要求意味着什么

<!-- English original
SLOs are meaningful only<a id="ref-id2791"></a><a id="ref-id2792"></a><a id="ref-id2793"></a> when they can be defended. The term *SLO-eligible* refers to the <a id="ref-id2794"></a>criteria that must be met for the SLO to be defended. For example, prerelease hardware is not yet supported due to being under development, whereas obsolete hardware is no longer supported due to age, lack of parts, or prioritization.
-->

SLO 只有在可以进行辩护时才有意义<a id="ref-id2791"></a> <a id="ref-id2792"></a> <a id="ref-id2793"></a>。*SLO- 符合条件*一词是指 SLO 人必须达到的<a id="ref-id2794"></a>标准来辩护。例如，由于开发中，尚未支持预发硬件，而由于年久失修，缺乏零件或优先排序，过时的硬件不再支持。

<!-- English original
A new architecture is considered SLO-eligible only after it has proven its stability through this rigorous qualification process. As data from the continuous qualification tests becomes available, SREs and platform engineers work iteratively to resolve any discovered edge cases. An architecture is ready for an SLO when there is a stable stream of data from these tests, demonstrating that the architecture can consistently and reliably serve production traffic. This data-driven approach ensures that the SLOs are not just aspirational targets but are defensible and accurately reflect the user experience.
-->

只有在通过这种严格的资格审查程序证明自己稳定后，新架构才被认为 SLO-符合资格。随着持续资格测试的数据的出现，SRE 和平台工程师反复工作，以解决任何发现的边缘案例。一种建筑已经准备好一个 SLO，当这些测试产生的数据流稳定，表明该建筑能够持续可靠地服务于生产流量。这种数据驱动的方法确保 SLO 不仅仅是期望目标，而且是可辩驳的，准确地反映用户的经验。

<!-- English original
The concept of SLO eligibility introduces a healthy tension between velocity and reliability. As product lifecycle processes mature, new platforms become SLO-eligible faster and existing platforms can remain SLO-eligible for longer.
-->

SLO 资格的概念引入了速度和可靠性之间的健康紧张。随着产品生命周期过程的成熟，新平台变得 SLO-资格更快，现有平台可以保持 SLO-资格更长。

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
### Qualification of Candidate Models
-->

### 候选模型的验证

<!-- English original
Google’s model <a id="ref-id2795"></a>inference platform gates all new model submissions using an automated validation process that performs a series of checks, as shown in [Figure 20-2](#ref-ch20_fig02). These checks include verifying the model’s structure, ensuring all operations are compatible with the target serving binaries and hardware, and estimating baseline resource requirements. By catching incompatibilities or potential resource issues early, we can ensure smoother model rollouts, more predictable performance, and seamless transitions as new hardware generations are introduced. This pre-qualification gatekeeping is crucial for maintaining the stability and reliability of the ML serving infrastructure.
-->

Google 模型 <a id="ref-id2795"></a> 推论平台将所有新的模型提交都打开，使用自动验证程序进行一系列检查，如[图 20-2](#ref-ch20_fig02)所示。这些检查包括核查模型的结构，确保所有业务与目标服务二进制和硬件兼容，以及估计基线所需资源。通过及早抓住不兼容或潜在的资源问题，我们就能确保更平稳的模型推出，更可预测的性能，以及随着新硬件代代的引入而无缝的过渡。这种资格预审的门卫对维护 ML 服务基础设施的稳定性和可靠性至关重要。

<!-- English original
<a id="ref-ch20_fig02"></a>
![Diagram of an automated model lifecycle pipeline illustrating stages from development through testing, readiness checks, and deployment, emphasizing feedback and iteration for reliable model releases.](assets/sre2_2002.png)
-->

<a id="ref-ch20_fig02"></a>
![自动模型生命周期管道图，说明从开发到测试、准备状态检查和部署的阶段，强调反馈和迭代，以便可靠模型释放。](assets/sre2_2002.png)

<!-- English original
**Figure 20-2. Standardized, automated CI/CD flow for reliable model releases**
-->

**图 20-2. 标准化、自动化 CI/CD 用于可靠模型释放的流程**

<!-- English original
Model weight rollouts are the first change surface that comes to mind. Configuration changes may be nearly as important as the model weights themselves, providing parameters, preambles, and prompt templates that tailor the model to the feature it implements. All of these assets should be pushed progressively, by means of automation, while scanning for regressions using canary analysis techniques.
-->

模型重量的展开是第一个想到的变化表面。配置变化可能与模型本身加权几乎一样重要，提供了参数、序言和快速模板，使模型适合其执行的特性。所有这些资产都应通过自动化手段逐步推开，同时利用金丝雀分析技术扫描回归情况。

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### Performance and quality
-->

#### 性能与质量

<!-- English original
Beyond fundamental <a id="ref-id2796"></a>infrastructure compatibility, rigorous testing for both performance and quality regressions is essential before an ML model can be considered production-ready. Performance regression testing focuses on ensuring the model meets the service’s operational requirements. This involves subjecting the model to continuous benchmarking and load tests to measure key metrics such as serving latency, query throughput, and hardware accelerator resource utilization, including accelerator duty cycle (busy time) and high-bandwidth memory (HBM) utilization. SREs work to define and enforce performance standards, ensuring that new model versions or changes in the serving stack do not introduce regressions that could jeopardize SLOs or lead to inefficient resource utilization. Automated alerts and blocking criteria in the rollout process are often based on these performance metrics.
-->

除了基本的<a id="ref-id2796"></a>基础设施兼容性，在 ML 模型可以被视为生产准备之前，必须严格测试性能和质量回归。业绩回归测试的重点是确保该模型符合服务的业务要求。这涉及使模型持续进行基准和负载测试，以衡量关键衡量标准，如服务延迟，查询吞吐量，硬件加速器资源利用，包括加速器任务周期（繁忙时间）和高频带内存（HBM）利用情况。SRE 致力于定义和执行性能标准，确保新模型版本或服务堆栈的改变不会引入可能危及 SLO 或导致资源利用效率低下的回归。推出过程中的自动告警和阻断标准往往基于这些性能度量。

<!-- English original
Equally critical is <a id="ref-id2797"></a>quality regression testing, which assesses the model’s effectiveness and reliability in performing its intended task. This goes beyond just raw performance to evaluate the actual output of the model. A suite of evaluations is typically employed, designed to measure the model’s efficacy against core use cases. These evaluations aim to detect any degradation or drift in prediction accuracy, precision, recall, and fairness. The process often involves running the candidate model against golden datasets and human-rated examples, or conducting A/B tests (live experiments) by performing statistical comparisons of its [vectorized](https://oreil.ly/EfaKl) outputs to the current production model. Significant deviations in quality metrics can block a release, triggering further investigation into the model’s training data or underlying layers in the stack.
-->

同样重要的是<a id="ref-id2797"></a>质量回归测试，该测试评估了模型在履行其预定任务方面的有效性和可靠性。这不仅仅是原始性能来评价模型的实际产出。通常采用一套评价办法，用来衡量该模式相对于核心使用案例的功效。这些评价旨在发现预测准确性、准确性、回顾性和公正性方面的任何退化或漂移。这一过程往往涉及对照金色数据集和人标榜的范例运行候选模型，或者通过对其[矢量化](https://oreil.ly/EfaKl)产出与当前生产模型进行统计比较来进行 A/B 测试（活实验）。质量衡量标准的重大偏差可以阻止发布，从而引发对该模型的培训数据或堆积层的深层的进一步调查。

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### Model lifecycle
-->

#### 模型生命周期

<!-- English original
ML model qualification <a id="ref-id2798"></a>must be integrated across the entire model lifecycle (from development to deprecation) and all serving stack layers. This requires checks at the hardware, infrastructure, model serving inference, and application layers. Application-level evals are paramount because the true impact and correctness of a model can often only be assessed within the context of the product and business logic it influences. This involves simulating real user interactions and measuring the impact on the user journey trajectory and proximity to the expected result, not just raw model output quality.
-->

ML 模型资格<a id="ref-id2798"></a>必须在整个模型生命周期（从开发到贬值）和所有服务堆栈层中整合。这需要检查硬件、基础设施、模型的推论和应用层。应用级的 evals 是至高无上，因为一个模型的真正影响和正确性往往只能在它所影响的产品和业务逻辑的背景下进行评估。这涉及模拟真正的用户互动，衡量对用户行程轨迹的影响和与预期成果的接近程度，而不仅仅是原始模型输出质量。

<!-- English original
Given the complexity and multifaceted nature of these evaluations, automation and standardization are key to achieving reliable and efficient model lifecycle management. SREs champion the adoption of platforms and tools that aim to orchestrate and automate the end-to-end process of deploying and managing models. This includes versioning, qualification, and integration with safe, progressive rollout strategies such as canary analysis. By standardizing the qualification checks and automating their execution as part of a CI/CD pipeline for models, teams can reduce manual toil, minimize human error, and ensure that all models meet production readiness standards before being exposed to users. This systematic approach enables continuous validation and allows for faster, more reliable updates.
-->

鉴于这些评价的复杂性和多面性，自动化和标准化是实现可靠和高效的生命周期模式管理的关键。SRE 倡导采用旨在协调并实现端到端部署和管理模型过程自动化的平台和工具。这包括版本、资格和与金丝雀分析等安全、渐进式发布战略相结合。通过规范资格检查，并将执行自动化作为模型的 CI/CD 管道的一部分，队伍可以减少手动琐务，尽量减少人为错误，确保所有模型在接触用户之前达到生产准备标准。这种系统化的方法能够持续验证，并能够更快，更可靠的更新。

<!-- English original
Unfortunately, some organizations push back on the structure and requirements of formal <a id="ref-id2799"></a>lifecycle management for models, believing that process and infrastructure will slow experimentation, innovation, and launch velocity. While this can be true during the development and adoption phases of model lifecycle management tools, what we see in production is that these tools introduce effective controls that improve confidence in CI/CD and drive significant increases in research and launch velocity beyond what can be realized otherwise. Boundaries catch problems early and deliver actionable feedback to model developers immediately, rather than letting bugs sit latently in production.
-->

遗憾的是，一些组织在正式<a id="ref-id2799"></a>模型生命周期管理的结构和要求上推后，认为过程和基础设施将减缓实验、创新和发布速度。虽然在模型生命周期管理工具的开发和采用阶段，这种情况是真实的，但我们在生产过程中看到的是，这些工具引入了有效的控制，提高了对 CI/CD 的信心，并促使研究和发布速度大大加快，超出了本来可以实现的范围。边界及早抓住问题，立即向模型开发者提供可操作的反馈，而不是让虫子潜伏在生产中。

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
### AI Workflow Evaluation
-->

### AI 工作流评估

<!-- English original
The advent of complex, agentic<a id="ref-id2800"></a> workflows—where multiple ML models, tools, or knowledge sources interact in sequence or in parallel to achieve a higher-level goal—introduces significant new qualification challenges. Unlike single-model systems, the behavior of an agentic system is determined not only by the quality of its individual components but also by the dynamics of their interactions. Emergent behaviors, cascading failures, or unpredictable outcomes can arise from the interplay between models, making traditional model-centric qualification methods insufficient. Qualifying these systems requires a more holistic approach, focusing on the end-to-end reliability and effectiveness of the entire workflow.
-->

复杂、代理<a id="ref-id2800"></a>工作流程的出现——其中多个 ML 模式、工具或知识来源以顺序或平行方式相互作用，以实现更高层次的目标——引来了重大的新的资格要求挑战。与单模型系统不同，一个代理系统的行为不仅取决于其单个组件的质量，而且还取决于其相互作用的动态。刚出现的行为，连锁失败，或无法预测的结果，可能源于模型之间的相互作用，使得传统的以模型为中心的资格方法不足。对这些系统进行资格认证需要采取一种更加整体的方法，侧重于整个工作流程的端到端可靠性和有效性。

<!-- English original
SREs are <a id="ref-id2801"></a>adapting and developing new practices to address the qualification needs of these sophisticated systems. Unlike standard model quality evaluation—which typically measures the safety or accuracy of a single, isolated output against a static dataset—qualifying an agent requires evaluating dynamic execution loops. This often involves designing scenario-based tests in which the entire agentic workflow is evaluated against realistic use cases and potential edge cases. Instead of just measuring model accuracy, these tests assess the success rate, robustness, and safety of overall task completion: for example, measuring whether an agent can correctly formulate a multistep plan and successfully resolve the user’s request without taking unauthorized or destructive actions. Sophisticated evaluation frameworks are needed to capture the nuances of these interactions, potentially involving simulations, human-in-the-loop evaluations, or comparisons against baseline behaviors. Ensuring the predictability, controllability, and safe operation of agentic systems requires a shift toward qualifying the system’s behavior as a whole, a new frontier for production AI reliability.
-->

SRE 是<a id="ref-id2801"></a>为满足这些复杂系统的资格要求而调整和开发的新做法。标准模型质量评价通常对照静态数据集衡量单一孤立产出的安全性或准确性，而不同，要对智能体进行资格审查，就需要评价动态执行循环。这往往涉及设计基于情景的测试，根据现实的使用案例和潜在的边缘案例，对整个智能体工作流程进行评估。这些测试不仅衡量模型的准确性，还评估了完成总体任务的成功率、稳健性和安全性：例如，衡量一个智能体是否能够正确制定多步骤计划，并在不采取未经授权或破坏性行动的情况下成功解决用户的要求。需要制定精密的评价框架，以掌握这些相互作用的细微差别，可能涉及模拟、人与人之间的即时评价，或与基线行为进行比较。确保智能体系统的可预测性、可控性和安全运行需要转变，以对系统的整体行为进行定性，这是生产 AI 的一个新前沿。

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
## Utilization, Efficiency, and Capacity Planning
-->

## 利用率、效率与容量规划

<!-- English original
AI accelerators <a id="ref-id2802"></a><a id="ref-id2803"></a>are currently a highly sought-after and constrained compute resource. While traditional cluster management systems often make standard compute resources feel effectively unlimited, AI accelerators—such as GPUs and TPUs—operate under a different economic and physical reality. They are expensive, subject to supply chain volatility, and have rigorous power and cooling requirements.
-->

AI 加速器 <a id="ref-id2802"></a> <a id="ref-id2803"></a> 目前是一个高度追求和受限的计算资源。虽然传统的集群管理系统往往使标准计算资源感到无限制，但 AI 加速器——如 GPUs 和 TPUs——在不同的经济和物理现实下运作。价格昂贵，易受供应链波动的影响，而且有严格的电力和冷却要求。

<!-- English original
Given these constraints, capacity planning for AI is significantly more critical than for traditional products. The scarcity of resources forces a reevaluation of standard SRE practices; for example, the traditional *N* + 1 capacity provisioning model may be cost-prohibitive in an AI context, leading to the introduction of products without strict availability guarantees. Furthermore, estimating demand is fraught with difficulty. Determining the TPU capacity required per query per second (QPS) is challenging for new features, particularly when a single user query may fan out to trigger multiple models or safety checks.
-->

鉴于这些制约因素，容量规划对 AI 来说，比对传统产品来说，要重要得多。资源稀缺迫使对标准 SRE 做法进行重新评估；例如，传统的*N*+1 容量提供模式在 AI 背景下可能具有成本禁令，导致产品引进而无严格可用性保障。此外，估计需求也充满困难。确定每秒 TPU 个查询所需的容量（QPS）对于新功能来说是挑战性的，特别是当一个用户的查询可能会被扇动，引发多个模型或安全检查时。

<!-- English original
Delivery timelines for accelerators are uncertain, so their allocation to any particular use becomes a matter of business priority rather than a technical challenge. Running out means errors or unacceptable latency. There is also the complexity of keeping up with new hardware releases, which change the cost profile and lead to rebalancing against utilization goals.
-->

加速器的交付时间表不确定，因此分配给任何特定用途都成为商业优先事项，而不是技术挑战。退出意味着错误或不可接受的延迟。与新的硬件发行保持同步也十分复杂，这改变了成本概况，导致根据利用目标重新平衡。

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
### Accelerator Utilization and the Loss Framework
-->

### 加速器利用率与损耗分析框架

<!-- English original
While the ultimate goal is <a id="ref-cappln_acchrdw_ume"></a>business efficiency, this is often difficult to quantify directly. Instead, we use accelerator utilization as a proxy metric. Roughly defined as the duty cycle, this metric can be aggregated across all accelerators a product uses. As an example, the target metric may be measured at the 95th percentile over a week (7d95 occupancy). However, relying solely on utilization can incentivize unproductive busy work. To counter this, we employ a loss analysis framework.
-->

虽然最终目标是<a id="ref-cappln_acchrdw_ume"></a>业务效率，但往往难以直接量化。相反，我们使用加速器作为代用衡量标准。大致上被定义为值班周期，这一衡量尺度可以被聚合到产品使用的所有加速器中。例如，目标指标可在一周内以 95%（7d95）衡量。然而，仅仅依靠利用就可以刺激非生产性的繁忙工作。为了解决这一问题，我们采用了损失分析框架。

<!-- English original
In our capacity model, we begin with a theoretical baseline of 100% utilization. We then characterize any deviation from this baseline as a loss. By categorizing these losses, we can identify which are unavoidable and which can be mitigated through engineering investment. We generally categorize these into six primary losses, described in the following sections.
-->

在我们的能力模式中，我们首先从 100%的利用率的理论基线开始。然后，我们将偏离这一基线的任何情况定性为损失。通过对这些损失进行分类，我们可以确定哪些损失是不可避免的，哪些损失可以通过工程投资来减轻。我们一般将这些损失分为六大损失，以下各节对此作了说明。

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
#### Max utilization loss
-->

#### 最大利用率损失

<!-- English original
Machine learning <a id="ref-met_buseff"></a>models cannot effectively be served at 100% utilization across all available hardware resources without incurring significant inference errors or latency spikes. The exact “safe” ceiling varies widely by model and configuration: real-time inference with strict latency SLOs might hit a queueing bottleneck at 50% utilization, whereas asynchronous batch processing can safely be pushed closer to 90%. This large variance is driven by a combination of operational trade-offs and physical limits: strict latency SLOs require smaller, less efficient batch sizes; autoregressive decoding in generative models is inherently bound by memory bandwidth rather than pure compute; and large models introduce unavoidable inter-chip communication and host-level I/O bottlenecks. The gap between this ceiling and 100% is the max utilization loss.
-->

机器学习 <a id="ref-met_buseff"></a> 模型无法在不发生重大推论错误或延迟突起的情况下，在所有可用的硬件资源 100%地得到利用。准确的“安全”上限因模型和配置而有很大差异：严格地进行实时推论延迟 SLO 可能会在 50%的利用率下碰到排队瓶颈，而同步批量处理则可以安全地推近 90%。这种巨大的差异是由操作权衡和物理限制相结合驱动的：严格的延迟 SLO 需要较小，效率较低的批量尺寸；基因模型中的自旋解码本质上受内存带宽而不是纯计算的约束；大型模型引入不可避免的芯片间通信以及主机级 I/O 瓶颈。这一上限与 100%之间的差距是最大利用率损失。

<!-- English original
The recommended solution to minimize the max utilization loss is to frequently load-test key models with representative traffic. Implementing a redline canary—a subset of production instances pushed to failure—helps identify the true breaking point. Ideally, automate this within the CI/CD process to detect regressions in new model releases.
-->

建议的尽量减少最大利用率损失的解决办法是经常对具有代表性的载荷关键模型进行测试。使用红线金丝雀——被推向失败的生产实例的子集——帮助确定真正的断点。理想的情况是，在 CI/CD 进程范围内实现此自动化，以检测新模型释放中的回归。

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
#### Unrealized demand loss
-->

#### 未满足需求造成的损失

<!-- English original
We typically provision model deployment based on forecasted demand. However, if a feature launch is delayed or user adoption ramps up slower than predicted, the result is “launch buffers” and overprovisioned capacity.
-->

我们一般都根据预测的需求提供部署。然而，如果一个特性发布被推迟，或者用户的采用速度比预期的慢，结果是“发布缓冲”和超限能力。

<!-- English original
Recommended solutions include:
-->

建议的解决办法包括：

<!-- English original
**Preemptible workloads**
-->

**无法应付的工作量**

<!-- English original
Use unlaunched or buffer capacity for valuable but interruptible work such as model training, evaluations, or batch processing.
-->

利用未启动或缓冲能力，开展宝贵但中断的工作，如示范培训、评价或批处理。

<!-- English original
**Pooled capacity**
-->

**汇集能力**

<!-- English original
Unlock unused capacity for use by other teams (mutual benefit) rather than hoarding it within a specific product silo.
-->

解锁未使用的容量，供其他团队使用（互益），而不是将它囤积在一个特定的产品仓内。

<!-- English original
**Step-wise growth**
-->

**逐步增长**

<!-- English original
Provision capacity in steps aligned with the actual launch ramp, rather than 100% up front.
-->

提供能力与实际发布坡道一致，而不是在前方 100%。

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
#### Redundancy (N + 1) loss
-->

#### 冗余（N + 1）损失

<!-- English original
To ensure reliability, SREs traditionally provision systems with *N* + 1 redundancy, allowing the largest isolated failure domain to go down while still serving full demand. For massive AI workloads, this idle redundancy is exceptionally expensive.
-->

为了确保可靠性，SRE 传统上提供系统带有*N*+1 冗余，允许最大的孤立故障域在仍服务于全需求的同时下沉。对于大规模 AI 的工作量，这种闲置冗余是特别昂贵的。

<!-- English original
Recommended solutions include:
-->

建议的解决办法包括：

<!-- English original
**Smaller failure domains**
-->

**较小的故障域**

<!-- English original
Using a greater *N* reduces the percentage overhead of the +1. However, it also increases the risk of losing more than one failure domain.
-->

使用更大的*N* 减少了+1 的间接费用百分比。然而，这也增加了失去一个以上故障域的风险。

<!-- English original
**Scope reduction**
-->

**缩小范围**

<!-- English original
Limit the scope of the redundancy requirements to applicable workload criticality or user class.
-->

将冗余要求的范围限制在适用的工作量临界值或用户类别。

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
#### Disaggregation imbalance loss
-->

#### 解耦后分配不均造成的损失

<!-- English original
In advanced model serving architectures such as disaggregated model serving, the prefill (prompt processing) and decode (token generation) phases are scaled independently. While this usually yields better performance than interleaved serving, improper balancing of these stages relative to the traffic mix leads to bottlenecks and stranded capacity.
-->

在高级模式服务架构中，如分类模式服务，预填（即时处理）和解码（token 生成）阶段是独立缩放的。虽然这通常比互换服务产生更好的业绩，但与交通组合相比，这些阶段的平衡不当，导致瓶颈和能力受困。

<!-- English original
The recommended solution is to continuously monitor production bottlenecks and adjust the ratio of prefill to decode servers. Verify these ratios via load testing with representative traffic mixes.
-->

建议的解决方案是持续监控生产瓶颈，调整预填与解码服务器的比例。通过采用有代表性的交通组合进行载荷测试来验证这些比率。

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
#### Load-balancing loss
-->

#### 负载均衡损失

<!-- English original
Even with sufficient aggregate capacity, deficient load balancing can lead to “hot spots” where some replicas are overwhelmed while others sit idle. This is particularly acute in AI inference, where request costs are highly nonuniform (varying significantly by prompt length and decoding steps). Additionally, generative AI serving relies heavily on key-value (KV) caches—memory structures that store conversational history or shared prompt prefixes to avoid recomputing tokens. This introduces a strict tension between routing for cache locality and routing for even compute distribution. Simple algorithms like Round Robin fail to account for this variance, forcing the fleet to overprovision to accommodate the hottest replicas.
-->

即使具备足够的总容量，不足负载均衡仍会导致“热点”，一些复制品被压住，而另一些则闲置。这在 AI 推论中尤为严重，因为请求成本高度不统一（由于快速长度和解码步骤而变化很大）。此外，基因 AI 服务在很大程度上依赖于密钥值（KV）缓存——存储对话历史或共享的即时前缀的记忆结构，以避免重现符号。这在缓存位置的路由和甚至计算分布的路由之间造成了严格的矛盾。圆罗宾这样的简单算法未能解释这种差异，迫使舰队过度供應，以容纳最热的复制品。

<!-- English original
Recommended solutions include:
-->

建议的解决办法包括：

<!-- English original
**Advanced algorithms**
-->

**高级算法**

<!-- English original
Move away from Round Robin toward dynamic algorithms such as Least-Loaded or Peak Exponential Weighted Moving Average (EWMA) that account for current server load.
-->

远离 Robin 回合向动态算法，如计算当前服务器负载的最小减速或峰值度加权移动平均值（EWMA）。

<!-- English original
**Cost-aware routing**
-->

**成本意识路线**

<!-- English original
Implement load balancers that inspect request characteristics (e.g., input token count) to predict cost and distribute heavy queries more intelligently.
-->

执行负载均衡，检查请求特性（如输入符数），以预测成本，更明智地分配重质查询。

<!-- English original
**Global traffic shaping**
-->

**全球交通格局**

<!-- English original
Use global load balancers to smooth out regional traffic imbalances, shifting load to underutilized regions when latency budgets allow.
-->

利用全球负载均衡来平息区域交通不平衡，在延迟预算允许时将负荷转移到利用不足的地区。

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
#### Fragmentation loss
-->

#### 碎片化损失

<!-- English original
Every LLM has a minimum serving footprint. A single large instance is generally more efficient than several fragmented smaller ones. However, large foundation models often have a massive minimum footprint (e.g., 100 chips per cluster). If two products (say, Gmail and Chat) deploy the same model separately but neither fully utilizes it, the leftover capacity in each deployment is wasted.
-->

每大语言模型个都有最小的服役足迹。一个大型案例一般比几个分散的小型案例更有效。然而，大型基础模型往往具有巨大的最小足迹（例如每组 100 个芯片）。如果两个产品（例如 Gmail 和 Chat）分别部署同一型号，但两者都不充分利用，则每个型号的剩余能力部署就被浪费了。

<!-- English original
Recommended solutions include:
-->

建议的解决办法包括：

<!-- English original
**Model consolidation**
-->

**模式合并**

<!-- English original
Limit the number of unique model variants deployed in production.
-->

限制在生产中部署的独特型号变体的数量。

<!-- English original
**Prompt engineering over fine-tuning**
-->

**快速工程超微调**

<!-- English original
Encourage the use of system prompts to customize a single general model for multiple use cases, rather than deploying separate specialized models for every feature.
-->

鼓励使用系统提示器定制一个用于多种使用案例的单一通用模型，而不是为每个功能分别部署专门的模型。

<!-- English original
**Multitenant serving**
-->

**服务人员**

<!-- English original
Explore sharing model deployments across different products to avoid fragmentation<a id="ref-id2804"></a><a id="ref-id2805"></a><a id="ref-id2806"></a> at the infrastructure level.
-->

探索不同产品共享模式部署，避免在基础设施层面出现碎裂<a id="ref-id2804"></a> <a id="ref-id2805"></a> <a id="ref-id2806"></a>。

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Centralized Fleet Management to Enable Agility
-->

### 通过集中管理集群提高敏捷性

<!-- English original
Managing a large <a id="ref-id2807"></a><a id="ref-id2808"></a>fleet of diverse accelerators distributed across various teams and product areas can lead to significant inefficiencies, including stranded resources and an inability to shift capacity to where it’s most needed. Implementing a centralized fleet management strategy allows for the creation of large, shared pools of accelerator capacity. Pooling resources enhances statistical multiplexing effects, smoothing out peak demands from individual users and improving overall fleet utilization.
-->

管理一支庞大的<a id="ref-id2807"></a><a id="ref-id2808"></a> 分散在各团队和产品领域的各种加速器车队，可能导致效率低下，包括资源被困，无法将能力转移到最需要的地方。实施集中车队管理战略，可以建立大型共享加速器能力库。汇集资源可增强统计多重效应，平滑个别用户的高峰需求，提高车队的总体利用率。

<!-- English original
This shared model, often managed by a central function, enables more agile resource allocation, allowing capacity to be dynamically shifted to areas with the highest impact or most pressing needs. This approach breaks down silos and ensures that expensive hardware is not sitting idle in one part of the organization while another is starved of resources.
-->

这种共同模式往往由中心职能管理，能够更灵活地分配资源，使能力能够动态地转移到影响最大或最迫切需要的领域。这种做法打破了各自为政的阵营，确保昂贵的硬件不会在组织的一个部分闲置，而另一个部分则缺乏资源。

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Accelerator Hardware Fungibility
-->

### 加速器硬件的可替代性

<!-- English original
The AI hardware <a id="ref-acchrdw_fngblt"></a><a id="ref-hdwr_fng"></a>landscape is characterized by the rapid evolution of accelerator generations and diverse architectures. Tightly coupling ML workloads to specific hardware types and generations involves a trade-off between the time-consuming, largely manual work required to optimize for a given platform and the flexibility this approach grants in terms of capacity planning and scheduling.
-->

AI 硬件 <a id="ref-acchrdw_fngblt"></a> <a id="ref-hdwr_fng"></a> 景观的特点是加速器世代的快速演变和各种建筑。紧密结合 ML 与特定硬件类型和代数的工作量，涉及在为优化特定平台而需要花费的时间，主要是人工工作与这种方法给予容量规划和排期的灵活性之间权衡。

<!-- English original
Hardware fungibility aims to abstract away the specifics of the underlying accelerator, allowing workloads to run seamlessly across different types (TPU versus GPU) and generations. This decoupling is crucial for:
-->

硬件可互换性旨在抽象出基础加速器的具体内容，使工作量能够无缝地贯穿于不同类型（TPU 对 GPU）和代代之间。脱钩对于：

<!-- English original
**Supply chain resilience**
-->

**供应链 韧性**

<!-- English original
It reduces dependence on a single type of chip.
-->

它能减少对单一类型芯片的依赖。

<!-- English original
**Cost optimization**
-->

**成本优化**

<!-- English original
It enables opportunistic scheduling on the most cost-effective hardware available. Accelerator flexibility also improves your negotiating position and reduces costs overall.
-->

它使得能够根据现有最具有成本效益的硬件进行机会性安排。加速器的灵活性也改善了你的谈判地位，并总体降低了成本。

<!-- English original
**Improved schedulability**
-->

**改进了时间安排**

<!-- English original
This increases the pool of available resources for any given job.
-->

这增加了任何特定工作的可用资源。

<!-- English original
**Simplified capacity planning**
-->

**简化 容量规划**

<!-- English original
This allows planning based on aggregate compute needs rather than specific hardware.
-->

这样就可以根据总计算需要而不是特定的硬件来进行规划。

<!-- English original
Achieving fungibility requires either software abstractions and compiler support, or a dedicated team to implement platform-specific, high-performance kernels for each target accelerator. Technologies like XLA play a vital role by compiling ML models to run efficiently across various hardware configurations. Platform-level initiatives to standardize datacenter infrastructure, power, and cooling also contribute to making hardware<a id="ref-id2809"></a><a id="ref-id2810"></a> more interchangeable.
-->

实现可互换性需要软件抽象和编译器支持，或者需要专门团队来为每个目标加速器执行针对平台的，高性能的内核。诸如 XLA 的技术通过汇编 ML 模型来高效地运行于各种硬件配置，从而发挥至关重要的作用。平台层面的标准化数据中心基础设施、电力和冷却的举措也有助于使硬件<a id="ref-id2809"></a><a id="ref-id2810"></a>更可互换。

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### Automating Capacity Planning
-->

### 容量规划自动化

<!-- English original
Manual capacity <a id="ref-id2811"></a><a id="ref-id2812"></a>planning for LLMs can become untenable as the system scales up.
-->

手动容量 <a id="ref-id2811"></a> <a id="ref-id2812"></a> 规划大语言模型可以随着系统规模的扩大而变得难以维持。

<!-- English original
A possible approach is to instrument the inference engine to report cost per query. Capacity automation then projects organic demand (the natural, gradual growth of existing traffic), and adds in planned inorganic launches (step-function increases driven by new features, model upgrades, or onboarding large tenants). The automation then proposes a capacity deployment plan based on these inputs. To estimate the expected inorganic growth from new features, we track the capacity usage of servers running small-percentage experiments for a feature and extrapolate the cost to a full deployment. This automation ([Figure 20-3](#ref-ch20_fig03)) handles medium-term sizing (baseline capacity), while autoscaling manages short-term spikes.
-->

一种可能的办法是，将推论引擎仪器用于报告每次查询的费用。然后能力自动化预测有机需求（现有交通的自然和逐步增长），并增加计划无机发布（由新特性驱动的步态功能增加、模型升级或大型租户登机）。然后自动化根据这些投入提出能力部署计划。为了估计从新特性中预期的无机增长，我们追踪运行一个特性的小型试验服务器的能力使用情况，并推断成本为全部部署。这种自动化（[图 20-3](#ref-ch20_fig03)）处理中期的缩放（基线容量），而自动缩放则管理短期的悬浮。

<!-- English original
<a id="ref-ch20_fig03"></a>
![Diagram illustrating the flow of capacity planning, showing the interaction between organic and inorganic demand, order accelerators, allocation processes, and production endpoints.](assets/sre2_2003.png)
-->

<a id="ref-ch20_fig03"></a>
![图表说明容量规划的流，显示有机与无机需求，顺序加速器，分配过程，以及生产终点之间的相互作用。](assets/sre2_2003.png)

<!-- English original
**Figure 20-3. Automating capacity planning**
-->

**图 20-3. 自动化容量规划**

<!-- English original
<a id="ref-ch20_scheduling_primitives"></a>
-->

<a id="ref-ch20_scheduling_primitives"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
### Scheduling Primitives
-->

### 调度原语

<!-- English original
Traditional <a id="ref-acchrdw_schd"></a><a id="ref-mlwrkld_shdlr_ftrs"></a><a id="ref-schdlrs_mlwrklds"></a>schedulers designed for CPU-based workloads often lack the necessary primitives to efficiently manage ML accelerator resources, leading to poor bin packing and low utilization.<sup><a id="ref-id2813-marker"></a>[12](#ref-id2813)</sup> ML workloads have unique characteristics that necessitate specialized scheduling features. Some of the most relevant are:
-->

<a id="ref-acchrdw_schd"></a> <a id="ref-mlwrkld_shdlr_ftrs"></a> <a id="ref-schdlrs_mlwrklds"></a> 为 CPU- 设计的传统排程器往往缺乏必要的原始设备来有效管理 ML 加速器资源，导致本件包装差，利用率低。 <sup><a id="ref-id2813-marker"></a>[12](#ref-id2813)</sup> ML 工作量具有独特的特点，需要专门的排程功能。其中一些最相关是：

<!-- English original
**Topology-aware scheduling**
-->

**地形意识排程**

<!-- English original
Many large-scale training jobs require a specific network topology between accelerator chips—for example, TPU slices connected via high-speed inter-chip interconnect (ICI) links. The scheduler must understand these topology constraints to place jobs on a set of machines that meet the necessary requirements.
-->

许多大规模训练工作需要加速芯片之间特定的网络地形——例如 TPU 片通过高速芯片间连接（ICI）连接。排程员必须理解这些地形限制，才能将工作安排在一套符合必要要求的机器上。

<!-- English original
**Gang scheduling**
-->

**帮派排程**

<!-- English original
For tightly coupled distributed training jobs, all tasks must be scheduled simultaneously.
-->

对于紧密结合的分布式培训工作，所有任务必须同时安排。

<!-- English original
**Goodput-aware scheduling**
-->

**了解好数据调度**

<!-- English original
The scheduler prioritizes jobs based on their progress and likelihood of completion, especially in environments with frequent preemptions and high workload contention.
-->

排期员根据工作的进展和完成的可能性确定工作的优先次序，特别是在经常出现先发制人和工作量争议大的环境中。

<!-- English original
**Accelerator topology defragmentation**
-->

**加速地形分解**

<!-- English original
The scheduler actively manages job placement to keep large groups of contiguous accelerators available for large-model <a id="ref-id2814"></a><a id="ref-id2815"></a> <a id="ref-id2816"></a>training and inference.
-->

排程员积极管理职位安排，让大量毗连的加速器可供大模组<a id="ref-id2814"></a><a id="ref-id2815"></a><a id="ref-id2816"></a>培训和推论使用。

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
### Job-Specific Optimizations
-->

### 针对特定作业的优化

<!-- English original
Beyond general fleet <a id="ref-id2817"></a><a id="ref-id2818"></a>and scheduling efficiencies, significant gains can be realized by optimizing how individual ML jobs are structured and run.
-->

除了普通车队<a id="ref-id2817"></a><a id="ref-id2818"></a>和排程效率之外，可以通过优化个人 ML 工作的结构和运行方式，实现显著收益。

<!-- English original
Bin packing multiple models from the same serving unit can dramatically improve accelerator utilization, particularly for inference workloads where individual models may not have enough traffic to fully saturate the hardware. This requires effective resource isolation between models,<sup><a id="ref-id2819-marker"></a>[13](#ref-id2819)</sup> intelligent bin packing of models within a server based on their resource footprints (HBM, compute), and the dynamic loading and unloading of models.
-->

同一服务单元的 Bin 包装多个模型可以大大改善加速器的利用，特别是推论工作量，因为单个模型可能没有足够的流量来充分饱和硬件。这需要在模型之间有效实现资源隔离<sup><a id="ref-id2819-marker"></a>[13](#ref-id2819)</sup> 智能化的在服务器内基于其资源足迹的模型的本包装（HBM，计算），以及模型的动态装载和卸载。

<!-- English original
ML accelerator fleets may run a mix of production-critical jobs and lower-priority workloads, for example running training and research jobs in the spare capacity left by occasional dips in serving demand. Effective preemption mechanisms are essential to ensure high-priority jobs can access resources when needed. For long-running training jobs, preemption must be paired with frequent and efficient checkpointing to minimize lost work. The ability to quickly save and restore state is crucial for maintaining high fleet productivity.
-->

ML 加速器车队可能同时从事生产关键工作和较低优先的工作量，例如，在服务需求偶尔减少而留下的剩余能力中，进行培训和研究。有效的先发制人机制对于确保高度优先的工作在需要时能够获得资源至关重要。对于长期的培训工作，先发制人必须同时进行频繁有效的检查，以尽量减少工作损失。快速保存和恢复状态的能力对于保持高船队生产力至关重要。

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
## Energy Consumption and Sustainability
-->

## 能源消耗与可持续性

<!-- English original
The energy<a id="ref-aiinf_eccons"></a><a id="ref-enrgcons_aiinfr"></a> demands of AI infrastructure represent a real challenge to our industry. This is not a peripheral concern for SRE; it sits at the intersection of capacity planning, infrastructure design, and the physical limits of the electrical grid itself. Addressing it requires us to rethink long-standing assumptions about how we provision, operate, and optimize our datacenters. This challenge also presents an opportunity: by leveraging the inherent flexibility of AI workloads, SREs should include demand response capabilities in capacity plans to make the entire grid safer.<sup><a id="ref-id2820-marker"></a>[14](#ref-id2820)</sup> This section examines how the energy landscape has shifted, the techniques we use to manage power responsibly as a first-class resource constraint, and the safety mechanisms required to prevent failures when consumption outpaces capacity.
-->

能量<a id="ref-aiinf_eccons"></a><a id="ref-enrgcons_aiinfr"></a>需求 AI 基础设施是对我们工业的一个真正挑战。这不是一个边缘问题 SRE；它坐落在容量规划的交汇处，基础设施设计，以及电网本身的物理极限。解决这个问题需要我们重新考虑关于我们如何提供、运作和优化数据中心的长期假设。这一挑战也带来了机遇，利用 AI 工作量的内在灵活性，SRE 应在能力计划中包括需求响应能力，以使整个电网更加安全。<sup><a id="ref-id2820-marker"></a>[14](#ref-id2820)</sup> 本节审查能源环境如何发生变化。，以负责的方式管理电力的技术作为一种一流的资源制约，以及防止在消费超过能力时发生故障所需的安全机制。

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
### Shifting Landscape
-->

### 不断变化的格局

<!-- English original
Datacenter power consumption patterns have changed drastically to accommodate the increasing focus on ML workloads. While energy was previously plentiful relative to other system bottlenecks, it has now become a bottleneck itself. The reason for this is twofold: on a per-machine level, each machine contains more chips, and each chip draws more power. A typical ML machine has upwards of 3× higher power consumption than a CPU-only machine.
-->

数据中心电力消耗模式发生了巨大变化，以适应日益关注 ML 工作量。虽然能源以前与其他系统瓶颈相比是丰厚的，但现在已成为瓶颈本身。其原因有二：每台机级，每台机内都包含更多的芯片，每台芯片都吸引更多的动力。典型的 ML 机的功耗比 CPU-机的功耗高 3×以上。

<!-- English original
ML machines have stringent colocation requirements. A classical CPU-only serving workload can make progress independently of the presence of other machines. The smallest unit of fungibility is one machine. An ML training workload, however, can only proceed when all of its required machines are present on the same network, or at least within very close proximity. Its smallest unit of fungibility is much larger, often on the order of thousands of machines. This typically means thousands of machines, all of which need to be located on the same electrical grid. Assuming a workload requires 1,000 machines, this means the minimally useful energy footprint is roughly 3,000 times higher (3× higher consumption × 1,000 machines) than that of a classical CPU workload. Datacenter designs grow larger to accommodate this increased energy need.
-->

ML 机器有严格的合用同一地点要求。一个古典 CPU- 只有服务工作量才能独立于其他机器的存在而取得进步。可互换性最小的单位是一台机器。ML 然而，只有当其所需的所有机器都在同一网络上，或者至少是在非常近的距离内，培训工作量才能继续进行。它最小的可互换性单位要大得多，常常在数千台机器的顺序上。这一般意味着数千台机器，所有机器都需要位于同一个电网上。假设工作量需要 1000 台机器，这意味着最小的有用能量足迹大约比经典 CPU 的工作量高出 3000 倍（3×高消耗×1000 台机器）。数据中心设计规模越来越大，以适应这种增加的能源需求。

<!-- English original
Usage patterns also differ. While serving CPU workloads usually follows a daily peak-and-trough pattern, ML training workload usage is more like a massive square wave, with power fluctuations in the 10s of megawatts and near-instantaneous ramp speeds.<sup><a id="ref-id2821-marker"></a>[15](#ref-id2821)</sup> Sudden power consumption increases and decreases can have drastic impacts, such as reducing the lifespan of TPUs or GPUs due to constant thermal fluctuations and damaging rack and datacenter equipment. Outside the datacenter, the grid and utilities can be affected as well. Large energy consumers have long had interruptible power agreements in place with suppliers. Creating a demand response plan is thus a critical part of planning for large datacenters, the power grid, and energy generation in order to reduce costly infrastructure investment, alleviate transmission congestion, enhance operational reliability, and support decarbonization goals.<sup><a id="ref-id2822-marker"></a>[16](#ref-id2822)</sup> To learn more about Google’s <a id="ref-id2823"></a>sustainability efforts in these and other areas, follow [Google Sustainability](https://sustainability.google).
-->

使用模式也有所不同。CPU 工作时，工作量通常遵循每日高峰和槽式，ML 训练工作量的使用更像是大浪的平面，电力波动在 10s 兆瓦和近瞬间坡道速度。<sup><a id="ref-id2821-marker"></a>[15](#ref-id2821)</sup> 电力消耗的突然增加和减少可产生剧烈影响。，例如，由于恒热波动和损坏的机架和数据中心设备，使 TPUs 或 GPUs 的寿命缩短。在数据中心之外，电网和公用事业也可能受到影响。大型能源消费者长期以来一直与供应商签订中断供电协议。因此，制定需求应对计划是规划大型数据中心的关键部分，电网，和能源的产生，以减少昂贵的基础设施投资，缓解传输拥堵，提高业务可靠性，并支持去碳化目标。<sup><a id="ref-id2822-marker"></a>[16](#ref-id2822)</sup>来了解更多 Google 其数<a id="ref-id2823"></a>这些领域和其他领域的可持续努力，跟着[Google 可持续性](https://sustainability.google)。

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
### Power Oversubscription
-->

### 电力超额订配

<!-- English original
With energy emerging <a id="ref-id2824"></a>as a bottleneck across hardware and software systems, traditional optimization strategies must evolve. The general principle is to oversubscribe energy capacity in relation to physical machines.
-->

随着能源的出现<a id="ref-id2824"></a>成为跨越硬件和软件系统的瓶颈，传统优化战略必须不断演变。一般原则是，在物理机器方面，过度地购买能量能力。

<!-- English original
To better understand what this means in practice, let’s consider an analogy. Selling 105 tickets for a flight with only 100 seats is analogous to provisioning 105 machines when the available power capacity can only support 100. Passengers who do not show up due to unforeseen delays or last-minute emergencies are akin to underutilized machines, resulting in lower-than-expected power consumption.
-->

更清楚这在实践中意味着什么，出售 105 张仅 100 个座位的机票，类似于在可用电力能力只能支持 100 架的情况下提供 105 台机。由于意外延误或最后时刻的紧急情况而未出现乘客，与未充分利用的机器类似，导致电力消耗低于预期。

<!-- English original
Some passengers are more flexible about their departure time, and are fine with taking a later flight. These are analogous to batch jobs that are flexible about when they are scheduled.
-->

有些乘客对出发时间比较灵活，可以乘后机飞行。这些工作类似于对何时安排的批量工作具有灵活性。

<!-- English original
What about failure cases? If all 105 passengers show up, 5 passengers will not have seats. They won’t be happy, and the airline will have to pay them compensation. However, this extra expense is offset by the additional ticket sales in normal operations, so the airline is willing to occasionally accept this outcome.
-->

失败的案子怎么办？如果所有 105 名乘客出现，5 名乘客将没有座位。航空公司必须支付补偿。然而，这种额外的支出被正常运营中额外的售票额所抵消，因此航空公司偶尔会愿意接受这一结果。

<!-- English original
In datacenters, it’s possible for all machines to experience simultaneous utilization spikes. In this case, some workloads may have to be forcibly shed to avoid exceeding the power rating of the power domain. This may result in a reduction of workload availability (while not necessarily violating SLOs), analogous to the airline needing to compensate passengers who don’t have seats.
-->

数据中心里，所有机器都有可能同时出现利用率的上升。在这种情况下，一些工作量可能不得不被迫减少，以避免超出电力域的功率评级。可能因此减少工作量可用性（虽然不一定违反 SLO），

<!-- English original
Continuous and accurate power monitoring, along with a latency-sensitive feedback loop for software-triggered power reduction, is required to act quickly and reduce power consumption before a circuit breaker trips.
-->

持续和准确的电源监控，以及延迟-敏感反馈循环用于软件触发的减电，需要在断路器出行前迅速行动，减少电源消耗。

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### SLOs
-->

### 服务等级目标

<!-- English original
Unavailability due <a id="ref-id2825"></a>to power capacity fits into the error budget for the workload SLO, along with other types of disruptions. But unlike with other sources of disruptions, correlated simultaneous failures across many workloads is common in power failures. Services sensitive to these types of failures should provision redundantly across power domains (e.g., racks, rows, bus ducts).
-->

<a id="ref-id2825"></a> 由于电力能力而无法使用，因此，工作量错误预算与其他类型的中断一样，也符合 SLO。但与其他干扰源不同，许多工作量同时发生的相关故障常见于电力故障。对这些类型的故障敏感服务应提供多余的跨电源域（如架子，排子，巴士管道）的服务。

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
### Optimization Principles
-->

### 优化原则

<!-- English original
The relationship <a id="ref-id2826"></a>between power consumption and machine utilization is not linear. This has significant implications for how we obtain the most performance per unit of power ([Figure 20-4](#ref-ch20_fig04)).
-->

<a id="ref-id2826"></a> 动力消耗与机器利用之间的关系不是线性关系。这对我们如何获得每单位功率最高的性能有重大影响（[图 20-4](#ref-ch20_fig04)）。

<!-- English original
<a id="ref-ch20_fig04"></a>
![Graph showing the relationship between normalized GCU utilization and normalized power utilization, illustrating the non-linear increase in power consumption with machine utilization, and highlighting the median power utilization curve.](assets/sre2_2004.png)
-->

<a id="ref-ch20_fig04"></a>
![显示正常 GCU 利用和正常电源利用之间关系的图，说明非线性电源消耗量随机器利用增加，并突出显示中位电源利用曲线。](assets/sre2_2004.png)

<!-- English original
**Figure 20-4. Performance per unit of power**
-->

**图 20-4. 单位功率**

<!-- English original
The Y-intercept is machine idle power (power utilization at 0% machine utilization). A machine idling at 0% utilization still consumes a nontrivial amount of power. The power consumption curve flattens at higher machine utilization. For example, increasing machine utilization from 75% to 80% only marginally increases power consumption, while increasing utilization from 30% to 35% causes a much larger increase. This means machines should run at as high a utilization as possible to make power consumption more efficient, maximizing FLOPS per watt. However, machine utilization is capped for performance reasons. Multitenancy, common in CPU-only workloads but less common in ML training, frequently results in machine isolation failures (e.g., kernel lock contention, CPU access contention, memory bandwidth saturation) between workloads, which only become evident at higher machine utilization.
-->

Y-拦截是机器闲置功率（功率利用率为 0%的机器利用率）。一台机车以 0%的利用率搭载，仍然消耗着非三角功率。电能消耗曲线在机器利用率较高时会变平。例如，机器利用率从 75%提高到 80%，只是略微提高了电力消耗，而利用率从 30%提高到 35%，造成更大的增长。这意味着机器应尽量高的利用率运行，以提高电力消耗效率，使每瓦 FLOPS 个功率最大化。然而，机器的利用因性能原因被封顶。多功能，常见于 CPU-只工作量，但较少于 ML 训练，经常导致机器隔离故障（如内核锁位争，CPU 访问位争，内存带宽饱和），这只有在机器利用率较高时才会显现出来。

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
### Safety Principles
-->

### 安全原则

<!-- English original
The main <a id="ref-aiinf_ecc_sftcons"></a>safety principle in optimization is to build a system capable of detecting when consumption is greater than capacity and quickly shedding power before a physical circuit breaker trip results in an unnecessarily long recovery time.
-->

<a id="ref-aiinf_ecc_sftcons"></a> 优化的主要安全原则是建立一个能够检测消耗大于容量的系统，并在物理断路器出行导致不必要的长时间恢复前迅速抛锚功率。

<!-- English original
Power-related failures, whether due to excessive consumption (e.g., from oversubscription) or the failure of underlying infrastructure (e.g., a transformer going offline) are abrupt and ungraceful. Recovery from unclean machine shutdowns is lengthy and messy. Rebooting complex software systems with complex dependency chains also increases recovery time.
-->

与电力有关的故障，无论是由于过度消耗（例如来自过量订阅）还是基础基础设施（例如一台变压器下线）的故障，都是突然的，也是令人不快的。清理不干净的机器关闭的装置是漫长和混乱的。重新启用具有复杂依赖链的复杂软件系统也增加了恢复时间。

<!-- English original
There are three main ways to curtail energy consumption through controlling software workloads: these should be combined to balance power reduction ability, reaction time, recovery time, and performance impact. Reaction time is particularly important, as a typical circuit breaker can withstand an excess of power or current for only a *few seconds* before it trips and the whole domain instantly loses power. The options are:
-->

可以通过控制软件工作量来减少能源消耗，有三种主要方法：两者应结合起来，以平衡减电能力、反应时间、恢复时间和性能影响。反应时间特别重要，因为典型的断路器在行驶前，整个域会立即失去动力，只有一个*数秒*才能承受超功率或电流。备选方案是：

<!-- English original
**Throttling**
-->

**调弦**

<!-- English original
On ML machines, throttling accelerator compute (as opposed to host CPU or accelerator memory) is the most power-effective approach because it targets the most power-hungry part of the machine. This results in immediate power reduction (within milliseconds) and rapid power restoration once throttling ends. It allows granular power consumption reduction down to approximately machine idle power (power consumption at 0% machine utilization). However, the performance impact in relation to throttle depth is difficult to establish.
-->

在 ML 机上，节流加速器计算（相对于主机 CPU 或加速器内存）是最有效的动力效率方法，因为它瞄准了机体中最渴望动力的部分。这导致立即减少（毫秒内）电力，一旦节流结束，迅速恢复电力。它允许颗粒性动力消耗降低到大约机器闲置动力（功耗为机用率为 0%）。然而，很难确定油门深度方面的绩效影响。

<!-- English original
**Task termination**
-->

**任务终止**

<!-- English original
With this approach, you assign workloads a priority ordering and successively terminate tasks (via the SIGKILL signal) within each priority band, checking whether power consumption has decreased below a safe threshold. If not, you move on to the next priority band. The loop of task termination and power consumption checks takes on the order of seconds to take effect. When all workloads on a machine have been removed, power consumption is reduced to machine idle power.
-->

采用这种方法，您在每个优先带内分配工作量优先排序并相继终止任务（通过 SIGKILL 信号），检查功耗是否降低到安全阈值以下。如果不是，你继续到下一个优先带。任务终止和功耗检查的循环按秒数顺序进行才能生效。当一台机器上的所有工作量都已经消除后，功耗会减少到机器闲置功率。

<!-- English original
**Machine shutdown**
-->

**机器关闭**

<!-- English original
Shutting down a machine is the only way to remove the remaining idle power consumption. Since the machines must be shut down within seconds, care must be taken to verify that the shutdown is clean and the machines can be booted up without issue.
-->

关闭一台机器是消除剩余闲置电力消耗的唯一办法。由于机器必须在几秒钟内关闭，必须注意核实关闭是否干净，机器可以无问题地启动。

<!-- English original
The overall goals when managing energy consumption are to minimize performance loss per kW shed and to shed as little power as possible in order to reduce power consumption to safe levels.
-->

管理能源消耗的总目标是尽量减少每千瓦棚的性能损失，尽量减少电力消耗，以便把电力消耗减少到安全水平。

<!-- English original
Upon detection of a power event, the demand response plan kicks in. First, throttling is employed to quickly reduce power consumption, minimizing unnecessary workload shedding during transient events such as sags or swells. If the power event persists for more than five seconds, the task termination sequence or machine shutdown procedure is initiated. The choice between task termination and machine shutdown depends on whether the datacenter has been provisioned <a id="ref-id2827"></a><a id="ref-id2828"></a>to support machine idle power during a power shortage.
-->

发现电力事件后，需求响应计划启动。首先，节流是为了迅速减少电力消耗，尽量减少在诸如蒸汽或膨胀等瞬时事件期间发生的不必要的工作量。如果电源事件持续超过 5 秒，则启动任务终止序列或机器关闭程序。任务终止和机器关闭之间的选择取决于数据中心是否已经提供<a id="ref-id2827"></a><a id="ref-id2828"></a>，以支持在电力短缺时机器闲置的电源。

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
## Security and Compliance
-->

## 安全与合规

<!-- English original
Google has long championed the [Secure AI Framework (SAIF)](https://saif.google) to <a id="ref-id2829"></a><a id="ref-id2830"></a>encourage the right mindset regarding AI risks and ensure that systems are built and deployed responsibly. The integration of AI, and particularly LLMs and generative AI, into production systems introduces novel security challenges and amplifies existing ones. For SREs, understanding and mitigating these risks at scale using SAIF is crucial to building and operating reliable and secure AI services. This section explores the production threat landscape, platform capabilities for defense, and the evolving compliance requirements.
-->

Google 长期以来一直倡导[安全 AI 框架 （SAIF）](https://saif.google)至<a id="ref-id2829"></a><a id="ref-id2830"></a>鼓励对 AI 风险采取正确的心态，并确保负责任地建立和部署系统。将 AI，特别是大语言模型和基因 AI 整合到生产系统中，带来了新的安全挑战，并扩大了现有的挑战。SRE，使用 SAIF 来大规模理解和减轻这些风险对于建立和运营可靠和安全的 AI 服务至关重要。本节探讨生产威胁地貌，防御平台能力，以及不断发展的合规要求。

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
### Threats and Challenges
-->

### 威胁与挑战

<!-- English original
In traditional <a id="ref-aisys_sec_chlngs"></a><a id="ref-sec_aisyschal"></a>systems, code binaries are rarely the primary target of theft; user data is. In AI systems, the model itself—and the data used to train it—represents a massive capital investment and valuable intellectual property. ML assets can be a prime target for attackers, necessitating security controls to protect them throughout their lifecycle. This includes preventing direct model exfiltration and detecting unauthorized access.
-->

在传统的<a id="ref-aisys_sec_chlngs"></a><a id="ref-sec_aisyschal"></a>系统中，代码二进制很少是盗窃的首要目标；用户数据是。AI 在系统中，模型本身——以及用来培训它的数据——代表了巨大的资本投资和宝贵的知识产权。ML 资产可以成为攻击者的首要目标，因此需要安全控制，以保护他们整个生命周期。这包括防止直接的模型过滤和发现未经授权的进入。

<!-- English original
AI systems also introduce architectural patterns and dependencies that significantly expand the attack surface. Unlike traditional APIs with strictly typed inputs, AI APIs are often open-ended and flexible, designed to accept natural language and other unstructured inputs. Crucially, the architecture of these systems creates a fundamental vulnerability by blending control logic with user data. In this environment, the system prompt—which serves as the foundational configuration and operating boundary for the model—is processed through the same channel as user input. This mixture of instructions and data makes it exceptionally difficult to prevent the model from treating a user’s malicious input as a legitimate override of its original system constraints. This flexibility makes these systems prone to prompt injection, where malicious inputs manipulate the model into overriding its system instructions or safety filters. Mitigating these types of risks requires a layer to check model inputs and outputs, such as Google Cloud Armor.<sup><a id="ref-id2831-marker"></a>[17](#ref-id2831)</sup>
-->

AI 系统还引入了建筑模式和依赖性，显著扩展了攻击表面。与传统 API 严格输入输入不同，AIAPI 往往不限名额，灵活，旨在接受自然语言和其他无结构输入。关键是，这些系统的结构通过将控制逻辑与用户数据混合而形成一个根本的脆弱性。在这种环境下，系统即时（作为模型的基础配置和操作边界）与用户输入一样通过同一通道处理。这种指令和数据的混合使得特别难以阻止该模型将用户的恶意输入视为对其原始系统限制的合法的超越。这种灵活性使得这些系统容易被迅速注射，恶意输入操纵模型，使其系统指令或安全过滤器凌驾于之上。减轻这些类型的风险需要一层来检查模型输入和输出，例如 Google Cloud 装甲。 <sup><a id="ref-id2831-marker"></a>[17](#ref-id2831)</sup>

<!-- English original
Beyond the input layer, the composition of AI systems introduces other risks, including:
-->

在输入层之外，AI 系统的构成引入了其他风险，包括：

<!-- English original
**Supply chain vulnerabilities**
-->

**供应链的脆弱性**

<!-- English original
AI systems rely heavily on a complex supply chain of pretrained models, open source datasets, and third-party frameworks. SREs must treat these external dependencies with the same scrutiny as binary imports, as compromised weights and poisoned datasets can introduce backdoors that are difficult to detect through existing processes.
-->

AI 系统严重依赖复杂供应链，包括预先训练好的模型，开源数据集，第三方框架。SRE 必须以与二进制进口相同的审查处理这些外部依赖，因为受损的重量和中毒数据集可以引入后门，而后门通过现有过程难以检测。

<!-- English original
**Agentic risks**
-->

**代理风险**

<!-- English original
The shift toward agents that interact with external systems (via protocols like the Model Context Protocol) creates new trust boundaries. When agents interact with other agents (agent-to-agent), the complexity of these trust relationships multiplies. Production owners should consider the blast radius of an autonomous agent that has permission to invoke tools or modify state in other systems. Consider [Figure 20-5](#ref-ch20_fig05), which illustrates our defense-in-depth approach for handling agentic and dynamic code execution risks.
-->

向与外部系统互动的智能体的转变（通过类似"模式背景协议"的协议）创造了新的信任界限。当智能体与其他智能体（智能体对智能体）互动时，这些信任关系的复杂性会倍增。生产所有人应考虑拥有其他系统中的工具或修改状态许可的自主剂的影响范围。考虑[图 20-5](#ref-ch20_fig05)，这说明了我们处理智能体和动态代码执行风险的防御深度方法。

<!-- English original
**Dynamic code execution**
-->

**动态代码执行**

<!-- English original
Perhaps most critical for production stability is the trend of systems that generate and execute code on the fly to perform tasks like data analysis. This effectively introduces remote code execution as a feature rather than a bug. Without rigorous sandboxing and resource constraints, this capability presents a significant risk to the entire underlying infrastructure.
-->

生产稳定性最关键的也许是在苍蝇上生成和执行代码以完成数据分析等任务的系统的趋势。这有效地引入了远程代码执行作为特性而不是错误。由于没有严格的沙箱和资源限制，这种能力对整个基本基础设施构成重大风险。

<!-- English original
<a id="ref-ch20_fig05"></a>
![Diagram illustrating Google's layered AI agent security approach, emphasizing runtime policy enforcement, reasoning-based defenses, and testing for vulnerabilities.](assets/sre2_2005.png)
-->

<a id="ref-ch20_fig05"></a>
![图表说明 Google 分层的智能体安全方法 AI，强调运行时间政策执行，基于推理的辩护，以及脆弱性测试。](assets/sre2_2005.png)

<!-- English original
**Figure 20-5. Google’s hybrid, defense-in-depth approach to AI agent security<sup><a id="ref-id2832-marker"></a>[18](#ref-id2832)</sup>**
-->

**图 20-5. Google 混合式，防御式深入方法 AI 智能体安全 <sup><a id="ref-id2832-marker"></a>[18](#ref-id2832)</sup>**

<!-- English original
These technical challenges exist within an unstable regulatory environment. AI regulation is immature and volatile, meaning compliance requirements can change at a moment’s notice. This uncertainty forces us to adopt a forward-looking design mindset. We cannot bake every compliance assumption deeply into the architecture; instead, we must build flexible systems that allow us to adapt security postures without requiring a complete rearchitecture<a id="ref-id2833"></a><a id="ref-id2834"></a> of the stack.
-->

这些技术挑战存在于不稳定的监管环境中。AI 监管不成熟且不稳定，这意味着遵守要求可在通知时改变。这种不确定性迫使我们采取一种前瞻性的设计思维。我们不能将每一个遵守假设都深深地融入到结构中；相反，我们必须建立灵活的系统，使我们能够调整安全态势，而不需要完全的重新配置<a id="ref-id2833"></a><a id="ref-id2834"></a>堆。

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
### Scaling Through the Platform
-->

### 通过平台扩大规模

<!-- English original
As the ultimate <a id="ref-aisys_sec_polthrtmod"></a>owners of production systems, we are uniquely positioned to operationalize security and compliance requirements. To do so, we must collaborate closely with other engineering functions to develop the relevant policies and threat models, then leverage our extensive background in production platforms, monitoring, and automation to implement the resulting controls at scale, with reliability and sustainability in mind.
-->

作为生产系统的最终<a id="ref-aisys_sec_polthrtmod"></a>所有者，我们处于独特的地位，可以实施安全和遵守要求。为此，我们必须与其他工程职能部门密切合作，制定相关政策和威胁模型，然后利用我们在生产平台、监控和自动化方面的广泛背景，在顾及可靠性和可持续性的情况下，大规模实施由此产生的控制。

<!-- English original
The most effective way to achieve these goals is by driving convergence onto common AI infrastructure and platform services. Just as SRE champions common platforms to optimize for resource efficiency, this same centralization allows for the uniform application of security postures and compliance requirements. By embedding controls directly into the model serving platform, we can ensure that capabilities such as audit logging, access transparency, and other enforceable constraints are scalable across a large number of applications and use cases.
-->

实现这些目标的最有效方式是推动趋同于共同的 AI 基础设施和平台服务。正如 SRE 捍卫共同平台以优化资源效率一样，同样的集中化使得安全姿态和合规要求得到统一应用。通过将控制直接嵌入服务平台的模型，我们可确保审计记录、访问透明度和其他可执行的限制等能力在大量应用和使用案件中可以扩展。

<!-- English original
An example is Google’s Private AI Compute offering, which ensures inference payloads are inaccessible to insiders and infrastructure operators. This is achieved through the seamless platform support of trusted execution environments, which isolate the workload all the way down to the hardware layer. This cryptographic isolation guarantees that neither the sensitive user data nor the valuable model IP is visible in memory during processing, mitigating the risk of data exfiltration by insiders or compromised infrastructure.
-->

例如 Google 的私人 AI 计算报价，确保内幕和基础设施运营商无法获取推论有效载荷。实现这一点的途径是信任的执行环境的无缝平台支持，这种支持将工作量一直隔离到硬件层。这种密码隔离保证了敏感的用户数据或有价值的模型 IP 在处理过程中在内存中都无法被看到，从而减轻了内幕人员潜入数据或损坏基础设施的风险。

<!-- English original
However, mandating a centralized platform can introduce unaffordable friction and significantly reduce flexibility for individual teams engaged in fast-paced, frontier AI development. Balancing this trade-off is essential; locking down infrastructure too early can stifle the business velocity required to find product-market fit. It is therefore paramount to time the platformization of AI stack components carefully, accepting that during early exploratory stages, bespoke solutions might be the most practical <a id="ref-id2835"></a>path forward.
-->

然而，授权一个集中平台可以引入无法承受的摩擦，并大大降低参与快速，前沿 AI 发展的单个团队的灵活性。平衡这种权衡至关重要；过早关闭基础设施会扼杀寻找产品市场合适性所需的商业速度。因此，时间上最重要的是仔细地将 AI 堆积组件的平台化，承认在早期探索阶段，说出解决办法可能是最实际的<a id="ref-id2835"></a>前进道路。

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
### Enhanced Observability for AI Security
-->

### 增强 AI 安全的可观测性

<!-- English original
Traditional <a id="ref-id2836"></a><a id="ref-id2837"></a>observability is insufficient for the unique security and compliance challenges posed by AI systems. AI systems, especially those involving LLMs and agents, often function opaquely, making it hard to understand their behavior and detect unwanted activity. Observability enhancements are necessary to demystify these systems and ensure they operate securely. This means instrumenting not just the infrastructure but also the AI-specific components and abstractions. We need detailed logging of prompts and responses (with appropriate redaction of sensitive data), the inputs and outputs of any tools or APIs called by agents, and even a trace of the agent’s internal “reasoning” or decision-making process where possible.
-->

传统<a id="ref-id2836"></a> <a id="ref-id2837"></a> 可观测性不足以应对 AI 系统带来的独特的安全和合规挑战。AI 系统，特别是那些涉及大语言模型和智能体的系统，往往不透明地运作，使得难以理解他们的行为，并发现不必要的活动。可观测性 增强是解密这些系统并确保其安全运行所必需的。这意味着不仅要对基础设施进行仪器化，而且还要对 AI-具体组件和抽象进行仪器化。我们需要详细记录各种提示和反应（同时适当编辑敏感数据）、任何工具或 API 智能体要求的投入和产出，甚至尽可能记录智能体的内部 " 合理性 " 或决策过程。

<!-- English original
This specialized observability data is critical for several reasons. It enables the detection of potential prompt injection attempts by analyzing input patterns and unexpected deviations in AI behavior. It also allows for auditing the actions taken by autonomous agents, ensuring they align with expected permissions and user intent. This observability data may need to be consumed in real time for time-critical detection. In this case, fast mechanisms such as semantic drift checks using embeddings or heuristic and regex filters are preferred. For more comprehensive detection, we can take advantage of advanced techniques such as model-as-a-judge, where an advanced ML model is used to assess the AI workflow and determine whether it entails any risk, including but not limited to security.
-->

这一专门可观测性数据出于几个原因至关重要。它通过分析输入模式和 AI 行为中意想不到的偏差，可以检测潜在的即时注射尝试。它还允许审计自主智能体采取的行动，确保这些行动符合预期的许可和用户意图。这个可观测性数据可能需要实时消耗，以进行时间紧迫的检测。在这种情况下，倾向于使用嵌入式或热力和正电子滤波器进行语义漂移检查等快速机制。为了进行更全面的检测，我们可以利用先进技术，如“模拟-现判”等，在这种技术中，使用“先进 ML”模型来评估 AI 工作流程，并确定它是否带来任何风险，包括但不限于安全。

<!-- English original
In the event of a security incident, this rich data is invaluable for forensics, helping us understand how an attack occurred and how to prevent future occurrences. Without this deep level of insight, securing and trusting complex AI systems becomes a near-impossible task.
-->

如果发生安全事件，这种丰富的数据对法医来说是宝贵的，帮助我们了解袭击是如何发生的，以及如何防止今后再次发生。没有这种深刻的洞察力，保障和信任复杂的 AI 系统就成为几乎不可能的任务。

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
## Conclusion
-->

## 小结

<!-- English original
The advent of AI and ML has affected software engineering profoundly, and SRE is no exception. The role of SRE has expanded from managing deterministic software to engineering for probabilistic AI workloads at higher velocity and with greater resource constraints than ever before. But SREs have always been engaged in this balancing act: resolving the inherent tension between the business-critical demand for rapid feature deployment and the pillars of operational reliability and efficiency.
-->

AI 和 ML 的出现深刻地影响了软件工程，SRE 也不例外。SRE 的作用已经从管理定型软件扩大到以更高的速度和前所未有的资源限制来进行概率化 AI 的工程。但 SRE 一直参与这一平衡行为：解决业务关键需求快速特性部署与业务可靠性和效率支柱之间的内在紧张关系。

<!-- English original
Even if conceptually the same, the shift to supporting AI has necessitated deep technical and operational adaptations across the SRE toolbelt. Reliability is no longer a binary measure; it now encompasses quality and nondeterministic outcomes informed by tailored SLOs and specialized latency metrics for serving.<sup><a id="ref-id2838-marker"></a>[19](#ref-id2838)</sup> Robust qualification pipelines are now business-critical to safely deploy and manage the frequent updates of models and configurations, as well as to defend against losses from unmaterialized demand and fragmentation.
-->

即使概念上相同，向支持 AI 的转变也使得需要在整个 SRE 工具带进行深入的技术和操作改造。可靠性已不再是一种二进制衡量标准；它现在包括了根据定制 SLO 和专门延迟的计量标准而掌握的质量和非决定因素。<sup><a id="ref-id2838-marker"></a>[19](#ref-id2838)</sup> 强健的资格管道现在对于安全部署和管理模型和配置的经常更新，以及防止因非物质化需求和分散而造成的损失，都具有商业重要性。

<!-- English original
The practices discussed in this chapter represent the early days of SRE for AI. We recognize we are operating in a nascent and rapidly evolving domain, and as the underlying models and architectures continue their super-exponential progression, we expect our established practices to mature and new ones to emerge. We look forward to what comes next.
-->

本章讨论的做法代表 SRE 对 AI 的早期。我们认识到，我们正在一个新生和迅速发展的领域运作，随着基本模式和架构继续其超责任性进展，我们期望我们的既定做法成熟，新的做法将出现。我们期待着接下来的结局。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2730"></a>
<sup>[1](#ref-id2730-marker)</sup> See Todd Underwood’s keynote address, [“SRE for ML: The First 10 Years and the Next 10”](https://oreil.ly/8vQt1) at SREcon21.
-->

<a id="ref-id2730"></a>
<sup>[1](#ref-id2730-marker)</sup> 见托德·安德伍德在 SREcon21 的主旨演讲，[“SRE 代表 ML：前十年和后十年”](https://oreil.ly/8vQt1)。

<!-- English original
<a id="ref-id2742"></a>
<sup>[2](#ref-id2742-marker)</sup> We’ll discuss scheduling primitives in [“Scheduling Primitives”](#ref-ch20_scheduling_primitives).
-->

<a id="ref-id2742"></a>
<sup>[2](#ref-id2742-marker)</sup> 我们将讨论[“排定的先导项目”](#ref-ch20_scheduling_primitives) 中原始人列表。

<!-- English original
<a id="ref-id2743"></a>
<sup>[3](#ref-id2743-marker)</sup> Consider TorchTPU; see Claudio Basile et al., [“TorchTPU: Running PyTorch Natively on TPUs at Google Scale”](https://oreil.ly/rfCCg), Google for Developers blog, April 7, 2026.
-->

<a id="ref-id2743"></a>
<sup>[3](#ref-id2743-marker)</sup> 考虑火炬 TPU；参见 Claudio Basile 等人，[“TorchTPU：在 Google 尺度下在 TPUs 上原生运行的 PyTorch”](https://oreil.ly/rfCCg)，Google 开发者博客，2026 年 4 月 7 日。

<!-- English original
<a id="ref-id2744"></a>
<sup>[4](#ref-id2744-marker)</sup> Roy Frostig, Matthew James Johnson, and Chris Leary, [“Compiling Machine Learning Programs via High-Level Tracing”](https://oreil.ly/uMG89), SysML Conference, 2018.
-->

<a id="ref-id2744"></a>
<sup>[4](#ref-id2744-marker)</sup> 罗伊·弗洛斯蒂格，马修·詹姆斯·约翰逊，和克里斯·利里，[“通过高级别追踪汇编机器学习方案”](https://oreil.ly/uMG89) ，SysML Conference，2018。

<!-- English original
<a id="ref-id2753"></a>
<sup>[5](#ref-id2753-marker)</sup> Wenxin Zhang et al., [“Distributed Load Balancing with Workload-Dependent Service Rates”](https://oreil.ly/jCFp_), in *Proceedings of the 26th ACM Conference on Economics and Computation* (2025).
-->

<a id="ref-id2753"></a>
<sup>[5](#ref-id2753-marker)</sup> 张文新等，[“分配负载均衡，按工作量-依赖性服务率”](https://oreil.ly/jCFp_)，*第 26 届 ACM 经济与计算会议纪要。* （2025）。

<!-- English original
<a id="ref-id2755"></a>
<sup>[6](#ref-id2755-marker)</sup> Christopher Olston et al., [“TensorFlow-Serving: Flexible, High-Performance ML Serving”](https://oreil.ly/t53PS), NIPS 2017 Workshop on ML Systems.
-->

<a id="ref-id2755"></a>
<sup>[6](#ref-id2755-marker)</sup> Christopher Olston et al.，[“传感器服务：灵活、高绩效 ML 服务”](https://oreil.ly/t53PS)，NIPS 2017 年工作坊关于 ML Systems。

<!-- English original
<a id="ref-id2756"></a>
<sup>[7](#ref-id2756-marker)</sup> Distinct from production training, production serving is a technical term referring to models with a high expectation of responsiveness and serving interactive traffic.
-->

<a id="ref-id2756"></a>
<sup>[7](#ref-id2756-marker)</sup> 与生产培训不同，生产服务是一个技术术语，指对响应性高，服务互动流量高的模型。

<!-- English original
<a id="ref-id2763"></a>
<sup>[8](#ref-id2763-marker)</sup> For example, the identification of model quality (performance/correctness) as the most relevant SLI for ML was noted by Todd Underwood in his SREcon22 presentation, “SRE and ML: Why It Matters” Presentation at USENIX SREcon22 EMEA, Amsterdam, Netherlands, October 2022. [*https://oreil.ly/9Qr2U*](https://oreil.ly/9Qr2U)
-->

<a id="ref-id2763"></a>
<sup>[8](#ref-id2763-marker)</sup> 例如，Todd Underwood 在 SREcon22 的介绍中，将模型质量（性能/正确性）确定为 ML 最相关的 SLI，“SRE 和 ML：为什么它很重要”在 USENIX SREcon22EMEA，荷兰阿姆斯特丹，2022 年 10 月。[*https://oreil.ly/9Qr2U*](https://oreil.ly/9Qr2U)

<!-- English original
<a id="ref-id2766"></a>
<sup>[9](#ref-id2766-marker)</sup> Arissa Wongpanich et al., [“Machine Learning Fleet Efficiency: Analyzing and Optimizing Large-Scale Google TPU Systems with ML Productivity Goodput”](https://oreil.ly/cDiLV), preprint, arXiv, April 20, 2025.
-->

<a id="ref-id2766"></a>
<sup>[9](#ref-id2766-marker)</sup> Arissa Wongpanich et al.，[“机器学习 车队效率：分析和优化大尺度 Google TPU 系统，并 ML 生产率良好生产”](https://oreil.ly/cDiLV)，预印本，arXiv，2025 年 4 月 20 日。

<!-- English original
<a id="ref-id2767"></a>
<sup>[10](#ref-id2767-marker)</sup> For additional information, see D. Sculley et al., [“Hidden Technical Debt in Machine Learning Systems”](https://oreil.ly/tJdkL), in *Proceedings of the 29th International Conference Neural Information Processing Systems (NIPS)*, 2015.
-->

<a id="ref-id2767"></a>
<sup>[10](#ref-id2767-marker)</sup> 补充资料见 D。Sculley et al.，[“机器学习 系统中的隐藏技术债务”](https://oreil.ly/tJdkL)，in *第 29 届国际会议神经信息处理系统会议记录 （NIPS）。*，2015。

<!-- English original
<a id="ref-id2769"></a>
<sup>[11](#ref-id2769-marker)</sup> Google Platforms and Devices, Google DeepMind, and Google Cloud, [“Google Private AI Compute: Extending On-Device Privacy with the Power of the Cloud”](https://oreil.ly/Ta64x) (2025).
-->

<a id="ref-id2769"></a>
<sup>[11](#ref-id2769-marker)</sup> Google 平台与装置，Google 深明，和 Google Cloud，[“Google 私人 AI 计算：用云的力量扩展在线隐私”](https://oreil.ly/Ta64x) （2025）。

<!-- English original
<a id="ref-id2813"></a>
<sup>[12](#ref-id2813-marker)</sup> Bin packing refers to the process of intelligently scheduling and placing multiple distinct workloads—such as individual ML models—onto a shared set of hardware resources (e.g., servers or accelerators) based on their specific compute and HBM footprints. The goal of bin packing is to maximize overall hardware utilization and minimize fragmented, wasted capacity.
-->

<a id="ref-id2813"></a>
<sup>[12](#ref-id2813-marker)</sup> Bin 包装是指根据特定计算和 HBM 脚印，将多种不同的工作量——如个人 ML 模型——智能地排入一组共享的硬件资源（如服务器或加速器）的过程。垃圾箱包装的目标是最大限度地利用整体硬件，并尽量减少零散，浪费的容量。

<!-- English original
<a id="ref-id2819"></a>
<sup>[13](#ref-id2819-marker)</sup> While traditional isolation focuses on more standard resources (CPU, RAM, I/O, and network), AI serving environments introduce a more complex dimension of scarcity. Effective isolation must now account for *HBM* capacity and throughput, the *PCIe/interconnect bandwidth* used for constant weights and activations shuffling, and *accelerator core duty cycles* that operate independently of the host CPU. Failure to isolate these can lead to inter-model interference, where one model’s prefill phase starves another’s decode phase of memory bandwidth.
-->

<a id="ref-id2819"></a>
<sup>[13](#ref-id2819-marker)</sup> 虽然传统的隔离侧重于更标准的资源（CPU，RAM，I/O，和网络），AI 服务环境引入了更复杂的稀缺层面。有效的隔离现在必须反映*HBM*容量和吞吐量，用于常重和激活的*PCIe/ 互联带宽*，以及独立于宿主 CPU 运行的*核心工作周期*。无法分离这些系统会导致模型间的干扰，一个模型的预填阶段会使另一个模型的内存带宽解码阶段挨饿。

<!-- English original
<a id="ref-id2820"></a>
<sup>[14](#ref-id2820-marker)</sup> For more information around demand response capabilities, see Michael Terrell, [“A New Milestone for Smart, Affordable Electricity Growth”](https://oreil.ly/80COk), *News from Google*, March 19, 2026.
-->

<a id="ref-id2820"></a>
<sup>[14](#ref-id2820-marker)</sup> 关于需求响应能力方面的更多信息，见 Michael Terrell，[“智能、负担得起的电力增长新里程碑”](https://oreil.ly/80COk)，*Google （中文（简体） ）。*，2026 年 3 月 19 日。

<!-- English original
<a id="ref-id2821"></a>
<sup>[15](#ref-id2821-marker)</sup> Houle Gan and Parthasarathy Ranganathan, [“Balance of Power: A Full-Stack Approach to Power and Thermal Fluctuations in ML Infrastructure”](https://oreil.ly/TeCki), Figure 5, *Google Cloud Blog*, February 12, 2025.
-->

<a id="ref-id2821"></a>
<sup>[15](#ref-id2821-marker)</sup> 胡勒·甘和帕扎萨拉蒂·朗甘纳坦，[“权力平衡：对电力和热波动采取全面、整齐的办法 ML 基础设施”](https://oreil.ly/TeCki)，图 5，*Google Cloud 博客*，2025 年 2 月 12 日。

<!-- English original
<a id="ref-id2822"></a>
<sup>[16](#ref-id2822-marker)</sup> Xin Chen et al., [“Electricity Demand and Grid Impacts of AI Data Centers: Challenges and Prospects”](https://oreil.ly/W-E2y), preprint, arXiv, July 2, 2026.
-->

<a id="ref-id2822"></a>
<sup>[16](#ref-id2822-marker)</sup> 新陈等，[“电需求和电网影响 AI 数据中心：挑战和前景”](https://oreil.ly/W-E2y)，预印本，arXiv，2026 年 7 月 2 日。

<!-- English original
<a id="ref-id2831"></a>
<sup>[17](#ref-id2831-marker)</sup> For a codelab to get started with this quickly, see Abirami Sukumaran’s [“Building a Secure Agent System with Model Armor”](https://oreil.ly/RrUnS).
-->

<a id="ref-id2831"></a>
<sup>[17](#ref-id2831-marker)</sup> 要快速开始这个代码表，请参见 Abirami Sukumaran 的[“用型号装甲建造安全智能体系统”](https://oreil.ly/RrUnS)。

<!-- English original
<a id="ref-id2832"></a>
<sup>[18](#ref-id2832-marker)</sup> Santiago Díaz, Christoph Kern, and Kara Olive, [“Google’s Approach for Secure AI Agents: An Introduction”](https://oreil.ly/mypXe) (2025).
-->

<a id="ref-id2832"></a>
<sup>[18](#ref-id2832-marker)</sup> 圣地亚哥·迪亚斯，克里斯托夫·克尔恩，和卡拉·奥利芙，[" Google 安全办法 AI 智能体：介绍 "](https://oreil.ly/mypXe) （2025）。

<!-- English original
<a id="ref-id2838"></a>
<sup>[19](#ref-id2838-marker)</sup> For more about model quality assessment, consult D. Sculley et al., [“Hidden Technical Debt in Machine Learning Systems”](https://oreil.ly/tJdkL), in *Proceedings of the 29th International Conference Neural Information Processing Systems (NIPS)*, 2015, as well as Eric Breck et al., [“Data Validation for Machine Learning”](https://oreil.ly/8RVLB), in *Proceedings of the 2nd SysML Conference*, 2019.
-->

<a id="ref-id2838"></a>
<sup>[19](#ref-id2838-marker)</sup> 关于模型质量评估的更多信息，请参见 D。Sculley 等人，[“机器学习 系统中的隐藏技术债务”](https://oreil.ly/tJdkL)，载于*第 29 届国际会议神经信息处理系统会议记录 （NIPS）。*，2015 年，以及 Eric Breck 等人，[“数据验证机器学习”](https://oreil.ly/8RVLB)，载于*二、第二次锡斯马列会议议事情况*，2019 年。

<!-- English original
---

[← Previous](19-SRE-at-the-Tipping-Point.md) · [Contents](00-00-Contents.md) · [Next →](21-How-AI-Supports-SRE.md)
-->
