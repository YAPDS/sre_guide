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

*作者：Dan Dennison、Isaac Albarrán Muñoz、John Lunney 和 Rita Lu<br>协作者：Garrett Holthaus*

<!-- English original
This chapter is one of two in this book that discuss the intersection of AI and Site Reliability Engineering. Here, we focus on the application of the various aspects of the SRE discipline to the operation of AI services. [Chapter 21](21-How-AI-Supports-SRE.md#ref-ch21) concentrates on the application of AI to the SRE discipline.
-->

本书有两章讨论 AI 与站点可靠性工程（SRE）的交叉领域。本章着重介绍如何将 SRE 的各项实践应用于 AI 服务的运维。[第 21 章](21-how-ai-supports-sre.md#ref-ch21)则讨论如何把 AI 应用于 SRE 工作。

<!-- English original
Artificial intelligence <a id="ref-id2724"></a>is the overarching field dedicated to creating machines capable of human-like reasoning and problem solving, encompassing everything from simple expert systems to autonomous agents that use large language models (LLMs) as reasoning engines. While machine learning<a id="ref-id2725"></a> (ML) is a specific subset of AI that allows systems to learn from data patterns without explicit programming—powering tasks such as image recognition and fraud detection—the two fields often overlap. This is most evident in technologies like<a id="ref-id2727"></a><a id="ref-id2728"></a> LLMs, which use deep learning (an ML technique) to achieve the sophisticated AI capability of understanding and generating human-like language, effectively blurring the lines between data-driven learning and broader intelligent behavior.
-->

人工智能<a id="ref-id2724"></a>是一门广泛的学科，目标是让机器具备类似人类的推理和解决问题的能力。它涵盖简单的专家系统，也包括以大语言模型（LLM）为推理引擎的自主智能体。机器学习<a id="ref-id2725"></a>（ML）是 AI 的一个分支。它让系统从数据中学习规律，无需显式编写完成任务的规则，可用于图像识别和欺诈检测等场景。两者在实践中常有重叠。大语言模型<a id="ref-id2727"></a><a id="ref-id2728"></a>就是典型例子。它利用深度学习这种机器学习技术理解和生成人类语言，使数据驱动的学习与更广泛的智能行为之间的界限变得模糊。

<!-- English original
The wide proliferation of artificial intelligence and machine learning applications has not left the discipline of <a id="ref-ml_sre_erlsup"></a><a id="ref-ai_sre_erlsup"></a>SRE untouched. In fact, the first Google SRE team supporting ML applications was founded in 2009 to support the <a id="ref-id2729"></a>Smart Ad Selection System,<sup><a id="ref-id2730-marker"></a>[1](#ref-id2730)</sup> which had been created five years earlier to supply the Google Search ads auction with fresh predicted click-through rate data by training on log data. Since the formation of that first SRE team, the number of applications, use cases, systems developed, and SRE teams founded in support of AI and ML systems has expanded rapidly.
-->

人工智能和机器学习应用的普及也改变了<a id="ref-ml_sre_erlsup"></a><a id="ref-ai_sre_erlsup"></a>SRE 的工作。Google 于 2009 年组建了首支支持机器学习应用的 SRE 团队，负责<a id="ref-id2729"></a>智能广告选择系统（Smart Ad Selection System）。<sup><a id="ref-id2730-marker"></a>[1](#ref-id2730)</sup> 该系统五年前建成，利用日志数据进行训练，为 Google 搜索广告竞价提供最新预测的点击率。此后，AI 和机器学习的应用、使用场景、所开发的系统以及支持它们的 SRE 团队都迅速增多。

<!-- English original
Today, Google SRE supports both AI and underlying ML systems of all sorts, with differing engagement models. Some infrastructure teams specialize in distinct areas, including a significant focus on the LLM serving and agent stack, experiment infrastructure, and storage. Other teams are more consumer-focused in nature, while still others are more enterprise-focused.
-->

如今，Google SRE 支持各类 AI 系统及其底层机器学习系统，并采用不同的协作模式。有些基础设施团队专攻大语言模型服务与智能体技术栈、实验基础设施或存储等领域。有的团队更侧重消费级产品，有的则更侧重企业客户。

<!-- English original
Teams that are focused primarily on supporting researcher workflows have adopted a hybrid SRE engagement model, aligning with the enterprise segment’s focus on long-term partnerships while embracing a consumer-style “mitigate first, communicate second” viewpoint to maintain the high <a id="ref-id2731"></a><a id="ref-id2732"></a>velocity the business requires.
-->

主要支持研究人员工作流的团队采用混合 SRE 协作模式。一方面，它们像面向企业的团队一样注重长期合作。另一方面，它们借鉴消费级产品团队「先缓解影响，再沟通」的做法，以保持业务所需的<a id="ref-id2731"></a><a id="ref-id2732"></a>快速交付节奏。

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

在介绍 AI 系统的交付架构和运维机制之前，先说明本章会用到的几个<a id="ref-ml_term"></a>机器学习概念。

<!-- English original
**Training (model creation)**
-->

**训练（模型创建）**

<!-- English original
The computationally <a id="ref-id2733"></a>intensive process of feeding vast amounts of prepared data into an algorithm. During this phase, the system learns patterns and adjusts its internal parameters (weights and biases) until it can accurately execute its intended task. To prevent a model from degrading over time, this process is frequently transformed into an automated, recurring production pipeline, often referred to as continuous training<a id="ref-id2734"></a> (CT).
-->

训练<a id="ref-id2733"></a>需要大量算力。系统把大量经过处理的数据输入算法，学习数据中的规律，并调整内部参数（权重和偏置），直到能准确完成预定任务。为防止模型随时间推移而退化，团队常将训练纳入周期性运行的自动化生产流水线，称为持续训练<a id="ref-id2734"></a>（CT）。

<!-- English original
**Inference (model serving)**
-->

**推理（模型服务）**

<!-- English original
The phase in which a trained <a id="ref-id2735"></a>model is deployed to an environment where it can receive new, unseen input data and produce a prediction, classification, or generated response.
-->

将训练好的<a id="ref-id2735"></a>模型部署到能够接收此前未见过的输入数据的环境中，让它给出预测、分类或生成的响应。

<!-- English original
**Model quality and performance**
-->

**模型质量与性能**

<!-- English original
The measure of a <a id="ref-id2736"></a><a id="ref-id2737"></a>model’s effectiveness and reliability in performing its intended task. This encompasses its predictive accuracy, precision, and recall, as well as its adherence to fairness and safety constraints.
-->

衡量<a id="ref-id2736"></a><a id="ref-id2737"></a>模型执行预定任务的效果和可靠性，包括预测准确率、精确率、召回率，以及是否符合公平性和安全性约束。

<!-- English original
**Online machine learning**
-->

**在线机器学习**

<!-- English original
A paradigm where a system <a id="ref-id2738"></a>continuously updates its model using a stream of live data, allowing it to adapt to changing patterns in near real time. This is in contrast to models that are trained offline on a static dataset and then served, such as many LLMs.
-->

系统利用实时数据流<a id="ref-id2738"></a>持续更新模型，几乎可以实时适应规律的变化。许多大语言模型则先基于静态数据集离线训练，再部署为服务。

<!-- English original
**Tokens and context windows**
-->

**词元与上下文窗口**

<!-- English original
In generative AI, a token <a id="ref-id2739"></a><a id="ref-id2740"></a>is the fundamental unit of data processed by the model. While often representing text (such as a word or subword), tokens can also represent discrete elements of images, audio, or video in multimodal models. The context window is the maximum number of tokens a model can process in a single request. This window is a composite: it typically contains the system prompt (the preamble and configuration that dictate the model’s behavior), the user’s current input, and the accumulated history of previous<a id="ref-id2741"></a> inputs and generated outputs from the ongoing session.
-->

在生成式 AI 中，词元<a id="ref-id2739"></a><a id="ref-id2740"></a>（token）是模型处理数据的基本单位。词元通常表示一个词或子词。在多模态模型中，它也可以代表图像、音频或视频中的离散元素。上下文窗口指模型在单次请求中能处理的最大词元数。窗口中的内容通常包括系统提示词（规定模型行为的前置说明与配置）、用户当前的输入，以及会话中<a id="ref-id2741"></a>此前的输入和生成结果。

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

与<a id="ref-aisys_arch"></a><a id="ref-mlsysarch"></a><a id="ref-archi_aiml"></a>传统系统一样，AI 系统也采用分层架构。一种参考架构以 GPU、TPU、Trainium 等专用加速器为底座，配合高性能网络和存储。上一层是集群管理系统，例如 Kubernetes 或其他专有的集群与作业管理系统。它编排这些资源，处理拓扑感知、成组调度等复杂需求，这些能力是大规模训练和推理的关键。<sup><a id="ref-id2742-marker"></a>[2](#ref-id2742)</sup> 机器学习框架和系统层负责分布式数学运算。无论团队选用哪种框架，例如 PyTorch 加自定义计算内核，编译结果都要为学习任务生成适合目标架构的代码和作业布局。<sup><a id="ref-id2743-marker"></a>[3](#ref-id2743)</sup> 以 Google Cloud 为例，JAX<sup><a id="ref-id2744-marker"></a>[4](#ref-id2744)</sup> 和 PyTorch 均可编译为[加速线性代数（XLA）](https://oreil.ly/JqivA)所用的表示，再部署到 [Pathways](https://oreil.ly/lTyP2)。

<!-- English original
Adopting a vertically integrated platform such as the one shown in [Figure 20-1](#ref-ch20_fig01)—whether developed internally or accessed through advanced cloud services—allows organizations to achieve a higher baseline of reliability and efficiency across their AI workloads. By using platforms that unify hardware, libraries, and compilers, teams can move away from bespoke, unscalable solutions and benefit from centralized services that implement sophisticated resource management for expensive accelerators. This platform-based approach offers off-the-shelf components for model training and serving, creating a “flywheel effect” where infrastructure improvements benefit all users and allow product teams to focus on core logic rather than underlying systems. Ultimately, choosing an integrated AI stack where reliability is embedded from the outset ensures the environment is observable, scalable, and resilient enough to meet high-velocity requirements.
-->

采用[图 20-1](#ref-ch20_fig01)所示的纵向集成平台，可以提高各类 AI 工作负载的可靠性和效率基线。组织既可以自建平台，也可以使用功能完善的云服务。统一硬件、程序库和编译器后，团队就能用集中式服务管理昂贵的加速器，逐步摆脱难以扩展的定制方案。平台为模型训练与模型服务提供开箱即用的组件，从而形成飞轮效应。基础设施一有改进，所有使用者都能受益，产品团队也能专心实现核心业务逻辑。选用从一开始就把可靠性纳入设计的集成技术栈，有助于让环境具备足够的可观测性、可扩展性和韧性，跟上快速迭代的节奏。

<!-- English original
<a id="ref-ch20_fig01"></a>
![Diagram of an ML system architecture stack showing layers from hardware to applications, illustrating integrated components for scalable AI workloads.](assets/sre2_2001.png)
-->

<a id="ref-ch20_fig01"></a>
![机器学习系统架构从硬件到应用分层，各层组件协同支持可扩展的 AI 工作负载。](assets/sre2_2001.png)

<!-- English original
**Figure 20-1. Layers of the ML system architecture at Google**
-->

**图 20-1　Google 机器学习系统的架构分层**

<!-- English original
Moving up the stack, the shared model inference layer, where a trained model makes a prediction given an input, provides a common set of primitives to enable serving models at scale. The data management systems layer handles lineage and policy enforcement for both the training data and the models themselves. While recommended, this layer is not always implemented as widely as it should be. Finally, the agents and applications layers consume the model outputs, ranging from direct API calls to sophisticated multistep agentic systems leveraging the agency framework for planning and tool use.
-->

再往上是共享的模型推理层。训练好的模型根据输入作出预测，推理层则提供大规模模型服务所需的通用基础能力。数据管理层负责追踪训练数据和模型的血缘关系，并执行相关策略。我们建议建设这一层，但实际采用仍不够普遍。最上层的智能体和应用使用模型输出，既可以直接调用 API，也可以借助智能体框架规划步骤、使用工具，形成复杂的多步工作流。

<!-- English original
From an SRE perspective, reliable AI system architecture depends on these principles:

- A clear separation of control and data planes
- Robust resource management for coveted accelerators
- Excellent observability
- A seamless AI artifact management lifecycle (versioning, deployment, rollback)
-->

从 SRE 的角度看，可靠的 AI 系统架构应遵循以下原则。

- 明确分离控制平面和数据平面
- 妥善管理紧缺的加速器资源
- 保持良好的可观测性
- 顺畅地管理 AI 制品的生命周期，包括版本管理、部署和回滚

<!-- English original
Since inference (and even training) demands fluctuate so much, scalability and elasticity are critical. AI inference loads benefit enormously from solid autoscaling and load-balancing designs. To ensure reliability, performance, and quick diagnosing of issues, the stack must also meet traditional requirements such as data flow reliability and failure<a id="ref-id2745"></a><a id="ref-id2746"></a><a id="ref-id2747"></a> domain isolation.
-->

推理需求波动很大，训练需求也是如此，因此系统必须能够扩展和弹性伸缩。良好的自动伸缩和负载均衡设计对 AI 推理尤为重要。为了保障可靠性和性能，并在出问题时快速定位原因，技术栈还应满足数据流可靠、故障<a id="ref-id2745"></a><a id="ref-id2746"></a><a id="ref-id2747"></a>域隔离等常规要求。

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

应用和智能体处在架构的最上层<a id="ref-id2748"></a><a id="ref-id2749"></a><a id="ref-id2750"></a>，更接近从机器学习到 AI 这一连续谱中的 AI 一端。应用本身与 SRE 交付的其他系统相似，也有前端、用户状态和常规业务逻辑。区别在于，后端集成了智能体和模型服务基础设施，以实现智能功能。

<!-- English original
An AI agent is a software entity that uses a model’s reasoning capabilities to independently plan and execute tasks—such as calling an API or querying a database—to achieve a high-level goal. It’s common for an application to have specialized agents that interact with the model and other application backends to execute the intended outcome. For example, a self-driving car will have agents or agent-like components corresponding to the steering, acceleration, and braking systems to drive to the user-requested destination. Reusable agent platform components and capabilities exist and are necessary for the rapid development of applications that can use AI technology. At the time of writing, recent advances in AI include memory management, cross-agent communication, and sandboxing, and these areas continue to evolve.
-->

AI 智能体是利用模型推理能力自主规划和执行任务的软件实体。它可以调用 API 或查询数据库，以完成更高层次的目标。应用常配有专门的智能体，与模型及其他后端交互，共同完成任务。例如，自动驾驶汽车可使用分别负责转向、加速和制动的智能体或类似组件，把用户送到指定地点。为了快速开发应用，团队需要可复用的智能体平台组件和能力。截至写作时，内存管理、智能体间通信和沙箱隔离等能力已有新进展，并仍在演进。

<!-- English original
Because agents contain specialized code tailored to products, Google has found it helpful to align with the existing SRE team to support a new AI application within their product scope rather than implementing a specialized team just for AI use cases in the application. This is also true for any application-specific agents that are needed, since the expertise required to keep them running is specific to the subject matter area.
-->

智能体通常包含针对具体产品编写的代码。Google 的经验是，让现有 SRE 团队在自己的产品职责范围内支持新的 AI 应用，比为应用中的 AI 使用场景单独组建团队更合适。应用专用智能体也是如此，因为可靠运维所需的知识与具体业务领域密切相关。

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

模型服务<a id="ref-id2751"></a><a id="ref-id2752"></a>需要根据一组约束灵活路由请求，完成推理，并向调用它的应用或智能体返回结果。例如，许多模型服务栈同时托管多个模型系列和尺寸，各自还可采用不同的上下文窗口等配置。路由层也是保障可靠性的重要手段。主模型容量不足或延迟突然升高时，基础设施可以平滑切换到更小、资源开销更低的模型，用少量响应质量损失换取系统持续可用。路由能力也便于开展线上 A/B 测试，让 SRE 团队能谨慎地把流量转向新模型权重，同时保障用户体验。

<!-- English original
Managing this variety of routing constraints, along with the highly variable computational cost and latency of AI inference, requires a multilayered frontend infrastructure. This layer employs specialized distributed load-balancing techniques and frequently manages streaming connections,<sup><a id="ref-id2753-marker"></a>[5](#ref-id2753)</sup> returning generated tokens in real time to maintain a responsive user experience. Because of the complexity of this environment, model serving infrastructure is usually managed by one or more specialized SRE teams. Despite the wide variety of applications, Google has found that a unified model serving system works for the vast majority of use cases, ranging from small fraud detection and click-through rate models to the largest LLMs.<sup><a id="ref-id2755-marker"></a>[6](#ref-id2755)</sup>
-->

要处理这些路由约束，以及高度波动的推理成本和延迟，需要多层前端基础设施。前端采用专门的分布式负载均衡技术，并常常管理流式连接，<sup><a id="ref-id2753-marker"></a>[5](#ref-id2753)</sup>实时返回生成的词元，使用户及时看到响应。由于这套环境十分复杂，通常由一个或多个专门的 SRE 团队负责。尽管应用多种多样，Google 发现统一的模型服务系统适用于绝大多数场景，从小型欺诈检测和点击率预测模型，到最大的语言模型，均可由它提供服务。<sup><a id="ref-id2755-marker"></a>[6](#ref-id2755)</sup>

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

交付可用于生产模型服务的<a id="ref-mod_stgcreat"></a><a id="ref-mlmod_stgcreat"></a>高质量模型，要经过几个关键阶段。<sup><a id="ref-id2756-marker"></a>[7](#ref-id2756)</sup> 首先，要准备高质量的输入数据。稳健的数据处理流水线接收原始数据流，去除错误、重复项和异常值，并按模型需要整理数据格式。在线学习和批量学习都依赖这一步。训练集决定了模型的许多行为，数据因此成为系统核心逻辑的一部分。流水线故障如果引入异常、偏差或过时信息，就可能造成性能或质量退化，损害用户体验，让模型自信地给出错误答案，甚至引发下游智能体工作流的级联故障。

<!-- English original
Second, the model <a id="ref-mod_trn"></a><a id="ref-trn_mod"></a>is trained using this prepared data. The training process can range from fully automated pipelines for online machine learning models that continuously incorporate new data to interactive, experimentation-driven model training by engineers. Finally, newly trained models must be rigorously evaluated. This validation assesses not only predictive quality and performance but also other critical attributes, such as [fairness](https://oreil.ly/N7n6S), [safety](https://oreil.ly/OF43d), and resource efficiency.
-->

随后，用处理好的数据<a id="ref-mod_trn"></a><a id="ref-trn_mod"></a>训练模型。训练既可以由持续吸收新数据的在线机器学习流水线全自动完成，也可以由工程师交互式地尝试不同方案。最后，要严格评估新训练的模型。评估除了关注预测质量和性能，也要检查[公平性](https://oreil.ly/N7n6S)、[安全性](https://oreil.ly/OF43d)和资源效率等关键属性。

<!-- English original
Model training is much less standardized than model serving, in part because the structure of the tasks is much more complex and in part because researchers are constantly experimenting with different approaches. That said, different products tend to use different types of frameworks or infrastructure for model training. The trigger for deep SRE engagement typically occurs when a model transitions from a researcher’s experimental sandbox into an automated, recurring production pipeline—the continuous training mentioned earlier. Where there is a commonly used automated system for data ingestion or model training, as is the case at Google in Ads, SRE is able to defend the SLOs of the end-to-end system (see [“Service Level Objectives in AI Systems”](#ref-ch20_service_level_objectives_in_ai_systems)). In these mature pipelines, a failure to generate a fresh model within a specified time frame is treated as a production outage. However, for the initial research phases or manually driven model training, SRE usually takes a more limited<a id="ref-id2757"></a><a id="ref-id2758"></a><a id="ref-id2759"></a><a id="ref-id2760"></a> advisory role, delivering on strategic efforts to make the work more efficient and cost-effective across a large number of products.
-->

模型训练的标准化程度远低于模型服务。一来训练任务的结构复杂得多，二来研究人员一直在试验不同方法。不同产品也常采用不同类型的训练框架或基础设施。当模型从研究人员的实验沙箱转入自动、周期性运行的生产流水线，也就是前面提到的持续训练时，SRE 团队通常会开始深入介入。如果有统一使用的自动化数据摄取或训练系统，例如 Google 广告系统，SRE 团队就能保障端到端系统的服务等级目标（SLO）。参见[AI 系统的服务等级目标](#ref-ch20_service_level_objectives_in_ai_systems)。对成熟的流水线来说，未能在规定时间内生成新模型，就视为生产服务中断。在研究初期或人工主导的模型训练中，SRE 团队通常主要<a id="ref-id2757"></a><a id="ref-id2758"></a><a id="ref-id2759"></a><a id="ref-id2760"></a>提供建议，通过跨产品的改进工作提高效率并控制成本。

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

SRE 的<a id="ref-id2761"></a><a id="ref-id2762"></a>核心使命没有变化，但 AI 工作负载带来了传统软件系统较少遇到的复杂问题。模型和基础设施快速迭代，需要在交付速度和稳定性之间取得平衡。AI 的非确定性也使得输出质量本身成为衡量可靠性的主要指标。<sup><a id="ref-id2763-marker"></a>[8](#ref-id2763)</sup> 本节介绍如何调整 SRE 实践，应对机器学习全生命周期的挑战，包括为输出具有概率性的系统设定 SLO，以及应对加速器容量十分有限的问题。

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

服务等级目标对于<a id="ref-sre_aisyssup_slo"></a><a id="ref-aisys_sresup_slo"></a><a id="ref-slo_aisys"></a>管理任何系统的可靠性都很重要，AI 系统也是如此。AI 工作负载具有非确定性，且涉及多个复杂维度，因此要按各层的特点来定义 SLO，并保持度量方式一致。

<!-- English original
To simplify this complexity, it is helpful to categorize AI SLOs into four primary pillars before applying them across the stack:

- *Availability* extends beyond basic uptime. In ML, this includes the availability of specialized hardware, the reliability of the control plane orchestrating training jobs, and the active enforcement of security attestations.
- *Throughput* is essential for long-running and resource-intensive workloads. The primary metric here is *ML goodput*, which measures the proportion of time allocated resources are effectively performing useful computation, accounting for disruptions and system overhead.
- *Latency* is a traditional request/response metric that must be augmented by generation-specific metrics, such as task scheduling latency for offline workloads and time to first token (TTFT) for streaming generative models. Alternatively, for online training, where freshness matters, latency SLOs can focus on the staleness of the data.
- *Quality* is the defining pillar for AI. Since models can return successfully generated but factually incorrect responses, SLIs must measure output correctness. This includes monitoring for prediction bias, validation against golden datasets, and the success rate of tool usage within agentic systems.
-->

可以先把 AI 系统的 SLO 分成四类，再应用到技术栈的各层。

- *可用性*涵盖基本运行时间，也包括专用硬件是否可用、编排训练作业的控制平面是否可靠，以及系统是否实际强制执行安全证明要求。
- *吞吐量*对持续时间长、资源消耗大的工作负载很重要。主要指标是*机器学习有效计算时间占比*（ML goodput）。它衡量已分配资源的时间中有多少真正用于有用计算，考虑了中断和系统开销。
- *延迟*除了传统的请求响应延迟，还应涵盖生成场景特有的指标，例如离线负载的作业调度延迟，以及流式生成模型的首词元延迟（TTFT）。在线训练尤其看重数据新鲜度，延迟 SLO 也可以衡量数据滞后多久。
- *质量*是 AI 系统的一项核心指标。模型可能成功返回响应，却给出与事实不符的答案，因此服务等级指标（SLI）必须衡量输出的正确性。可监控预测偏差、对照基准数据集进行验证，也可用智能体系统中的工具调用成功率来衡量。

<!-- English original
Training workloads are generally throughput-oriented and can endure episodes of unavailability. On the other hand, they require the underlying hardware, its runtime, and the workloads themselves to work in synergy to execute as efficiently as possible. A widely accepted concept to measure this effectiveness is <a id="ref-id2764"></a><a id="ref-id2765"></a>ML goodput, which is consistently used to define SLOs at this layer.<sup><a id="ref-id2766-marker"></a>[9](#ref-id2766)</sup> Likewise, the cluster management layer has SLOs centered on reliable job orchestration, as well as control plane availability and scheduling latency guarantees.
-->

训练负载主要关注吞吐量，能容忍短时不可用。它要求底层硬件、运行时和工作负载相互配合，以尽可能高效地完成计算。衡量效率的常用指标是<a id="ref-id2764"></a><a id="ref-id2765"></a>机器学习有效计算时间占比，这一层通常以它来定义 SLO。<sup><a id="ref-id2766-marker"></a>[9](#ref-id2766)</sup> 集群管理层也有自己的 SLO，重点是作业编排的可靠性、控制平面的可用性，以及能否满足调度延迟要求。

<!-- English original
For <a id="ref-oml_dqslo"></a>online machine learning especially, where models ingest live data, input quality directly impacts model reliability. SLOs must be strictly enforced on upstream data producers, such as data ingestion pipelines, feature stores, or raw telemetry systems. If an upstream data source degrades, this failure state must propagate through the system’s control plane to pause downstream consumers, including model training jobs or inference servers, before the model is corrupted. To defend these data quality SLOs without overwhelming compute budgets, SREs use a tiered approach to automated evaluation comprising:
-->

对<a id="ref-oml_dqslo"></a>在线机器学习来说，模型直接接收实时数据，输入质量会直接影响模型可靠性。因此，必须严格落实上游数据生产系统的 SLO，包括数据摄取流水线、特征存储和原始遥测系统。上游数据源退化时，控制平面必须把故障状态传递下去，在模型受损之前暂停下游的训练作业或推理服务。为在算力预算内保障这些数据质量 SLO，SRE 团队会采用分层的自动评估。

<!-- English original
**Dependency tracking**
-->

**依赖跟踪**

<!-- English original
By analyzing data lineage, SREs map complex dependency trees. The system can automatically raise an alert and halt downstream ML processes if the freshness or volume of data in a critical upstream table drops below some threshold.
-->

SRE 团队分析数据血缘，梳理复杂的依赖树。如果关键上游表的数据新鲜度或数据量低于阈值，系统可以自动发出告警并暂停下游机器学习任务。

<!-- English original
**Statistical monitoring**
-->

**统计监控**

<!-- English original
To detect *prediction bias*—a drift between the model’s predicted output distribution and observed reality—we use statistical checks that continuously monitor the shape of incoming data and output distributions. These provide a cheap, real-time tripwire for model degradation.
-->

*预测偏差*指模型的预测输出分布偏离实际观测结果。我们通过统计检查持续跟踪输入数据和输出的分布形状，以较低的成本实时发现模型退化的迹象。

<!-- English original
**AI-assisted evaluation**
-->

**AI 辅助评估**

<!-- English original
For nuanced quality analysis, systems employ AI mechanisms such as learning dynamic error thresholds from validation data or using secondary models to score outputs (model-as-a-judge).<sup><a id="ref-id2767-marker"></a>[10](#ref-id2767)</sup> Because these methods are computationally expensive, they are typically applied periodically or on a sampled subset of traffic, complementing the<a id="ref-id2768"></a> real-time statistical monitoring.
-->

需要更细致的质量分析时，系统可以从验证数据中学习动态的错误阈值，也可以用另一个模型为输出打分，即让模型充当评判者。<sup><a id="ref-id2767-marker"></a>[10](#ref-id2767)</sup> 这些方法计算开销较大，通常定期对样本运行，或仅对抽样流量运行，作为<a id="ref-id2768"></a>实时统计监控的补充。

<!-- English original
Once a model clears these rigorous data and quality gates, it enters production serving. At this stage, the SLO paradigm shifts dramatically: we move from measuring the throughput and statistical correctness of training pipelines to evaluating the application’s immediate, real-time performance.
-->

模型通过严格的数据与质量检查后，就可以进入生产环境提供服务。此时，SLO 的重点随之改变。训练阶段关注流水线吞吐量和统计意义上的正确性，服务阶段则关注应用的实时表现。

<!-- English original
Model serving workloads, which<a id="ref-msw_slo"></a><a id="ref-slos_modsrvwrklds"></a> often power real-time, user-facing applications, demand stringent SLOs focused on high availability and low latency. Unlike in training, even brief disruptions or delays can significantly degrade the user experience. At the hardware and cluster management layers, this translates into infrastructure-level SLOs focused on the health and responsiveness of the individual serving replicas (the backend model server tasks that make up the load-balanced pool), as well as low task scheduling latency. The most critical inference SLOs are defined at the inference platform level. A current example is Vertex AI Prediction, which serves models from a variety of frontier AI labs. These SLOs cover high prediction availability and low-latency targets. They typically measure platform overhead at various percentiles while also encompassing reliable, swift model deployment and scaling capabilities, as well as highly available control plane APIs for management.
-->

模型服务<a id="ref-msw_slo"></a><a id="ref-slos_modsrvwrklds"></a>常支撑面向用户的实时应用，因此需要严格的高可用性和低延迟 SLO。即使只有短暂中断或延迟，也可能明显损害用户体验。在硬件和集群管理层，基础设施 SLO 关注各服务副本的健康和响应速度，也要求作业调度延迟足够低。这里的副本是组成负载均衡池的后端模型服务任务。最重要的推理 SLO 在推理平台这一层定义。Vertex AI Prediction 就是一个例子，它可以提供来自多家前沿 AI 实验室的模型。其 SLO 涵盖预测服务的高可用性和低延迟目标，通常会衡量各百分位的平台开销，也会覆盖模型的可靠快速部署、伸缩能力和管理用控制平面 API 的可用性。

<!-- English original
The agentic and application layers, where the model outputs are consumed and combined with other business logic, also require SLOs that reflect the end-to-end user experience. Model serving–specific metrics such as time to first token (TTFT) are a crucial foundation to form SLOs around to ensure a fluid user interaction. On top of the usual availability and latency guarantees, ML-specific quality SLOs representing correctness, accuracy, and quality are required. Because AI agents frequently execute complex, multistep reasoning chains, a single hallucination early in the sequence can cascade and derail the entire workflow. To safeguard these workflows, SREs must track the success rate of tool usage within agentic systems—for instance, how reliably an agent formulates a valid search against a vector database, invokes an internal API to retrieve user state, or triggers a downstream mutation such as filing a ticket. Other critical quality indicators include the structural validity of response formats (e.g., ensuring a model returns parsable JSON) and the rate of workflow errors or divergences from the user’s intended task.
-->

智能体和应用会消费模型输出，并与其他业务逻辑结合。这两层也需要反映端到端用户体验的 SLO。首词元延迟（TTFT）等模型服务指标很重要，可用来设定交互流畅度的目标。除了通常的可用性和延迟保障，还需要针对机器学习的正确性、准确性和输出质量定义 SLO。AI 智能体经常执行多步推理，前面任何一步产生的幻觉都可能传递下去，导致整个工作流失败。为保障这些工作流，SRE 团队要跟踪智能体使用工具的成功率，例如能否构造有效的向量数据库查询、调用内部 API 获取用户状态，或触发创建工单等下游变更。其他重要的质量指标还包括响应格式的结构是否有效，例如能否解析模型返回的 JSON，以及工作流出错或偏离用户意图的比例。

<!-- English original
While these metrics are not typically referred to using these terms in the literature, model evaluation scores themselves form a kind of SLI. Evaluations are defined to pass or fail relative to a threshold. In SRE terms, that minimum threshold is the SLO. Forming a model quality SLO is thus drawing a line using automated evaluation tooling at a particular score. SRE can then “defend the SLO” by troubleshooting and fixing these quality events when they occur.
-->

相关文献通常不这样称呼模型评估分数，但这些分数本身可以视为一种 SLI。评估结果达到阈值就通过，低于阈值就失败。按 SRE 的术语，这个最低阈值就是 SLO。制定模型质量 SLO，就是用自动评估工具明确最低分数。发生质量问题时，SRE 团队可以排查并修复问题，保障 SLO。

<!-- English original
Finally, as AI systems are increasingly used in sensitive and regulated domains, SLOs must also be extended to cover security, privacy, and compliance guarantees. This encompasses the entire process flow from the throughput-oriented workloads of training up through the inference, agentic, and application layers. This is where evidence and attestation come into play. *Evidencing* is the process of disclosing the security and compliance posture to the customer, providing a transparent “declaration of state” that includes model lineage and measurements of the environment state. *Attestation* provides the cryptographic assurance that this evidence is actively enforced. By utilizing hardware roots of trust, attestation ensures that the model and software stack have not been tampered with since the evidence was generated. For some products, like Private AI Compute, attestation failures are equivalent to outages from an end user’s perspective.<sup><a id="ref-id2769-marker"></a>[11](#ref-id2769)</sup> In these situations, it is crucial to define SLOs for the attestation systems themselves. Such SLOs cover the freshness of the evidence, the latency of the attestation process, and the availability of the attested serving environment. For example, a client might refuse to send data to a system that cannot provide a valid attestation, which makes attestation availability<a id="ref-id2770"></a><a id="ref-id2771"></a><a id="ref-id2772"></a><a id="ref-id2773"></a><a id="ref-id2774"></a> a key component of the overall service reliability.
-->

随着 AI 系统越来越多地用于敏感领域和受监管行业，SLO 还需要覆盖安全、隐私和合规保障。范围贯穿整套流程，从以吞吐量为主的训练，到推理、智能体和应用层。这需要提供证据并进行证明。*提供证据*是向客户披露安全与合规状态，清楚说明模型血缘和环境状态的测量结果。*证明*则通过密码学机制保证系统确实执行了相关要求。利用硬件信任根，可以证明从生成证据起，模型与软件栈没有遭到篡改。对 Private AI Compute 等产品来说，终端用户会把证明失败视为服务中断。<sup><a id="ref-id2769-marker"></a>[11](#ref-id2769)</sup> 在这类场景中，证明系统本身也要有 SLO，涵盖证据新鲜度、证明延迟和经过证明的服务环境的可用性。例如，客户端可能拒绝向无法提供有效证明的系统发送数据。这样一来，证明的可用性<a id="ref-id2770"></a><a id="ref-id2771"></a><a id="ref-id2772"></a><a id="ref-id2773"></a><a id="ref-id2774"></a>就成了整体服务可靠性的一项关键因素。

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

简而言之，AI 可靠性<a id="ref-aisys_rel_measur"></a>是指 AI 系统持续完成预定任务，并把准确性、一致性和可信赖程度保持在可接受范围内的能力。无论运行条件如何变化，系统都要能交付预期结果。AI 带来了新的问题，但 SRE 的基本实践依然适用。服务等级目标、监控与告警、容量规划、发布与变更管理、自动化和事件响应都不可或缺。

<!-- English original
That said, a significant difference with AI applications is that the responses are evaluated along a spectrum ranging from outright server errors, through the AI “choosing” to give up or return low-quality responses, to high-quality responses. While a server error should be a `500`, we see inconsistency in the error codes used for giving up on queries and degraded queries (especially when there are many layers to the serving stack). As a result, it’s possible to return responses that are successful at the API layer but don’t satisfy users because they don’t deliver the intended outcome.
-->

AI 应用的一项显著特点是，响应质量存在连续的变化。服务端可能直接报错，AI 可能主动放弃回答或给出较差的答案，也可能给出高质量响应。服务端错误应返回 `500`，但主动放弃处理或返回降级答案时，各系统所用的状态码并不一致，尤其是在模型服务技术栈有多层的情况下。因此，请求可能在 API 层显示成功，实际结果却达不到用户预期。

<!-- English original
To systematically measure these degraded responses, we must look beyond traditional HTTP status codes. This requires instrumenting the serving layer to log when a system intentionally degrades a response (e.g., by routing the request to a smaller, less capable model during a capacity shortfall) or when a request hits a safety filter. At the application layer, we capture proxy metrics for quality by tracking explicit user feedback (such as downvotes) and implicit behavioral signals (such as immediate prompt rewrites or session abandonment). Finally, by routing a sample of these technically successful responses through asynchronous automated evaluations (such as structural validation or model-as-a-judge scoring), we can convert subjective degradation into a measurable SLI.
-->

要系统地衡量降级响应，需要在 HTTP 状态码之外收集更多信息。服务层应记录系统何时主动降低响应质量，例如容量不足时将请求转给能力较弱的小模型，也应记录请求何时触发安全过滤器。应用层可跟踪显式反馈，例如点踩，也可观察用户立刻改写提示词或退出会话等隐式信号，作为质量的间接指标。最后，从技术上成功的响应中抽样，通过异步自动评估检查结构或让模型打分，就能把主观感受到的质量下降转化为可度量的 SLI。

<!-- English original
One of the causes for these responses is related to probabilistic outputs or retraining cycles. The same input might generate different outputs, making traditional approaches relying upon exact outputs ineffective. This unpredictability makes it challenging to consistently measure performance and complicates reliability observability efforts. Instead, monitoring frameworks must accommodate acceptable ranges of outputs and focus on validating behavioral patterns.
-->

这种问题有时源于模型输出的概率性，或者模型重新训练后的变化。同一个输入可能产生不同输出，依赖精确匹配预期结果的常规做法难以奏效。这种不确定性让稳定地度量性能变得困难，也给可靠性监控带来复杂性。监控框架应能容纳一定范围内的合理输出，并着重验证系统的行为模式。

<!-- English original
As indicated earlier, another common cause of poor responses is degradation to compensate for a capacity shortfall. This raises the question of whether these conditions should be surfaced differently. Often, when capacity is constrained, free users and requests that exceed available capacity can be routed to alternative models, which may lead to lower-quality results. SRE’s definition of reliability and our SLO definitions take capacity-related degradations into account so that they are visible through the stack, enabling the creation of an end-to-end SLO. During the engagement process, SREs align with product engineering leadership on the reliability objective. Once they’re on the same page, that objective cascades down the stack to define SLOs for the underlying infrastructure services. As always, these SLOs must be achievable and iterative. While the <a id="ref-id2775"></a>initial values may not match the ultimate product objective, they converge over time.
-->

如前所述，容量不足时主动降级也是响应质量下降的常见原因。这就引出了一个问题：是否应单独记录和报告这类情况？容量紧张时，免费用户的请求或超出可用容量的请求，往往会转给其他模型，输出质量也可能随之下降。SRE 对可靠性及 SLO 的定义应计入这种容量降级，使技术栈各层都能看见它，并进而设定端到端 SLO。开展协作时，SRE 团队会先和产品工程负责人就可靠性目标达成一致，再把目标逐层细化为底层基础设施服务的 SLO。这些目标要能够实现，也要允许逐步调整。<a id="ref-id2775"></a> 初始目标可能达不到产品的最终要求，但可以随时间逐步逼近。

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

生成式 AI 产品功能<a id="ref-id2776"></a><a id="ref-id2777"></a><a id="ref-id2778"></a><a id="ref-id2779"></a>处理请求的速率通常低于传统功能，但单次请求的成本很高，因此 SRE 团队仍应投入与高请求速率系统同等的可靠性保障。这会影响监控和可观测性设计，例如依靠阈值抑制监控噪声的规则，或假定查询成本均匀分布的做法。请求大小、延迟和计算开销都可能差异显著，必须逐项跟踪，以防资源争用。缺乏这种细粒度的可观测性时，大量复杂且词元数很高的请求一涌而入，很容易让后端达到饱和，导致同一服务的所有用户遭遇延迟飙升、超时或响应质量下降。面对如此大的波动，需要找出新的办法提高资源供给效率，并在用户之间公平分配容量。

<!-- English original
The current scarcity of accelerator resources forces a level of rigor in capacity planning that stands in sharp relief to traditional software products. For traditional systems, the combination of massive scale and sophisticated automation has made capacity planning a comparatively simpler, lower-friction process. In the AI context, however, expensive hardware means that standard reliability practices—such as *N* + 1 provisioning—must be scrutinized against their financial and opportunity costs. Simply put, accelerators are so costly compared to traditional compute infrastructure that most organizations simply cannot afford the same levels of spare capacity that they would for non-AI workloads. Furthermore, as these systems can serve degraded responses while remaining technically available, load testing must be evolved to include quality thresholds.
-->

加速器资源的紧缺程度，使 AI 产品的容量规划必须比传统软件产品严格得多。对传统系统而言，庞大的资源池和成熟的自动化简化了容量规划。AI 硬件昂贵，采用 *N* + 1 容量配置等标准可靠性实践时，必须权衡投入和机会成本。与传统计算基础设施相比，加速器的成本太高，多数组织负担不起与非 AI 工作负载同等水平的备用容量。此外，系统在技术上可用时也可能返回降级响应，因此负载测试还要加入质量阈值。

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

自己试用过 AI 或<a id="ref-aisys_pqfc_bp"></a><a id="ref-sre_aiftr_bp"></a>参加过 AI 编程活动的人都知道，用现成的模型做出 Gmail「帮我写」或 Google Meet「帮我记笔记」的简易版并不难。几天就能做出基本可用的原型。要把原型做成适合上线的功能，并达到质量、可预测性、可靠性和可扩展性要求，尤其是在 Google 的规模下，难度就高得多了。

<!-- English original
A prototype or simple feature may use straightforward prompt engineering techniques on top of a large model to guide the generation to fit the target use case, but achieving production-grade quality requires more involved workflows that improve the model’s accuracy and performance. This is known as *hill climbing*, and it necessitates high-quality training data and multiple iteration cycles. The following SRE best practices are essential for derisking AI feature launches and ensuring their reliability:
-->

原型或简单功能可以用基本的提示词工程，让大模型生成符合场景需要的结果。要达到生产级质量，则需要通过更完善的工作流，提高模型准确性和性能。这种不断改进的过程称为*爬坡优化*（hill climbing），需要高质量训练数据和多轮迭代。以下 SRE 实践有助于降低 AI 功能的上线风险，并保障可靠性。

<!-- English original
**Phased rollouts and experimentation**
-->

**分阶段发布与实验**

<!-- English original
Gradually roll out AI features, starting with small experiments. Use frameworks that support A/B testing to compare different model versions or configurations. This allows for careful monitoring of performance, quality, and resource impact before full-scale deployment.
-->

从小规模实验开始，逐步上线功能。用支持 A/B 测试的框架比较模型版本或配置，在全面部署前仔细观察性能、质量和资源使用的变化。

<!-- English original
**Comprehensive monitoring**
-->

**全面监控**

<!-- English original
Implement monitoring that covers both system health (latency, error rates, resource utilization) and AI-specific metrics. This includes tracking model output quality, drift in data or predictions, and the frequency of fallback responses or errors.
-->

同时监控系统健康指标和 AI 专用指标。前者包括延迟、错误率和资源利用率，后者包括模型输出质量、数据或预测漂移，以及启用备用响应或出现错误的频率。

<!-- English original
**Capacity management**
-->

**容量管理**

<!-- English original
AI features, especially those using large models, can have significant computational costs. Thorough load testing and capacity planning are critical to ensure smooth operation and cost efficiency, particularly for specialized hardware like GPUs or TPUs.
-->

AI 功能的计算开销可能很高，使用大模型时尤其如此。全面的负载测试和容量规划既能保障运行稳定，也有助于控制成本，使用 GPU、TPU 等专用硬件时更为重要。

<!-- English original
**Rapid rollback mechanisms**
-->

**快速回滚机制**

<!-- English original
Ensure that, if issues arise, there are well-tested procedures to quickly revert to a previous model version or to disable the feature. Model versioning and management systems are key enablers.
-->

要提前测试出现问题时快速回退到旧模型或禁用功能的流程。模型版本管理系统是实现快速回滚的关键。

<!-- English original
**Continuous feedback loops**
-->

**持续反馈**

<!-- English original
The launch is just the beginning. Establish pipelines for continuous evaluation and to feed user feedback and production data back into the hill-climbing process for ongoing improvement and adaptation.
-->

上线只是起点。建立持续评估流水线，把用户反馈和生产数据送回爬坡优化流程，以便持续改进并适应变化。

<!-- English original
By integrating these iterative <a id="ref-id2783"></a><a id="ref-id2784"></a>development and evaluation cycles with robust SRE launch practices, teams can more reliably transition AI features from promising concepts to valuable and dependable production services.
-->

把这种迭代开发和评估<a id="ref-id2783"></a><a id="ref-id2784"></a>与稳健的 SRE 上线流程结合起来，团队就更有把握把有潜力的 AI 功能变成有价值、可靠的生产服务。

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

验证机器学习模型<a id="ref-id2785"></a>是否适合上线，比传统软件发布更复杂。发布二进制文件时重点查代码正确性和性能。模型还依赖具体硬件，质量退化往往难以察觉，对系统稳定性和用户信任的影响也可能更广。按[海勒姆定律](https://hyrumslaw.com)，<a id="ref-id2786"></a>某个具体的、未记录在文档中的行为也可能成为正确性所依赖的条件，从而放大细微退化的影响。支持 AI 研究人员的混合 SRE 协作模式特别容易受到这种影响。负责消费级产品的团队常可借助统计平均值忽略长尾的未记录依赖，但 AI 研究人员可能恰恰依赖这些行为来保证实验有效。在专用的持续集成与持续部署（CI/CD）流程足够成熟、能识别这些隐含保障之前，交付速度和系统稳定性始终需要谨慎权衡。

<!-- English original
SREs play a crucial role in closing this gap by establishing robust qualification pipelines that ensure new models or versions are safe, reliable, efficient, and effective when deployed at scale. This involves a multifaceted approach, examining everything from hardware compatibility to the nuanced behavior of complex AI systems.
-->

SRE 团队负责建立稳健的验证流水线，帮助弥补这一缺口，确保新模型或新版本在规模化部署时安全、可靠、高效并能完成预定任务。验证要兼顾多个方面，从硬件兼容性一直查到复杂 AI 系统的细微行为。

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

加速器硬件<a id="ref-id2787"></a><a id="ref-id2788"></a><a id="ref-hrdw_acc_qfp"></a>发展迅速，生产环境常常要让多代硬件，甚至完全不同的加速器平台，共用底层软件库并同时运行。SRE 实践表明，加速器平台需要持续验证。技术栈变化快，许多层的依赖项在 CI/CD 流水线中的集成测试覆盖也有限。某个模型在指定加速器上表现良好，换成新一代模型，或者换用其他版本的 PyTorch、XLA 编译器或 CUDA 库，就可能出现延迟增加或结果不正确的问题。SRE 团队用 SLO 指导验证，确保硬件及其依赖的软件平台（如 XLA）可靠，能够承载生产工作负载。验证深入产品生命周期，并持续到该架构停止使用。SRE 通常很早便介入新加速器架构，往往从工程验证测试（EVT）后期开始参与。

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

从 EVT 开始，产品生命周期各阶段都使用同一套测试。大致分为三类，分别检查输出性能（延迟和吞吐量）、结果的正确性，以及输出在各项质量指标上的相对表现。测试范围根据受测系统的规模调整。单芯片优先使用微基准测试，系统规模较大时使用完整的集成测试。

<!-- English original
Validation naturally includes the shared platform that supports the models because of the deep vertical integration of the stack. This includes the frameworks like Pathways and compilers including XLA. SRE must ensure that these frameworks function correctly on the new hardware and that models compiled with TorchTPU or XLA produce both correct and performant results. This validation is critical for achieving hardware fungibility across different accelerator architectures, driving the core SRE goal of enabling seamless updates to maximize hardware utilization and efficiency.
-->

技术栈纵向集成程度较高，因此验证还要覆盖支撑模型的共享平台，包括 Pathways 等框架和 XLA 等编译器。SRE 团队要确保这些框架能在新硬件上正确运行，并验证用 TorchTPU 或 XLA 编译的模型能给出正确结果、达到性能要求。这对实现不同加速器架构之间的硬件可替代性非常关键，也能让升级更顺畅，提高硬件利用率和效率。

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

新加速器进入试点后，SRE 团队主导验收测试。验收沿用通用测试策略，但采用实际的生产模型，以确认新芯片能在部署条件下正常运行。临近正式可用（GA）时，测试范围会扩大，以覆盖各产品的具体需求。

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

新硬件架构<a id="ref-id2789"></a><a id="ref-id2790"></a>需要持续验证。其软件栈不断变化，内核、驱动和机器学习框架频繁更新，每一次更新都可能引入退化。问题可来自技术栈的任一层，包括内核和设备驱动、XLA 编译器、二进制文件或模型。为降低这一风险，SRE 团队用通用测试策略开展持续硬件验证。

<!-- English original
The core of the common testing strategy is a comprehensive testing matrix that covers workload, architecture, and topology. The workloads tested are chosen to be representative of real user journeys across inference and training. The architectures correspond to the various accelerators available, as well as the CPU architecture. Finally, the topologies correspond to the available arrangements of chips. To manage the high cardinality of the problem, SRE uses statistics from production systems to identify the most broadly used architectures and topologies, and focuses testing on those.
-->

通用测试策略的核心是一套覆盖工作负载、架构和拓扑的完整测试矩阵。所选工作负载应能代表推理和训练中的真实用户流程。架构维度覆盖可用的各类加速器和 CPU 架构，拓扑维度则覆盖芯片可以采用的不同排列。由于组合的基数很高，SRE 团队用生产统计数据找出应用最广的架构和拓扑，将测试重点放在这些组合上。

<!-- English original
This continuous testing provides the data needed to confidently gate new software releases such as a kernel update or a new driver before they are rolled out to production. This unified strategy helps to catch incompatibilities or potential resource issues early and prevents regressions from reaching production.
-->

持续测试为发布把关提供数据，使团队能在内核更新、新驱动等变更进入生产前作出可靠的放行决定。统一的策略有助于尽早发现不兼容和潜在资源问题，防止退化进入生产。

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

团队能够保障 SLO 时，<a id="ref-id2791"></a><a id="ref-id2792"></a><a id="ref-id2793"></a>设定它才有意义。「具备 SLO 保障资格」（SLO-eligible）指<a id="ref-id2794"></a>平台满足了承诺并保障该 SLO 的条件。例如，预发布硬件仍在开发中，暂不支持。旧硬件也可能因使用年限过长、缺少备件或优先级调整而停止支持。

<!-- English original
A new architecture is considered SLO-eligible only after it has proven its stability through this rigorous qualification process. As data from the continuous qualification tests becomes available, SREs and platform engineers work iteratively to resolve any discovered edge cases. An architecture is ready for an SLO when there is a stable stream of data from these tests, demonstrating that the architecture can consistently and reliably serve production traffic. This data-driven approach ensures that the SLOs are not just aspirational targets but are defensible and accurately reflect the user experience.
-->

新架构必须经过严格验证，证明足够稳定，才具备 SLO 保障资格。持续测试产生数据后，SRE 团队与平台工程师逐步解决发现的边缘情况。当测试能够稳定产出数据，并表明架构可以持续可靠地处理生产流量时，就可以为它承诺 SLO。这样制定的目标有数据支撑，团队能够保障，也能准确反映用户体验。

<!-- English original
The concept of SLO eligibility introduces a healthy tension between velocity and reliability. As product lifecycle processes mature, new platforms become SLO-eligible faster and existing platforms can remain SLO-eligible for longer.
-->

SLO 保障资格让团队在迭代速度和可靠性之间作出合理权衡。产品生命周期管理越成熟，新平台取得资格就越快，现有平台也可以在更长时间内保持资格。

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

Google 的模型<a id="ref-id2795"></a>推理平台对所有新提交的模型运行一系列自动验证检查，参见[图 20-2](#ref-ch20_fig02)。平台检查模型结构，确认各项运算与目标服务二进制文件及硬件兼容，并估算基本资源需求。尽早发现不兼容和潜在资源问题，可以使模型发布更平稳、性能更易预测，也能顺利引入新一代硬件。这一预验证环节对模型服务基础设施的稳定性和可靠性很重要。

<!-- English original
<a id="ref-ch20_fig02"></a>
![Diagram of an automated model lifecycle pipeline illustrating stages from development through testing, readiness checks, and deployment, emphasizing feedback and iteration for reliable model releases.](assets/sre2_2002.png)
-->

<a id="ref-ch20_fig02"></a>
![自动化模型生命周期流水线，包括开发、测试、上线准备检查和部署，并以反馈和迭代保障可靠发布。](assets/sre2_2002.png)

<!-- English original
**Figure 20-2. Standardized, automated CI/CD flow for reliable model releases**
-->

**图 20-2　用于可靠发布模型的标准化自动 CI/CD 流程**

<!-- English original
Model weight rollouts are the first change surface that comes to mind. Configuration changes may be nearly as important as the model weights themselves, providing parameters, preambles, and prompt templates that tailor the model to the feature it implements. All of these assets should be pushed progressively, by means of automation, while scanning for regressions using canary analysis techniques.
-->

模型权重是最容易想到的变更项。配置变更同样重要。参数、前置指令和提示词模板都能决定模型如何实现某个功能。所有这些制品都应通过自动化渐进式发布，并用金丝雀分析及时发现退化。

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

除了检查<a id="ref-id2796"></a>基础设施兼容性，模型上线前还需要严格检查性能和质量是否退化。性能回归测试验证模型是否达到服务的运行要求。团队持续运行基准测试和负载测试，衡量服务延迟、查询吞吐量和硬件加速器资源利用率，包括加速器忙碌时间占比和高带宽内存（HBM）的利用率。SRE 团队负责制定并落实性能标准，防止模型新版或服务栈变更导致 SLO 不达标或资源利用效率下降。发布过程中的自动告警和阻断条件通常也以这些性能指标为依据。

<!-- English original
Equally critical is <a id="ref-id2797"></a>quality regression testing, which assesses the model’s effectiveness and reliability in performing its intended task. This goes beyond just raw performance to evaluate the actual output of the model. A suite of evaluations is typically employed, designed to measure the model’s efficacy against core use cases. These evaluations aim to detect any degradation or drift in prediction accuracy, precision, recall, and fairness. The process often involves running the candidate model against golden datasets and human-rated examples, or conducting A/B tests (live experiments) by performing statistical comparisons of its [vectorized](https://oreil.ly/EfaKl) outputs to the current production model. Significant deviations in quality metrics can block a release, triggering further investigation into the model’s training data or underlying layers in the stack.
-->

质量回归测试<a id="ref-id2797"></a>同样重要。它衡量模型能否有效、可靠地完成预定任务，重点检查实际输出。团队通常围绕核心使用场景设计一组评估，识别预测准确率、精确率、召回率和公平性是否下降或漂移。可用基准数据集和人工评分样例检验候选模型，也可开展线上 A/B 测试，对候选模型和当前生产模型的[向量化](https://oreil.ly/EfaKl)输出做统计比较。质量指标出现明显偏差时，可以阻止发布，并进一步调查训练数据或技术栈底层。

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

机器学习模型验证<a id="ref-id2798"></a>应贯穿从开发到弃用的整个生命周期，并覆盖服务栈的所有层，包括硬件、基础设施、模型服务的推理层和应用层。应用层评估尤其重要，模型是否正确、实际带来了什么影响，很多时候只有放到产品和业务逻辑中才能判断。为此，需要模拟真实的用户交互，衡量模型如何影响用户完成任务的过程，以及最终结果与预期的差距，同时检查模型原始输出的质量。

<!-- English original
Given the complexity and multifaceted nature of these evaluations, automation and standardization are key to achieving reliable and efficient model lifecycle management. SREs champion the adoption of platforms and tools that aim to orchestrate and automate the end-to-end process of deploying and managing models. This includes versioning, qualification, and integration with safe, progressive rollout strategies such as canary analysis. By standardizing the qualification checks and automating their execution as part of a CI/CD pipeline for models, teams can reduce manual toil, minimize human error, and ensure that all models meet production readiness standards before being exposed to users. This systematic approach enables continuous validation and allows for faster, more reliable updates.
-->

面对这样复杂的评估，自动化和标准化是可靠高效管理模型生命周期的关键。SRE 团队推动采用能够编排和自动化整套模型部署及管理过程的平台和工具。这包括版本管理、验证，以及与金丝雀分析等安全的渐进式发布方法集成。把统一的验证检查纳入模型 CI/CD 流水线并自动运行，可以减少人工琐碎事务和操作失误，确保所有模型面向用户之前都达到生产就绪标准。这套做法使持续验证成为可能，更新也能更快、更可靠。

<!-- English original
Unfortunately, some organizations push back on the structure and requirements of formal <a id="ref-id2799"></a>lifecycle management for models, believing that process and infrastructure will slow experimentation, innovation, and launch velocity. While this can be true during the development and adoption phases of model lifecycle management tools, what we see in production is that these tools introduce effective controls that improve confidence in CI/CD and drive significant increases in research and launch velocity beyond what can be realized otherwise. Boundaries catch problems early and deliver actionable feedback to model developers immediately, rather than letting bugs sit latently in production.
-->

有些组织抵触<a id="ref-id2799"></a>正式的模型生命周期管理流程，担心额外的要求和基础设施会拖慢实验、创新和上线。工具在开发和推广阶段确实可能造成这样的影响。但在生产环境中，我们看到这些工具能有效把关，使团队更信任 CI/CD 流程，并让研究和上线速度显著超出原先能达到的水平。明确的检查关口能尽早发现问题，向模型开发者及时提供可据以行动的反馈，减少缺陷潜伏在生产环境中的机会。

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

复杂的智能体工作流<a id="ref-id2800"></a>会让多个机器学习模型、工具或知识来源串行或并行交互，以实现一个更高层次的目标。这给验证带来了新挑战。智能体系统的行为既取决于各个组件的质量，也取决于它们如何交互。模型之间的相互作用可能产生单个模型中看不到的行为、级联故障或难以预料的结果。单独验证每个模型已不够，团队需要从整体上检验工作流的端到端可靠性和有效性。

<!-- English original
SREs are <a id="ref-id2801"></a>adapting and developing new practices to address the qualification needs of these sophisticated systems. Unlike standard model quality evaluation—which typically measures the safety or accuracy of a single, isolated output against a static dataset—qualifying an agent requires evaluating dynamic execution loops. This often involves designing scenario-based tests in which the entire agentic workflow is evaluated against realistic use cases and potential edge cases. Instead of just measuring model accuracy, these tests assess the success rate, robustness, and safety of overall task completion: for example, measuring whether an agent can correctly formulate a multistep plan and successfully resolve the user’s request without taking unauthorized or destructive actions. Sophisticated evaluation frameworks are needed to capture the nuances of these interactions, potentially involving simulations, human-in-the-loop evaluations, or comparisons against baseline behaviors. Ensuring the predictability, controllability, and safe operation of agentic systems requires a shift toward qualifying the system’s behavior as a whole, a new frontier for production AI reliability.
-->

SRE 团队正在<a id="ref-id2801"></a>调整现有做法、探索新方法，以满足复杂智能体系统的验证要求。常规模型质量评估通常对照静态数据集，检查一次独立输出的安全性或准确性。验证智能体还需要观察动态执行循环，往往要设计基于场景的测试，用真实的使用场景和可能的边缘情况检验整个智能体工作流。除了模型准确性，测试也要衡量整个任务的完成率、稳健性和安全性。例如，智能体能否正确制订多步方案，在不越权、也不执行破坏性操作的情况下完成用户请求？评估框架要能捕捉交互中的细节，可能需要进行模拟、引入人工参与，或与基线行为比较。保障智能体系统可预测、可控制并能安全运行，要求我们验证整个系统的行为。这是生产 AI 可靠性面临的一项新挑战。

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

AI 加速器<a id="ref-id2802"></a><a id="ref-id2803"></a>是需求旺盛却供应有限的计算资源。传统集群管理系统往往让标准计算资源看起来几乎用不完，但 GPU、TPU 等加速器面临不同的成本和物理约束。它们价格昂贵、供应链易波动，对供电和散热的要求也很严格。

<!-- English original
Given these constraints, capacity planning for AI is significantly more critical than for traditional products. The scarcity of resources forces a reevaluation of standard SRE practices; for example, the traditional *N* + 1 capacity provisioning model may be cost-prohibitive in an AI context, leading to the introduction of products without strict availability guarantees. Furthermore, estimating demand is fraught with difficulty. Determining the TPU capacity required per query per second (QPS) is challenging for new features, particularly when a single user query may fan out to trigger multiple models or safety checks.
-->

这些约束使得 AI 容量规划比传统产品更加重要。资源紧缺迫使团队重新审视标准 SRE 实践。例如，传统的 *N* + 1 容量配置在 AI 场景下可能太贵，团队因此可能推出不提供严格可用性保障的产品。需求也很难估算。对于新功能，要估算每秒查询数（QPS）对应的 TPU 需求并不容易，尤其是一个用户请求可能扇出并调用多个模型或触发多项安全检查。

<!-- English original
Delivery timelines for accelerators are uncertain, so their allocation to any particular use becomes a matter of business priority rather than a technical challenge. Running out means errors or unacceptable latency. There is also the complexity of keeping up with new hardware releases, which change the cost profile and lead to rebalancing against utilization goals.
-->

加速器的交付时间难以预料，因此如何分配主要取决于业务优先级。容量耗尽会带来错误或不可接受的延迟。团队还要跟上新硬件的发布，因为它会改变成本结构，需要重新平衡成本和利用率目标。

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

最终目标<a id="ref-cappln_acchrdw_ume"></a>是提高业务效率，但业务效率往往难以直接量化。因此，我们用加速器利用率作为间接指标。它大致等于加速器忙碌时间占比，可以汇总到某款产品使用的所有加速器上。举例来说，可采用一周内占用率的第 95 百分位（7d95）作为目标。单靠利用率容易鼓励无效的忙碌，因此我们还用一套损耗分析框架来衡量。

<!-- English original
In our capacity model, we begin with a theoretical baseline of 100% utilization. We then characterize any deviation from this baseline as a loss. By categorizing these losses, we can identify which are unavoidable and which can be mitigated through engineering investment. We generally categorize these into six primary losses, described in the following sections.
-->

容量模型以理论上 100% 的利用率为基线，将所有偏离基线的情况视为损耗。对损耗分类后，就能分辨哪些不可避免，哪些可以通过工程投入来缓解。接下来介绍六类主要损耗。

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

模型服务<a id="ref-met_buseff"></a>很难让所有可用硬件都保持 100% 利用率，同时避免大量推理错误或延迟尖峰。安全上限随模型及配置而异。延迟 SLO 严格的实时推理，可能在利用率达到 50% 时就遇到排队瓶颈。异步批处理则可以安全地接近 90%。这种差异既来自运维取舍，也来自物理限制。严格的延迟目标要求使用更小、效率更低的批次。生成式模型的自回归解码受到内存带宽限制。大模型还存在难以避免的芯片间通信及主机 I/O 瓶颈。实际安全上限与 100% 之间的差值就是最大利用率损失。

<!-- English original
The recommended solution to minimize the max utilization loss is to frequently load-test key models with representative traffic. Implementing a redline canary—a subset of production instances pushed to failure—helps identify the true breaking point. Ideally, automate this within the CI/CD process to detect regressions in new model releases.
-->

为减少这类损失，建议经常用有代表性的流量对关键模型做负载测试。也可以选少量生产实例进行极限金丝雀测试，逐步提高负载直至实例无法正常服务，以识别真正的临界点。最好把这类测试纳入 CI/CD 流程，以自动识别新模型发布引入的退化。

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

模型部署通常按预测需求配备容量。如果产品功能延期，或用户使用量的增长慢于预期，就会留下上线预留的容量，并造成过量配置。

<!-- English original
Recommended solutions include:
-->

可以采取以下措施。

<!-- English original
**Preemptible workloads**
-->

**可抢占的工作负载**

<!-- English original
Use unlaunched or buffer capacity for valuable but interruptible work such as model training, evaluations, or batch processing.
-->

用尚未上线的容量或上线预留容量处理有价值但可中断的工作，例如模型训练、评估和批处理。

<!-- English original
**Pooled capacity**
-->

**共享容量池**

<!-- English original
Unlock unused capacity for use by other teams (mutual benefit) rather than hoarding it within a specific product silo.
-->

把产品暂时用不到的闲置容量开放给其他团队使用，让各团队都能受益。

<!-- English original
**Step-wise growth**
-->

**分阶段扩容**

<!-- English original
Provision capacity in steps aligned with the actual launch ramp, rather than 100% up front.
-->

按照实际的上线进度逐批配置容量，避免一开始就配足预测需求的 100%。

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

为保障可靠性，SRE 团队传统上采用 *N* + 1 冗余配置，使最大的一块隔离故障域发生故障时，系统仍能满足全部需求。对超大规模 AI 工作负载来说，维持这部分闲置冗余的成本非常高。

<!-- English original
Recommended solutions include:
-->

可以采取以下措施。

<!-- English original
**Smaller failure domains**
-->

**缩小故障域**

<!-- English original
Using a greater *N* reduces the percentage overhead of the +1. However, it also increases the risk of losing more than one failure domain.
-->

增大 *N* 可以降低额外一份冗余的比例，但也会增加多个故障域同时失效的风险。

<!-- English original
**Scope reduction**
-->

**缩小冗余范围**

<!-- English original
Limit the scope of the redundancy requirements to applicable workload criticality or user class.
-->

根据工作负载的重要程度和用户等级，只对确有需要的场景设置冗余要求。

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

在解耦式模型服务等较先进的架构中，预填充（处理提示词）和解码（生成词元）阶段可以独立扩缩容。这通常比两个阶段交错执行的服务方式性能更好。但如果两阶段的资源比例与流量构成不匹配，就会产生瓶颈和闲置容量。

<!-- English original
The recommended solution is to continuously monitor production bottlenecks and adjust the ratio of prefill to decode servers. Verify these ratios via load testing with representative traffic mixes.
-->

持续监控生产瓶颈，并调整预填充和解码服务器的比例。再用有代表性的流量组合做负载测试，验证这一比例。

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

即使总容量足够，负载均衡效果不佳也会造成热点。有的副本不堪重负，有的却仍然闲置。AI 推理尤为容易遇到这种情况，因为提示词长度和解码步数不同，请求的开销可能相差很大。生成式 AI 服务还高度依赖键值缓存（KV cache）。它保存会话历史或共享的提示词前缀，避免重复计算词元。路由因此需要在优先命中本地缓存和均匀分配计算负载之间权衡。轮询等简单算法无法充分考虑请求开销的差异，集群只好额外配置容量，以支撑负载最高的副本。

<!-- English original
Recommended solutions include:
-->

可以采取以下措施。

<!-- English original
**Advanced algorithms**
-->

**动态负载均衡算法**

<!-- English original
Move away from Round Robin toward dynamic algorithms such as Least-Loaded or Peak Exponential Weighted Moving Average (EWMA) that account for current server load.
-->

用最小负载或峰值指数加权移动平均（EWMA）等动态算法代替轮询，把服务器当前的负载纳入路由决策。

<!-- English original
**Cost-aware routing**
-->

**按请求成本路由**

<!-- English original
Implement load balancers that inspect request characteristics (e.g., input token count) to predict cost and distribute heavy queries more intelligently.
-->

让负载均衡器检查输入词元数等请求特征，以估算开销，更合理地分配开销较大的查询。

<!-- English original
**Global traffic shaping**
-->

**全局流量调节**

<!-- English original
Use global load balancers to smooth out regional traffic imbalances, shifting load to underutilized regions when latency budgets allow.
-->

用全局负载均衡器平滑各地区的流量差异，在延迟预算允许时把负载转移到利用率较低的地区。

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

每个大语言模型都有最低服务资源需求。通常，一个大实例比多个分散的小实例更高效。大型基础模型的最低资源需求往往很高，例如一个集群就要 100 个芯片。如果 Gmail 和 Chat 分别部署同一个模型，两个产品都未充分利用各自的实例，两套部署中余下的容量就会浪费。

<!-- English original
Recommended solutions include:
-->

可以采取以下措施。

<!-- English original
**Model consolidation**
-->

**整合模型**

<!-- English original
Limit the number of unique model variants deployed in production.
-->

限制生产环境中部署的不同模型变体的数量。

<!-- English original
**Prompt engineering over fine-tuning**
-->

**优先采用提示词工程**

<!-- English original
Encourage the use of system prompts to customize a single general model for multiple use cases, rather than deploying separate specialized models for every feature.
-->

优先用系统提示词调整同一个通用模型，让它适应多个使用场景，减少为每项功能单独部署专用模型的需求。

<!-- English original
**Multitenant serving**
-->

**多租户模型服务**

<!-- English original
Explore sharing model deployments across different products to avoid fragmentation<a id="ref-id2804"></a><a id="ref-id2805"></a><a id="ref-id2806"></a> at the infrastructure level.
-->

探索让不同产品共用同一套模型部署，避免<a id="ref-id2804"></a><a id="ref-id2805"></a><a id="ref-id2806"></a>基础设施层的容量碎片化。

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

如果让不同团队和产品各自<a id="ref-id2807"></a><a id="ref-id2808"></a>管理大量不同类型的加速器，容易造成资源闲置，也难以把容量调到最需要的地方。集中管理加速器集群，可以建立大规模的共享容量池。汇聚资源能发挥统计复用的作用，平滑不同用户的需求峰值，提高整个集群的利用率。

<!-- English original
This shared model, often managed by a central function, enables more agile resource allocation, allowing capacity to be dynamically shifted to areas with the highest impact or most pressing needs. This approach breaks down silos and ensures that expensive hardware is not sitting idle in one part of the organization while another is starved of resources.
-->

这种共享模式通常由中央团队负责，比独立管理更便于调配资源。团队可以将容量动态转移到影响最大或需求最迫切的地方，避免组织的一部分闲置昂贵硬件，而另一部分却无资源可用。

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

AI 硬件<a id="ref-acchrdw_fngblt"></a><a id="ref-hdwr_fng"></a>更新换代很快，架构也很多样。把机器学习工作负载与特定类型、特定代际的硬件紧密绑定时，需要权衡优化成本与调度弹性。针对单一平台优化耗时，且主要依赖人工，也会限制容量规划和调度可用的选择。

<!-- English original
Hardware fungibility aims to abstract away the specifics of the underlying accelerator, allowing workloads to run seamlessly across different types (TPU versus GPU) and generations. This decoupling is crucial for:
-->

加速器硬件的可替代性，是指通过抽象隐藏底层硬件差异，使工作负载可以在不同类型（例如 TPU 和 GPU）及不同代际的加速器上顺畅运行。这种解耦有以下作用。

<!-- English original
**Supply chain resilience**
-->

**增强供应链韧性**

<!-- English original
It reduces dependence on a single type of chip.
-->

降低对单一芯片类型的依赖。

<!-- English original
**Cost optimization**
-->

**优化成本**

<!-- English original
It enables opportunistic scheduling on the most cost-effective hardware available. Accelerator flexibility also improves your negotiating position and reduces costs overall.
-->

有机会把作业调度到当前性价比最高的硬件上。可选择的加速器越多，采购议价空间就越大，整体成本也越有可能降低。

<!-- English original
**Improved schedulability**
-->

**提高调度灵活性**

<!-- English original
This increases the pool of available resources for any given job.
-->

扩大每个作业可以使用的资源池。

<!-- English original
**Simplified capacity planning**
-->

**简化容量规划**

<!-- English original
This allows planning based on aggregate compute needs rather than specific hardware.
-->

团队可按总体计算需求规划容量，减少对具体硬件型号的依赖。

<!-- English original
Achieving fungibility requires either software abstractions and compiler support, or a dedicated team to implement platform-specific, high-performance kernels for each target accelerator. Technologies like XLA play a vital role by compiling ML models to run efficiently across various hardware configurations. Platform-level initiatives to standardize datacenter infrastructure, power, and cooling also contribute to making hardware<a id="ref-id2809"></a><a id="ref-id2810"></a> more interchangeable.
-->

要实现可替代性，需要软件抽象和编译器支持，或者由专门团队针对每种目标加速器实现高性能计算内核。XLA 等技术很重要，因为它们可以将机器学习模型编译成适合多种硬件配置的高效代码。在平台层统一数据中心基础设施、供电和散热条件，也有助于<a id="ref-id2809"></a><a id="ref-id2810"></a>提高硬件的可替代性。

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

系统扩大到一定规模后，<a id="ref-id2811"></a><a id="ref-id2812"></a>依靠人工为大语言模型规划容量就可能难以为继。

<!-- English original
A possible approach is to instrument the inference engine to report cost per query. Capacity automation then projects organic demand (the natural, gradual growth of existing traffic), and adds in planned inorganic launches (step-function increases driven by new features, model upgrades, or onboarding large tenants). The automation then proposes a capacity deployment plan based on these inputs. To estimate the expected inorganic growth from new features, we track the capacity usage of servers running small-percentage experiments for a feature and extrapolate the cost to a full deployment. This automation ([Figure 20-3](#ref-ch20_fig03)) handles medium-term sizing (baseline capacity), while autoscaling manages short-term spikes.
-->

一种做法是为推理引擎添加埋点，记录每次查询的资源开销。自动化系统先预测既有流量自然增长带来的需求，再纳入新功能上线、模型升级和大客户接入等计划事件带来的阶跃式增长。据此，系统生成容量部署建议。估算新功能的新增需求时，我们跟踪承载小比例实验流量的服务器用了多少容量，再推算全量上线后的成本。这套自动化流程（见[图 20-3](#ref-ch20_fig03)）负责确定中期的基线容量，自动伸缩则负责应对短期流量峰值。

<!-- English original
<a id="ref-ch20_fig03"></a>
![Diagram illustrating the flow of capacity planning, showing the interaction between organic and inorganic demand, order accelerators, allocation processes, and production endpoints.](assets/sre2_2003.png)
-->

<a id="ref-ch20_fig03"></a>
![容量规划流程图，展示自然增长和计划事件带来的需求如何影响加速器采购、容量分配和生产端点。](assets/sre2_2003.png)

<!-- English original
**Figure 20-3. Automating capacity planning**
-->

**图 20-3　容量规划自动化**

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

为 CPU 工作负载设计的传统<a id="ref-acchrdw_schd"></a><a id="ref-mlwrkld_shdlr_ftrs"></a><a id="ref-schdlrs_mlwrklds"></a>调度器通常缺乏高效管理机器学习加速器所需的调度原语，容易造成作业装箱不合理、利用率偏低。<sup><a id="ref-id2813-marker"></a>[12](#ref-id2813)</sup> 机器学习工作负载有特殊的调度需求，比较重要的能力如下。

<!-- English original
**Topology-aware scheduling**
-->

**拓扑感知调度**

<!-- English original
Many large-scale training jobs require a specific network topology between accelerator chips—for example, TPU slices connected via high-speed inter-chip interconnect (ICI) links. The scheduler must understand these topology constraints to place jobs on a set of machines that meet the necessary requirements.
-->

许多大规模训练作业要求加速器芯片之间采用特定的网络拓扑。例如，一组 TPU 芯片可能需要通过高速芯片间互连（ICI）链路连接。调度器必须识别这些约束，将作业放到符合要求的一组机器上。

<!-- English original
**Gang scheduling**
-->

**成组调度**

<!-- English original
For tightly coupled distributed training jobs, all tasks must be scheduled simultaneously.
-->

对于紧密耦合的分布式训练作业，调度器必须同时安排所有任务。

<!-- English original
**Goodput-aware scheduling**
-->

**考虑有效计算的调度**

<!-- English original
The scheduler prioritizes jobs based on their progress and likelihood of completion, especially in environments with frequent preemptions and high workload contention.
-->

调度器根据作业进度和完成的可能性决定优先级。任务频繁遭到抢占、资源争用严重时，这尤其重要。

<!-- English original
**Accelerator topology defragmentation**
-->

**整理加速器拓扑碎片**

<!-- English original
The scheduler actively manages job placement to keep large groups of contiguous accelerators available for large-model <a id="ref-id2814"></a><a id="ref-id2815"></a> <a id="ref-id2816"></a>training and inference.
-->

调度器主动调整作业放置位置，保留大组连续可用的加速器，以支持大模型<a id="ref-id2814"></a><a id="ref-id2815"></a><a id="ref-id2816"></a>训练和推理。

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

除了提高集群管理和调度的整体效率，<a id="ref-id2817"></a><a id="ref-id2818"></a>优化单个机器学习作业的组织和运行方式也能带来明显收益。

<!-- English original
Bin packing multiple models from the same serving unit can dramatically improve accelerator utilization, particularly for inference workloads where individual models may not have enough traffic to fully saturate the hardware. This requires effective resource isolation between models,<sup><a id="ref-id2819-marker"></a>[13](#ref-id2819)</sup> intelligent bin packing of models within a server based on their resource footprints (HBM, compute), and the dynamic loading and unloading of models.
-->

把属于同一服务单元的多个模型装到同一台服务器上，可以大幅提高加速器利用率。对推理尤其如此，因为单个模型的流量可能不足以让硬件满负荷运行。这需要有效隔离模型之间的资源，<sup><a id="ref-id2819-marker"></a>[13](#ref-id2819)</sup>按照各模型的高带宽内存（HBM）和算力需求合理装箱，并能动态加载或卸载模型。

<!-- English original
ML accelerator fleets may run a mix of production-critical jobs and lower-priority workloads, for example running training and research jobs in the spare capacity left by occasional dips in serving demand. Effective preemption mechanisms are essential to ensure high-priority jobs can access resources when needed. For long-running training jobs, preemption must be paired with frequent and efficient checkpointing to minimize lost work. The ability to quickly save and restore state is crucial for maintaining high fleet productivity.
-->

机器学习加速器集群可以混合运行关键生产作业和较低优先级的负载。例如，服务需求暂时下降时，可用闲置容量运行训练或研究作业。有效的抢占机制能够确保高优先级作业在需要时拿到资源。对于长时间运行的训练作业，要结合频繁且高效的检查点保存，尽量减少因抢占而损失的计算。快速保存和恢复状态对保持集群生产效率很重要。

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

AI 基础设施的耗电<a id="ref-aiinf_eccons"></a><a id="ref-enrgcons_aiinfr"></a>是行业面临的一项实际挑战。它牵涉容量规划、基础设施设计和电网的物理上限，是 SRE 需要考虑的重要问题。我们需要重新审视如何为数据中心配置资源、如何运行和优化它们。这也提供了一个机会。SRE 团队可以利用 AI 工作负载本身的灵活性，将需求响应能力纳入容量规划，从而提高电网安全性。<sup><a id="ref-id2820-marker"></a>[14](#ref-id2820)</sup> 本节介绍用电格局的变化、如何把供电作为重要的资源约束加以管理，以及用电超过供给时可用来防止故障的安全机制。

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

随着机器学习工作负载越来越多，数据中心的用电模式发生了很大变化。过去相较于其他资源，电力较为充足，如今它本身也成了瓶颈。从单台机器来看，一方面芯片数量增加，另一方面单芯片的功耗也在上升。一台典型的机器学习服务器，其功耗可超过仅配备 CPU 的服务器的三倍。

<!-- English original
ML machines have stringent colocation requirements. A classical CPU-only serving workload can make progress independently of the presence of other machines. The smallest unit of fungibility is one machine. An ML training workload, however, can only proceed when all of its required machines are present on the same network, or at least within very close proximity. Its smallest unit of fungibility is much larger, often on the order of thousands of machines. This typically means thousands of machines, all of which need to be located on the same electrical grid. Assuming a workload requires 1,000 machines, this means the minimally useful energy footprint is roughly 3,000 times higher (3× higher consumption × 1,000 machines) than that of a classical CPU workload. Datacenter designs grow larger to accommodate this increased energy need.
-->

机器学习服务器对共置有严格要求。传统的纯 CPU 服务负载可在一台机器上独立运行，能够调换的最小单位就是一台机器。机器学习训练则往往需要所有机器接入同一网络，或者至少在网络拓扑上彼此很近。能够作为一组调换的最小资源规模通常大得多，可达数千台机器，而这些机器往往都要接入同一电网。以需要 1,000 台机器的工作负载为例，其最低可用功率规模约为传统 CPU 工作负载的 3,000 倍，即单机功耗为 3 倍，再乘以 1,000 台。数据中心需要扩大规模，才能满足增长的用电需求。

<!-- English original
Usage patterns also differ. While serving CPU workloads usually follows a daily peak-and-trough pattern, ML training workload usage is more like a massive square wave, with power fluctuations in the 10s of megawatts and near-instantaneous ramp speeds.<sup><a id="ref-id2821-marker"></a>[15](#ref-id2821)</sup> Sudden power consumption increases and decreases can have drastic impacts, such as reducing the lifespan of TPUs or GPUs due to constant thermal fluctuations and damaging rack and datacenter equipment. Outside the datacenter, the grid and utilities can be affected as well. Large energy consumers have long had interruptible power agreements in place with suppliers. Creating a demand response plan is thus a critical part of planning for large datacenters, the power grid, and energy generation in order to reduce costly infrastructure investment, alleviate transmission congestion, enhance operational reliability, and support decarbonization goals.<sup><a id="ref-id2822-marker"></a>[16](#ref-id2822)</sup> To learn more about Google’s <a id="ref-id2823"></a>sustainability efforts in these and other areas, follow [Google Sustainability](https://sustainability.google).
-->

纯 CPU 服务负载的用电通常随每日的高峰和低谷波动，机器学习训练的用电曲线却更像大幅度的方波，可在近乎瞬间出现数十兆瓦的变化。<sup><a id="ref-id2821-marker"></a>[15](#ref-id2821)</sup> 功率骤升骤降可能造成严重影响，例如反复的温度波动会缩短 TPU 或 GPU 的寿命，也可能损坏机架和数据中心设备。影响还可能波及电网和供电企业。大型用电客户很早就开始与供应商签订可中断供电协议。因此，对大型数据中心、电网和发电设施而言，制定需求响应计划是一项关键工作。它既能减少昂贵的基础设施投资、缓解输电拥塞，也有助于提高运行可靠性、支持脱碳目标。<sup><a id="ref-id2822-marker"></a>[16](#ref-id2822)</sup> 如需了解 Google 在这些领域及其他方面的<a id="ref-id2823"></a>可持续发展工作，可参阅 [Google Sustainability](https://sustainability.google)。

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

电力已成为<a id="ref-id2824"></a>硬件和软件共同面临的瓶颈，传统的优化策略也需要调整。基本思路是按实际使用情况进行电力超额订配，使所配置的机器数量超过按满负荷估算的供电承载量。

<!-- English original
To better understand what this means in practice, let’s consider an analogy. Selling 105 tickets for a flight with only 100 seats is analogous to provisioning 105 machines when the available power capacity can only support 100. Passengers who do not show up due to unforeseen delays or last-minute emergencies are akin to underutilized machines, resulting in lower-than-expected power consumption.
-->

可以把这想成机票超售。一趟只能容纳 100 名乘客的航班卖出 105 张票，就像供电容量只够 100 台机器满载，却配置了 105 台。乘客可能因耽搁或临时有事而未能登机，一些机器也可能没有充分使用，因此实际用电会比满载估计少。

<!-- English original
Some passengers are more flexible about their departure time, and are fine with taking a later flight. These are analogous to batch jobs that are flexible about when they are scheduled.
-->

有些乘客对出发时间要求不高，愿意改坐后面的航班。这类似于可以灵活安排运行时间的批处理作业。

<!-- English original
What about failure cases? If all 105 passengers show up, 5 passengers will not have seats. They won’t be happy, and the airline will have to pay them compensation. However, this extra expense is offset by the additional ticket sales in normal operations, so the airline is willing to occasionally accept this outcome.
-->

如果 105 名乘客全部到场，就有 5 人没有座位。航空公司需要向他们赔偿。通常，多卖机票带来的收入足以弥补这笔额外开支，因此航空公司愿意承担偶尔出现这种情况的成本。

<!-- English original
In datacenters, it’s possible for all machines to experience simultaneous utilization spikes. In this case, some workloads may have to be forcibly shed to avoid exceeding the power rating of the power domain. This may result in a reduction of workload availability (while not necessarily violating SLOs), analogous to the airline needing to compensate passengers who don’t have seats.
-->

数据中心内的机器也可能同时出现利用率尖峰。为了避免超过供电域的额定功率，系统可能必须强制卸载部分工作负载。这可能降低工作负载的可用性，但未必违反 SLO。其代价类似于航空公司为没有座位的乘客支付补偿。

<!-- English original
Continuous and accurate power monitoring, along with a latency-sensitive feedback loop for software-triggered power reduction, is required to act quickly and reduce power consumption before a circuit breaker trips.
-->

系统需要持续准确地监控功率，并建立响应足够快的反馈回路，让软件及时触发负荷削减，在断路器跳闸前降低功耗。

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

因供电容量<a id="ref-id2825"></a>不足造成的不可用，与其他服务中断一样，应计入工作负载 SLO 的错误预算。供电故障常会导致许多负载发生相关的同步故障。对这类故障敏感的服务应跨供电域配置冗余，例如分布在不同的机架、机架列或母线槽上。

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

功耗与机器利用率之间<a id="ref-id2826"></a>并非线性关系。这会影响我们如何提高单位功率所能获得的计算性能，见[图 20-4](#ref-ch20_fig04)。

<!-- English original
<a id="ref-ch20_fig04"></a>
![Graph showing the relationship between normalized GCU utilization and normalized power utilization, illustrating the non-linear increase in power consumption with machine utilization, and highlighting the median power utilization curve.](assets/sre2_2004.png)
-->

<a id="ref-ch20_fig04"></a>
![归一化 GCU 利用率与归一化功率使用率的关系图，展示功耗随机器利用率非线性增长，并标出功率使用率的中位曲线。](assets/sre2_2004.png)

<!-- English original
**Figure 20-4. Performance per unit of power**
-->

**图 20-4　单位功率的计算性能**

<!-- English original
The Y-intercept is machine idle power (power utilization at 0% machine utilization). A machine idling at 0% utilization still consumes a nontrivial amount of power. The power consumption curve flattens at higher machine utilization. For example, increasing machine utilization from 75% to 80% only marginally increases power consumption, while increasing utilization from 30% to 35% causes a much larger increase. This means machines should run at as high a utilization as possible to make power consumption more efficient, maximizing FLOPS per watt. However, machine utilization is capped for performance reasons. Multitenancy, common in CPU-only workloads but less common in ML training, frequently results in machine isolation failures (e.g., kernel lock contention, CPU access contention, memory bandwidth saturation) between workloads, which only become evident at higher machine utilization.
-->

纵轴截距表示机器闲置时的功耗。即使机器利用率为 0%，它仍会消耗相当一部分电力。机器利用率较高时，功耗曲线趋缓。例如，利用率从 75% 增到 80% 只会略微增加功耗，从 30% 增到 35% 则会增加更多。提高机器利用率有助于改善用电效率，提高每瓦可完成的浮点运算次数。然而，机器利用率还受性能约束。纯 CPU 负载常采用多租户模式，机器学习训练则较少。多租户负载在高利用率下更容易暴露隔离问题，例如内核锁争用、CPU 资源争用或内存带宽饱和。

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

用电优化中最重要的<a id="ref-aiinf_ecc_sftcons"></a>安全原则是，在功耗超过供电容量时，系统要能及时检测并迅速削减负荷，避免物理断路器跳闸以及随之而来的长时间恢复。

<!-- English original
Power-related failures, whether due to excessive consumption (e.g., from oversubscription) or the failure of underlying infrastructure (e.g., a transformer going offline) are abrupt and ungraceful. Recovery from unclean machine shutdowns is lengthy and messy. Rebooting complex software systems with complex dependency chains also increases recovery time.
-->

不论源于超额订配等导致的功耗过高，还是变压器停运等基础设施故障，供电中断都来得突然。机器非正常关机后，恢复通常既慢又复杂。软件系统的依赖链越复杂，重启需要的时间也越长。

<!-- English original
There are three main ways to curtail energy consumption through controlling software workloads: these should be combined to balance power reduction ability, reaction time, recovery time, and performance impact. Reaction time is particularly important, as a typical circuit breaker can withstand an excess of power or current for only a *few seconds* before it trips and the whole domain instantly loses power. The options are:
-->

可以通过控制软件工作负载来降低用电，主要有三种办法。应结合使用，权衡能够削减的功率、响应时间、恢复时间和性能影响。响应时间尤其重要。典型断路器只能承受*几秒钟*的功率或电流超限，随后便会跳闸，整个供电域也会立即失电。

<!-- English original
**Throttling**
-->

**限速**

<!-- English original
On ML machines, throttling accelerator compute (as opposed to host CPU or accelerator memory) is the most power-effective approach because it targets the most power-hungry part of the machine. This results in immediate power reduction (within milliseconds) and rapid power restoration once throttling ends. It allows granular power consumption reduction down to approximately machine idle power (power consumption at 0% machine utilization). However, the performance impact in relation to throttle depth is difficult to establish.
-->

对机器学习服务器来说，限制加速器的计算量最能降低功耗，因为它针对的是机器中最耗电的部件。几毫秒内即可降低功耗，解除限速后也能迅速恢复。这种方法可以细致调节功耗，最低可接近机器闲置功耗，也就是利用率为 0% 时的功耗。不过，不同限速幅度会造成多大的性能损失，较难准确预估。

<!-- English original
**Task termination**
-->

**终止任务**

<!-- English original
With this approach, you assign workloads a priority ordering and successively terminate tasks (via the SIGKILL signal) within each priority band, checking whether power consumption has decreased below a safe threshold. If not, you move on to the next priority band. The loop of task termination and power consumption checks takes on the order of seconds to take effect. When all workloads on a machine have been removed, power consumption is reduced to machine idle power.
-->

先为工作负载划分优先级，再逐级使用 SIGKILL 信号终止任务。每处理一个优先级，就检查功耗是否降到安全阈值以下。如果还未降下来，就继续处理下一优先级。终止任务和复查功耗这一循环通常在数秒内见效。一台机器上的全部工作负载都移除后，其功耗会降到闲置水平。

<!-- English original
**Machine shutdown**
-->

**关闭机器**

<!-- English original
Shutting down a machine is the only way to remove the remaining idle power consumption. Since the machines must be shut down within seconds, care must be taken to verify that the shutdown is clean and the machines can be booted up without issue.
-->

要消除余下的闲置功耗，只能关闭机器。关机需在数秒内完成，因此应确认机器能够干净地关机，并在之后正常启动。

<!-- English original
The overall goals when managing energy consumption are to minimize performance loss per kW shed and to shed as little power as possible in order to reduce power consumption to safe levels.
-->

管理用电的总体目标是，把功耗降至安全水平，同时尽量少削减功率，并尽量降低每削减一千瓦所带来的性能损失。

<!-- English original
Upon detection of a power event, the demand response plan kicks in. First, throttling is employed to quickly reduce power consumption, minimizing unnecessary workload shedding during transient events such as sags or swells. If the power event persists for more than five seconds, the task termination sequence or machine shutdown procedure is initiated. The choice between task termination and machine shutdown depends on whether the datacenter has been provisioned <a id="ref-id2827"></a><a id="ref-id2828"></a>to support machine idle power during a power shortage.
-->

检测到供电事件后，需求响应计划随即启动。先通过限速快速降低功耗，避免在电压骤降或骤升等瞬态事件中不必要地卸载工作负载。如果供电异常持续超过 5 秒，就启动任务终止或关机流程。到底采用哪种方式，取决于数据中心在供电短缺时是否有容量<a id="ref-id2827"></a><a id="ref-id2828"></a>维持机器的闲置功耗。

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

Google 长期推广[安全 AI 框架（SAIF）](https://saif.google)，帮助团队<a id="ref-id2829"></a><a id="ref-id2830"></a>正确认识 AI 风险，并以负责任的方式构建和部署系统。AI，尤其是大语言模型和生成式 AI，进入生产环境后，既带来了新挑战，也加剧了既有风险。SRE 团队要可靠、安全地构建和运行 AI 服务，需要借助 SAIF 在组织规模上识别和缓解这些风险。本节讨论生产环境中的威胁、平台可以提供的防护能力，以及不断变化的合规要求。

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

传统系统<a id="ref-aisys_sec_chlngs"></a><a id="ref-sec_aisyschal"></a>中，窃取行为通常以用户数据为主要目标。在 AI 系统里，模型及其训练数据同样需要大量投入，也是有价值的知识产权。这些机器学习资产可能成为主要攻击目标，因此需要在整个生命周期内加以保护，防止模型被直接窃取，并检测未经授权的访问。

<!-- English original
AI systems also introduce architectural patterns and dependencies that significantly expand the attack surface. Unlike traditional APIs with strictly typed inputs, AI APIs are often open-ended and flexible, designed to accept natural language and other unstructured inputs. Crucially, the architecture of these systems creates a fundamental vulnerability by blending control logic with user data. In this environment, the system prompt—which serves as the foundational configuration and operating boundary for the model—is processed through the same channel as user input. This mixture of instructions and data makes it exceptionally difficult to prevent the model from treating a user’s malicious input as a legitimate override of its original system constraints. This flexibility makes these systems prone to prompt injection, where malicious inputs manipulate the model into overriding its system instructions or safety filters. Mitigating these types of risks requires a layer to check model inputs and outputs, such as Google Cloud Armor.<sup><a id="ref-id2831-marker"></a>[17](#ref-id2831)</sup>
-->

AI 系统的架构和依赖关系也扩大了攻击面。传统 API 通常严格限制输入类型，AI API 则常接收自然语言等开放式的非结构化输入。系统提示词负责设定模型的运行规则和边界，却与用户输入通过同一渠道处理。当指令和数据混在一起时，模型很难可靠地区分授权的系统约束和来自用户的恶意输入。这会带来提示词注入风险，导致系统指令或安全过滤失效。缓解这类风险需要在模型输入和输出处设置检查层，例如使用 Google Cloud Armor。<sup><a id="ref-id2831-marker"></a>[17](#ref-id2831)</sup>

<!-- English original
Beyond the input layer, the composition of AI systems introduces other risks, including:
-->

除了输入层之外，AI 系统的组成方式还会带来以下风险。

<!-- English original
**Supply chain vulnerabilities**
-->

**供应链风险**

<!-- English original
AI systems rely heavily on a complex supply chain of pretrained models, open source datasets, and third-party frameworks. SREs must treat these external dependencies with the same scrutiny as binary imports, as compromised weights and poisoned datasets can introduce backdoors that are difficult to detect through existing processes.
-->

AI 系统高度依赖预训练模型、开源数据集和第三方框架等构成的复杂供应链。SRE 团队应该像审查引入的二进制依赖一样审查这些外部依赖。遭到篡改的权重和被投毒的数据集可能引入后门，而既有流程很难发现这些问题。

<!-- English original
**Agentic risks**
-->

**智能体风险**

<!-- English original
The shift toward agents that interact with external systems (via protocols like the Model Context Protocol) creates new trust boundaries. When agents interact with other agents (agent-to-agent), the complexity of these trust relationships multiplies. Production owners should consider the blast radius of an autonomous agent that has permission to invoke tools or modify state in other systems. Consider [Figure 20-5](#ref-ch20_fig05), which illustrates our defense-in-depth approach for handling agentic and dynamic code execution risks.
-->

智能体通过模型上下文协议（MCP）等协议与外部系统交互，由此产生新的信任边界。智能体之间互相调用时，信任关系会更加复杂。生产系统负责人应评估自主智能体调用工具或修改其他系统状态的权限，及其可能影响的范围。[图 20-5](#ref-ch20_fig05)展示了我们如何通过纵深防御来应对智能体和动态代码执行带来的风险。

<!-- English original
**Dynamic code execution**
-->

**动态代码执行**

<!-- English original
Perhaps most critical for production stability is the trend of systems that generate and execute code on the fly to perform tasks like data analysis. This effectively introduces remote code execution as a feature rather than a bug. Without rigorous sandboxing and resource constraints, this capability presents a significant risk to the entire underlying infrastructure.
-->

对生产稳定性影响尤其大的是，越来越多系统会在运行时生成并执行代码，完成数据分析等任务。远程执行代码由此成为系统主动提供的功能。如果缺少严格的沙箱隔离和资源约束，这项能力会给底层基础设施带来严重风险。

<!-- English original
<a id="ref-ch20_fig05"></a>
![Diagram illustrating Google's layered AI agent security approach, emphasizing runtime policy enforcement, reasoning-based defenses, and testing for vulnerabilities.](assets/sre2_2005.png)
-->

<a id="ref-ch20_fig05"></a>
![Google 针对 AI 智能体的分层安全方案，包括运行时策略执行、基于推理的防御和漏洞测试。](assets/sre2_2005.png)

<!-- English original
**Figure 20-5. Google’s hybrid, defense-in-depth approach to AI agent security<sup><a id="ref-id2832-marker"></a>[18](#ref-id2832)</sup>**
-->

**图 20-5　Google 对 AI 智能体采用的混合式纵深防御方案<sup><a id="ref-id2832-marker"></a>[18](#ref-id2832)</sup>**

<!-- English original
These technical challenges exist within an unstable regulatory environment. AI regulation is immature and volatile, meaning compliance requirements can change at a moment’s notice. This uncertainty forces us to adopt a forward-looking design mindset. We cannot bake every compliance assumption deeply into the architecture; instead, we must build flexible systems that allow us to adapt security postures without requiring a complete rearchitecture<a id="ref-id2833"></a><a id="ref-id2834"></a> of the stack.
-->

这些技术挑战还处在不断变化的监管环境中。AI 监管尚在发展，合规要求可能随时调整。这要求我们在设计时考虑未来变化。系统要足够灵活，以便调整安全保障措施，无需为每次合规变化都重新设计整个技术栈。<a id="ref-id2833"></a><a id="ref-id2834"></a>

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

作为生产系统的<a id="ref-aisys_sec_polthrtmod"></a>最终负责人，SRE 团队很适合把安全与合规要求落实到实际运维中。为此，我们需要与其他工程团队密切合作，共同制定相关策略和威胁模型，再利用生产平台、监控和自动化方面的经验，把控制措施大规模落地，同时兼顾可靠性和长期维护。

<!-- English original
The most effective way to achieve these goals is by driving convergence onto common AI infrastructure and platform services. Just as SRE champions common platforms to optimize for resource efficiency, this same centralization allows for the uniform application of security postures and compliance requirements. By embedding controls directly into the model serving platform, we can ensure that capabilities such as audit logging, access transparency, and other enforceable constraints are scalable across a large number of applications and use cases.
-->

最有效的办法是推动团队采用通用 AI 基础设施和平台服务。SRE 一向通过共用平台提高资源效率。同样，集中建设也便于统一落实安全措施和合规要求。把控制措施直接内建到模型服务平台，审计日志、访问透明度和其他可强制执行的约束就能覆盖大量应用和使用场景。

<!-- English original
An example is Google’s Private AI Compute offering, which ensures inference payloads are inaccessible to insiders and infrastructure operators. This is achieved through the seamless platform support of trusted execution environments, which isolate the workload all the way down to the hardware layer. This cryptographic isolation guarantees that neither the sensitive user data nor the valuable model IP is visible in memory during processing, mitigating the risk of data exfiltration by insiders or compromised infrastructure.
-->

Google 的 Private AI Compute 就是一个例子。它通过可信执行环境将工作负载隔离到硬件层，防止内部人员或基础设施运维人员访问推理载荷。这种密码学隔离使得敏感用户数据和有价值的模型知识产权在处理过程中不会以可被这些人员或底层设施读取的形式暴露在内存中，从而降低内部人员或受入侵设施导致的数据泄露风险。

<!-- English original
However, mandating a centralized platform can introduce unaffordable friction and significantly reduce flexibility for individual teams engaged in fast-paced, frontier AI development. Balancing this trade-off is essential; locking down infrastructure too early can stifle the business velocity required to find product-market fit. It is therefore paramount to time the platformization of AI stack components carefully, accepting that during early exploratory stages, bespoke solutions might be the most practical <a id="ref-id2835"></a>path forward.
-->

不过，强制使用统一平台也可能带来过高的成本，并大幅降低前沿 AI 团队快速开发的灵活性。基础设施限制得太早，可能拖慢团队验证产品与市场匹配的进度。因此，何时将 AI 技术栈的组件纳入统一平台，需要谨慎判断。探索初期，定制方案仍可能是最实际的<a id="ref-id2835"></a>选择。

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

常规<a id="ref-id2836"></a><a id="ref-id2837"></a>可观测性难以满足 AI 特有的安全和合规需求。涉及大语言模型和智能体的系统往往不够透明，团队难以理解其行为，也难以及时发现异常。要更好地保障安全，需要同时为基础设施和 AI 专用组件及抽象层增设观测能力。例如，在妥善脱敏的前提下记录提示词和响应，记录智能体调用工具或 API 的输入输出，并尽可能保留可观测的推理或决策过程。

<!-- English original
This specialized observability data is critical for several reasons. It enables the detection of potential prompt injection attempts by analyzing input patterns and unexpected deviations in AI behavior. It also allows for auditing the actions taken by autonomous agents, ensuring they align with expected permissions and user intent. This observability data may need to be consumed in real time for time-critical detection. In this case, fast mechanisms such as semantic drift checks using embeddings or heuristic and regex filters are preferred. For more comprehensive detection, we can take advantage of advanced techniques such as model-as-a-judge, where an advanced ML model is used to assess the AI workflow and determine whether it entails any risk, including but not limited to security.
-->

这些数据可用于检查异常输入和意外行为，帮助发现潜在的提示词注入，也可用于审计自主智能体的操作，检查是否符合预期权限和用户意图。对时效敏感的检测，可以实时消费这些数据，使用开销较小的机制，例如基于嵌入向量的语义漂移检查、启发式规则或正则过滤。需要更全面的检查时，也可以让另一个机器学习模型充当评判者，评估 AI 工作流中是否存在安全风险或其他类型的风险。

<!-- English original
In the event of a security incident, this rich data is invaluable for forensics, helping us understand how an attack occurred and how to prevent future occurrences. Without this deep level of insight, securing and trusting complex AI systems becomes a near-impossible task.
-->

发生安全事件后，这些详细的数据也有助于取证，让团队弄清事件成因，并采取措施防止重演。复杂 AI 系统要获得安全保障和使用者信任，离不开这种深度的可观测性。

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

AI 和机器学习深刻改变了软件工程，SRE 也随之变化。过去，SRE 主要管理行为确定的软件。如今在迭代更快、资源更紧张的情况下，SRE 还要为具有概率性行为的 AI 工作负载设计可靠性保障。需要权衡的根本问题仍很熟悉。业务要求快速部署功能，运维还要兼顾可靠性和效率。

<!-- English original
Even if conceptually the same, the shift to supporting AI has necessitated deep technical and operational adaptations across the SRE toolbelt. Reliability is no longer a binary measure; it now encompasses quality and nondeterministic outcomes informed by tailored SLOs and specialized latency metrics for serving.<sup><a id="ref-id2838-marker"></a>[19](#ref-id2838)</sup> Robust qualification pipelines are now business-critical to safely deploy and manage the frequent updates of models and configurations, as well as to defend against losses from unmaterialized demand and fragmentation.
-->

基本目标相同，支持 AI 却要求在 SRE 的技术和运维方法上做出深入调整。可靠性的度量如今还要覆盖输出质量和不确定的结果，并设计合适的 SLO 及模型服务专用的延迟指标。<sup><a id="ref-id2838-marker"></a>[19](#ref-id2838)</sup> 稳健的验证流水线对业务也至关重要。团队既要借它安全地部署、管理频繁更新的模型和配置，也要避免预测需求未兑现和容量碎片化造成的损耗。

<!-- English original
The practices discussed in this chapter represent the early days of SRE for AI. We recognize we are operating in a nascent and rapidly evolving domain, and as the underlying models and architectures continue their super-exponential progression, we expect our established practices to mature and new ones to emerge. We look forward to what comes next.
-->

本章介绍的是 SRE 支持 AI 的早期实践。这个领域刚刚起步，变化很快。随着底层模型和架构继续以超指数速度发展，既有实践将不断成熟，也会出现新的方法。我们期待接下来的发展。

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-id2730"></a>
<sup>[1](#ref-id2730-marker)</sup> See Todd Underwood’s keynote address, [“SRE for ML: The First 10 Years and the Next 10”](https://oreil.ly/8vQt1) at SREcon21.
-->

<a id="ref-id2730"></a>
<sup>[1](#ref-id2730-marker)</sup> 参见 Todd Underwood 在 SREcon21 的主题演讲 [SRE for ML: The First 10 Years and the Next 10](https://oreil.ly/8vQt1)。

<!-- English original
<a id="ref-id2742"></a>
<sup>[2](#ref-id2742-marker)</sup> We’ll discuss scheduling primitives in [“Scheduling Primitives”](#ref-ch20_scheduling_primitives).
-->

<a id="ref-id2742"></a>
<sup>[2](#ref-id2742-marker)</sup> 本章的[调度原语](#ref-ch20_scheduling_primitives)一节会详细介绍。

<!-- English original
<a id="ref-id2743"></a>
<sup>[3](#ref-id2743-marker)</sup> Consider TorchTPU; see Claudio Basile et al., [“TorchTPU: Running PyTorch Natively on TPUs at Google Scale”](https://oreil.ly/rfCCg), Google for Developers blog, April 7, 2026.
-->

<a id="ref-id2743"></a>
<sup>[3](#ref-id2743-marker)</sup> 以 TorchTPU 为例，参见 Claudio Basile 等人的 [TorchTPU: Running PyTorch Natively on TPUs at Google Scale](https://oreil.ly/rfCCg)，Google for Developers 博客，2026 年 4 月 7 日。

<!-- English original
<a id="ref-id2744"></a>
<sup>[4](#ref-id2744-marker)</sup> Roy Frostig, Matthew James Johnson, and Chris Leary, [“Compiling Machine Learning Programs via High-Level Tracing”](https://oreil.ly/uMG89), SysML Conference, 2018.
-->

<a id="ref-id2744"></a>
<sup>[4](#ref-id2744-marker)</sup> Roy Frostig、Matthew James Johnson 和 Chris Leary，[Compiling Machine Learning Programs via High-Level Tracing](https://oreil.ly/uMG89)，SysML 会议，2018 年。

<!-- English original
<a id="ref-id2753"></a>
<sup>[5](#ref-id2753-marker)</sup> Wenxin Zhang et al., [“Distributed Load Balancing with Workload-Dependent Service Rates”](https://oreil.ly/jCFp_), in *Proceedings of the 26th ACM Conference on Economics and Computation* (2025).
-->

<a id="ref-id2753"></a>
<sup>[5](#ref-id2753-marker)</sup> Wenxin Zhang 等人，[Distributed Load Balancing with Workload-Dependent Service Rates](https://oreil.ly/jCFp_)，收录于第 26 届 ACM 经济与计算会议论文集，2025 年。

<!-- English original
<a id="ref-id2755"></a>
<sup>[6](#ref-id2755-marker)</sup> Christopher Olston et al., [“TensorFlow-Serving: Flexible, High-Performance ML Serving”](https://oreil.ly/t53PS), NIPS 2017 Workshop on ML Systems.
-->

<a id="ref-id2755"></a>
<sup>[6](#ref-id2755-marker)</sup> Christopher Olston 等人，[TensorFlow-Serving: Flexible, High-Performance ML Serving](https://oreil.ly/t53PS)，NIPS 2017 机器学习系统研讨会。

<!-- English original
<a id="ref-id2756"></a>
<sup>[7](#ref-id2756-marker)</sup> Distinct from production training, production serving is a technical term referring to models with a high expectation of responsiveness and serving interactive traffic.
-->

<a id="ref-id2756"></a>
<sup>[7](#ref-id2756-marker)</sup> 「生产模型服务」在这里特指面向交互式流量、需要迅速响应的模型服务，与「生产训练」是两个概念。

<!-- English original
<a id="ref-id2763"></a>
<sup>[8](#ref-id2763-marker)</sup> For example, the identification of model quality (performance/correctness) as the most relevant SLI for ML was noted by Todd Underwood in his SREcon22 presentation, “SRE and ML: Why It Matters” Presentation at USENIX SREcon22 EMEA, Amsterdam, Netherlands, October 2022. [*https://oreil.ly/9Qr2U*](https://oreil.ly/9Qr2U)
-->

<a id="ref-id2763"></a>
<sup>[8](#ref-id2763-marker)</sup> 例如，Todd Underwood 在演讲《SRE and ML: Why It Matters》中指出，模型质量（性能和正确性）是机器学习最相关的 SLI。该演讲于 2022 年 10 月在荷兰阿姆斯特丹举行的 USENIX SREcon22 EMEA 上发表。[演讲资料](https://oreil.ly/9Qr2U)

<!-- English original
<a id="ref-id2766"></a>
<sup>[9](#ref-id2766-marker)</sup> Arissa Wongpanich et al., [“Machine Learning Fleet Efficiency: Analyzing and Optimizing Large-Scale Google TPU Systems with ML Productivity Goodput”](https://oreil.ly/cDiLV), preprint, arXiv, April 20, 2025.
-->

<a id="ref-id2766"></a>
<sup>[9](#ref-id2766-marker)</sup> Arissa Wongpanich 等人，[Machine Learning Fleet Efficiency: Analyzing and Optimizing Large-Scale Google TPU Systems with ML Productivity Goodput](https://oreil.ly/cDiLV)，arXiv 预印本，2025 年 4 月 20 日。

<!-- English original
<a id="ref-id2767"></a>
<sup>[10](#ref-id2767-marker)</sup> For additional information, see D. Sculley et al., [“Hidden Technical Debt in Machine Learning Systems”](https://oreil.ly/tJdkL), in *Proceedings of the 29th International Conference Neural Information Processing Systems (NIPS)*, 2015.
-->

<a id="ref-id2767"></a>
<sup>[10](#ref-id2767-marker)</sup> 如需了解更多，可参阅 D. Sculley 等人的 [Hidden Technical Debt in Machine Learning Systems](https://oreil.ly/tJdkL)，收录于第 29 届国际神经信息处理系统会议（NIPS）论文集，2015 年。

<!-- English original
<a id="ref-id2769"></a>
<sup>[11](#ref-id2769-marker)</sup> Google Platforms and Devices, Google DeepMind, and Google Cloud, [“Google Private AI Compute: Extending On-Device Privacy with the Power of the Cloud”](https://oreil.ly/Ta64x) (2025).
-->

<a id="ref-id2769"></a>
<sup>[11](#ref-id2769-marker)</sup> Google Platforms and Devices、Google DeepMind 和 Google Cloud，[Google Private AI Compute: Extending On-Device Privacy with the Power of the Cloud](https://oreil.ly/Ta64x)，2025 年。

<!-- English original
<a id="ref-id2813"></a>
<sup>[12](#ref-id2813-marker)</sup> Bin packing refers to the process of intelligently scheduling and placing multiple distinct workloads—such as individual ML models—onto a shared set of hardware resources (e.g., servers or accelerators) based on their specific compute and HBM footprints. The goal of bin packing is to maximize overall hardware utilization and minimize fragmented, wasted capacity.
-->

<a id="ref-id2813"></a>
<sup>[12](#ref-id2813-marker)</sup> 装箱是依据各个工作负载的算力与高带宽内存（HBM）需求，将多个不同工作负载（如不同的机器学习模型）合理调度到一组共用的服务器或加速器上。目标是提高硬件整体利用率，减少碎片化造成的容量浪费。

<!-- English original
<a id="ref-id2819"></a>
<sup>[13](#ref-id2819-marker)</sup> While traditional isolation focuses on more standard resources (CPU, RAM, I/O, and network), AI serving environments introduce a more complex dimension of scarcity. Effective isolation must now account for *HBM* capacity and throughput, the *PCIe/interconnect bandwidth* used for constant weights and activations shuffling, and *accelerator core duty cycles* that operate independently of the host CPU. Failure to isolate these can lead to inter-model interference, where one model’s prefill phase starves another’s decode phase of memory bandwidth.
-->

<a id="ref-id2819"></a>
<sup>[13](#ref-id2819-marker)</sup> 传统隔离主要考虑 CPU、RAM、I/O 和网络等常规资源。AI 服务环境还要考虑 *高带宽内存（HBM）* 的容量和吞吐量、搬运权重及激活值所用的 *PCIe 或互连带宽*，以及独立于主机 CPU 的*加速器核心忙碌时间占比*。隔离不到位会导致模型相互干扰，例如一个模型的预填充占用了另一个模型解码所需的内存带宽。

<!-- English original
<a id="ref-id2820"></a>
<sup>[14](#ref-id2820-marker)</sup> For more information around demand response capabilities, see Michael Terrell, [“A New Milestone for Smart, Affordable Electricity Growth”](https://oreil.ly/80COk), *News from Google*, March 19, 2026.
-->

<a id="ref-id2820"></a>
<sup>[14](#ref-id2820-marker)</sup> 关于需求响应能力，参见 Michael Terrell 的 [A New Milestone for Smart, Affordable Electricity Growth](https://oreil.ly/80COk)，News from Google，2026 年 3 月 19 日。

<!-- English original
<a id="ref-id2821"></a>
<sup>[15](#ref-id2821-marker)</sup> Houle Gan and Parthasarathy Ranganathan, [“Balance of Power: A Full-Stack Approach to Power and Thermal Fluctuations in ML Infrastructure”](https://oreil.ly/TeCki), Figure 5, *Google Cloud Blog*, February 12, 2025.
-->

<a id="ref-id2821"></a>
<sup>[15](#ref-id2821-marker)</sup> 参见 Houle Gan 和 Parthasarathy Ranganathan 的 [Balance of Power: A Full-Stack Approach to Power and Thermal Fluctuations in ML Infrastructure](https://oreil.ly/TeCki)中的图 5，Google Cloud 博客，2025 年 2 月 12 日。

<!-- English original
<a id="ref-id2822"></a>
<sup>[16](#ref-id2822-marker)</sup> Xin Chen et al., [“Electricity Demand and Grid Impacts of AI Data Centers: Challenges and Prospects”](https://oreil.ly/W-E2y), preprint, arXiv, July 2, 2026.
-->

<a id="ref-id2822"></a>
<sup>[16](#ref-id2822-marker)</sup> Xin Chen 等人，[Electricity Demand and Grid Impacts of AI Data Centers: Challenges and Prospects](https://oreil.ly/W-E2y)，arXiv 预印本，2026 年 7 月 2 日。

<!-- English original
<a id="ref-id2831"></a>
<sup>[17](#ref-id2831-marker)</sup> For a codelab to get started with this quickly, see Abirami Sukumaran’s [“Building a Secure Agent System with Model Armor”](https://oreil.ly/RrUnS).
-->

<a id="ref-id2831"></a>
<sup>[17](#ref-id2831-marker)</sup> 快速入门可参考 Abirami Sukumaran 的实作教程 [Building a Secure Agent System with Model Armor](https://oreil.ly/RrUnS)。

<!-- English original
<a id="ref-id2832"></a>
<sup>[18](#ref-id2832-marker)</sup> Santiago Díaz, Christoph Kern, and Kara Olive, [“Google’s Approach for Secure AI Agents: An Introduction”](https://oreil.ly/mypXe) (2025).
-->

<a id="ref-id2832"></a>
<sup>[18](#ref-id2832-marker)</sup> Santiago Díaz、Christoph Kern 和 Kara Olive，[Google’s Approach for Secure AI Agents: An Introduction](https://oreil.ly/mypXe)，2025 年。

<!-- English original
<a id="ref-id2838"></a>
<sup>[19](#ref-id2838-marker)</sup> For more about model quality assessment, consult D. Sculley et al., [“Hidden Technical Debt in Machine Learning Systems”](https://oreil.ly/tJdkL), in *Proceedings of the 29th International Conference Neural Information Processing Systems (NIPS)*, 2015, as well as Eric Breck et al., [“Data Validation for Machine Learning”](https://oreil.ly/8RVLB), in *Proceedings of the 2nd SysML Conference*, 2019.
-->

<a id="ref-id2838"></a>
<sup>[19](#ref-id2838-marker)</sup> 关于模型质量评估，可参阅 D. Sculley 等人的 [Hidden Technical Debt in Machine Learning Systems](https://oreil.ly/tJdkL)，收录于第 29 届国际神经信息处理系统会议（NIPS）论文集，2015 年。也可参阅 Eric Breck 等人的 [Data Validation for Machine Learning](https://oreil.ly/8RVLB)，收录于第 2 届 SysML 会议论文集，2019 年。

<!-- English original
---

[← Previous](19-SRE-at-the-Tipping-Point.md) · [Contents](00-00-Contents.md) · [Next →](21-How-AI-Supports-SRE.md)
-->
