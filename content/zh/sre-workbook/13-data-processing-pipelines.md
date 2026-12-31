{
  "title": "第 13 章 数据处理流水线",
  "heading": "第 13 章 数据处理流水线",
  "weight": 22,
  "translationKey": "sre-workbook/13-data-processing-pipelines",
  "source": "https://learning.oreilly.com/library/view/the-site-reliability/9781492029496/ch13.html",
  "previous": "12-introducing-non-abstract-large-system-design",
  "following": "14-configuration-design-and-best-practices"
}

> **机器翻译**：本页为机器翻译初稿，部分内容已校订。

<!-- English original
# Chapter 13. Data Processing Pipelines
-->

<!-- English original
<a id="ref-data_processing_pipelines"></a>
-->

<a id="ref-data_processing_pipelines"></a>

<!-- English original
<em>By Rita Sodt and Igor Maravić (Spotify)<br> with Gary Luo, Gary O’Connor, and Kate Ward</em>
-->

<em>作者：Rita Sodt and Igor Maravić (Spotify)<br> 协作：Gary Luo, Gary O’Connor, and Kate Ward</em>

<!-- English original
Data processing is a complex field that’s constantly evolving to meet the demands of larger data sets, intensive data transformations, and a desire for fast, reliable, and inexpensive results.<a id="ref-ix_dppipe"></a> The current landscape features data sets that are generated and collected from a variety of sources—from mobile usage statistics to integrated sensor networks to web application logs, and more. Data processing pipelines can turn these often unbounded, unordered, global-scale data sets into structured, indexed storage that can help inform crucial business decisions or unlock new product features. In addition to providing insight into system and user behavior, data processing is often business-critical. Delayed or incorrect data in your pipeline can manifest in user-facing issues that are expensive, labor-intensive, and time-consuming to fix.<a id="ref-idm140087954668128"></a>
-->

数据集越来越大，数据转换日趋密集，人们又希望快速、可靠、低成本地得到结果。为满足这些需求，数据处理这一复杂领域一直在发展。<a id="ref-ix_dppipe"></a>如今，数据来自移动设备使用统计、集成传感器网络、Web 应用日志等多种来源。这些数据集往往没有明确的边界和顺序，规模遍及全球。数据处理流水线能将它们整理成带索引的结构化数据，帮助企业做出关键决策或推出新功能。数据处理既能揭示系统和用户的行为，也常常直接关系到业务的正常运转。流水线中的数据延迟或错误可能直接影响用户，而解决这些问题往往既费时费力，又耗资不菲。<a id="ref-idm140087954668128"></a>

<!-- English original
This chapter starts by using product examples to examine some common types of applications of big data processing pipelines. We then explore how to identify pipeline requirements and design patterns, and enumerate some best practices of managing data processing pipelines throughout the development lifecycle. We cover tradeoffs you can make to optimize your pipeline and techniques for measuring the important signals of pipeline health. For a service to remain healthy and reliable once it’s deployed, SREs (as well as developers) should be able to navigate all of these tasks. Ideally, SREs should be involved in this work from its early stages: Google’s SRE teams regularly consult with teams developing a data processing pipeline to ensure that the pipeline can be easily released, modified, and run without causing issues for customers.
-->

本章首先使用产品示例来检查大数据处理流水线的一些常见应用类型。然后，我们将探讨如何识别流水线需求和设计模式，并列举了在整个开发生命周期中管理数据处理流水线的一些最佳实践。我们涵盖了你可以进行的权衡，以优化你的流水线和测量流水线健康重要信号的技术。为了使服务在部署后保持健康和可靠，SRE（以及开发人员）应该能够驾驭所有这些任务。理想情况下，SRE 应该从早期阶段就参与这项工作：Google 的 SRE 团队会定期与开发数据处理流水线的团队协商，以确保流水线可以轻松发布、修改和运行，而不会给客户带来任何问题。

<!-- English original
Finally, the Spotify case study provides an overview of their event delivery processing pipeline, which uses a combination of in-house, Google Cloud, and other third-party solutions to manage a complex, business-critical data processing pipeline. Whether you own a pipeline directly, or own another service that depends on the data that a pipeline produces, we hope you can use the information in this chapter to help make your pipelines (and services) more reliable.
-->

最后，Spotify 案例研究概述了他们的事件交付处理流水线，该流水线使用内部、Google 云和其他第三方解决方案的组合来管理复杂的、关键的业务关键数据处理流水线。无论你是直接拥有流水线，还是拥有取决于流水线生成的数据的另一个服务，我们希望你可以使用本章中的信息来帮助你的流水线（和服务）更可靠。

<!-- English original
For a comprehensive discussion of Google’s philosophies on data processing pipelines, see [Chapter 25](http://bit.ly/2JiPeDI) of our first SRE book.
-->

有关 Google 的数据处理流水线哲学的全面讨论，请参阅我们的第一本 SRE 书的 [第 25](http://bit.ly/2JiPeDI) 章。

<!-- English original
<a id="ref-pipeline_applications"></a>
-->

<a id="ref-pipeline_applications"></a>

<!-- English original
<a id="sec-1"></a>
-->

<a id="sec-1"></a>

<!-- English original
## Pipeline Applications
-->

## 流水线的应用场景

<!-- English original
There is a wide variety of pipeline applications, each with its own strengths and use cases.<a id="ref-ix_dppipeapp"></a> A pipeline can involve multiple stages; each stage is a separate process with dependencies on other stages. One pipeline might contain multiple stages, which are abstracted away with a high-level specification. An example of this is in Cloud Dataflow: a user writes the business logic with a relatively high-level API, and the [pipeline technology](http://bit.ly/2LRmU9P) itself translates this data into a series of steps or stages where one’s output is the input of another. To give you an idea of the breadth of pipeline applications, next we describe several pipeline applications and their recommended uses. We use two example companies with different pipeline and implementation requirements to demonstrate different ways of meeting their respective data needs. These examples illustrate how your specific use case defines your project goals, and how you can use these goals to make an informed decision on what data pipeline works best for you.
-->

有各种各样的流水线应用，每个应用程序都有自己的优势和用例。<a id="ref-ix_dppipeapp"></a> 流水线可以涉及多个阶段；每个阶段都是一个独立的过程，依赖于其他阶段。一条流水线可能包含多个阶段，这些阶段通过高级规范抽象出来。这方面的一个例子是在 Cloud Dataflow 中：用户使用相对较高级别的 API 编写业务逻辑，而 [流水线技术](http://bit.ly/2LRmU9P) 本身将这些数据转换为一系列步骤或阶段，其中一个人的输出是另一个人的输入。为了让你了解流水线应用的广度，接下来我们将介绍几种流水线应用程序及其推荐的用途。我们使用两个具有不同流水线和实施要求的示例公司来演示满足各自数据需求的不同方式。这些示例说明了你的特定用例如何定义你的项目目标，以及如何使用这些目标来做出最适合你的数据流水线的明智决定。

<!-- English original
<a id="ref-event_processingsolidusdata_transformatio"></a>
-->

<a id="ref-event_processingsolidusdata_transformatio"></a>

<!-- English original
<a id="sec-2"></a>
-->

<a id="sec-2"></a>

<!-- English original
### Event Processing/Data Transformation to Order or Structure Data
-->

### 通过事件处理和数据转换整理数据

<!-- English original
The Extract Transform Load (ETL) model is a common paradigm in data processing: data is extracted from a source, transformed,<a id="ref-idm140087954663632"></a> and possibly<a id="ref-idm140087954647344"></a> denormalized, and then “reloaded” into a specialized format. In more modern applications, this might look like a cognitive process: data acquisition from some kind of sensor (live or playback) and a selection and marshalling phase, followed by “training” of a specialized data structure (like a machine learning network).
-->

提取变换载荷（ETL） 模型是数据处理中的一个常见范式：数据是从源中提取的，经过变换的，<a id="ref-idm140087954663632"></a> 和可能的 <a id="ref-idm140087954647344"></a> 非规范化，然后“重新加载”成一种特殊的格式。在更现代的应用程序中，这可能看起来像一个认知过程：从某种传感器（实时或播放）获取数据以及选择和编组阶段，然后是对专门数据结构（如机器学习网络）的“训练”。

<!-- English original
ETL pipelines work in a similar way. <a id="ref-idm140087954662576"></a>Data is extracted from a single (or multiple) sources, transformed, and then loaded (or written) into another data source. The transformation phase can serve a variety of use cases, such as:
-->

ETL 流水线以类似的方式工作。<a id="ref-idm140087954662576"></a>数据是从单个（或多个）源中提取的，经过转换，然后加载（或写入）到另一个数据源中。转换阶段可以提供多种用例，例如：

<!-- English original
- Making changes to the data format to add or remove a field
- Aggregating computing functions across data sources
- Applying an index to the data so it has better characteristics for serving jobs that consume the data
-->

- 更改数据格式以添加或删除字段
- 跨数据源聚合计算功能
- 将索引应用于数据，以便为使用数据的作业提供更好的特性

<!-- English original
Typically, an ETL pipeline prepares your data for further analysis or serving. When used correctly, ETL pipelines can perform complex data manipulations and ultimately increase the efficiency of your system. Some examples of ETL pipelines include:
-->

通常，ETL 流水线会为你的数据准备进一步分析或服务。如果使用得当，ETL 流水线可以执行复杂的数据操作，并最终提高系统的效率。ETL 流水线的一些示例包括：

<!-- English original
- Preprocessing steps for machine learning or business intelligence use cases
- Computations, such as counting how many times a given event type occurs within a specific time interval<a id="ref-idm140087954640848"></a>
- Calculating and preparing billing reports
- Indexing pipelines like the ones that power Google’s web search
-->

- 机器学习或商业智能用例的预处理步骤
- 计算，例如计算给定事件类型在特定时间间隔内发生的次数<a id="ref-idm140087954640848"></a>
- 计算和准备计费报告
- 为 Google 的网络搜索提供支持的流水线

<!-- English original
<a id="ref-data_analytics"></a>
-->

<a id="ref-data_analytics"></a>

<!-- English original
<a id="sec-3"></a>
-->

<a id="sec-3"></a>

<!-- English original
### Data Analytics
-->

### 数据分析

<!-- English original
<em>Business intelligence</em> refers to technologies, tools, and practices<a id="ref-idm140087954635776"></a> for collecting, integrating, analyzing, and presenting <a id="ref-idm140087954634304"></a>large volumes <a id="ref-idm140087954636800"></a>of information to enable better decision making.<sup><a id="ref-ch13fn1-marker"></a>[1](#ref-ch13fn1)</sup> Whether you have a retail product, a mobile game, or [Internet of Things–connected sensors](http://bit.ly/2HboyQc), aggregating data across multiple users or devices can help you identify where things are broken or working well.
-->

<em>商业智能</em>是指技术、工具和实践<a id="ref-idm140087954635776"></a>，用于收集、整合、分析和呈现<a id="ref-idm140087954634304"></a>大量信息<a id="ref-idm140087954636800"></a>，以实现更好的决策。<sup><a id="ref-ch13fn1-marker"></a>[1](#ref-ch13fn1)</sup> 无论你有零售产品、手机游戏还是 [物联网传感器](http://bit.ly/2HboyQc)，在多个用户或设备之间聚合数据可以帮助你确定故障在哪里或运行良好。

<!-- English original
To illustrate the data analytics use case, let’s examine a fictional company and their recently launched mobile and web game, <em>Shave the Yak</em>. The owners want to know how their users interact with the game, both on their mobile devices and on the web. As a first step, they produce a data analytics report of the game that processes data about player events. The company’s business leaders have requested monthly reports on the most used features of the game so they can plan new feature development and perform market analysis. The mobile and web analytics for the game are stored in Google Cloud [BigQuery](https://cloud.google.com/bigquery/) tables that are updated three times a day by [Google Analytics](http://bit.ly/2JmC8oT). The team set up a job that runs whenever new data is added to these tables. <a id="ref-idm140087954620368"></a>On completion, the job makes an entry in the company’s daily aggregate table.
-->

为了说明数据分析用例，让我们来看看一家虚构的公司及其最近发布的移动和网络游戏，<em>剃须</em>。所有者想知道他们的用户如何在他们的移动设备和网络上与游戏互动。作为第一步，他们制作了一份游戏的数据分析报告，处理有关玩家事件的数据。该公司的业务领导人要求每月报告游戏最常用的功能，以便他们可以计划新的功能开发和进行市场分析。该游戏的移动和网络分析存储在 Google Cloud [BigQuery](https://cloud.google.com/bigquery/) 表中，这些表每天由 [Google Analytics](http://bit.ly/2JmC8oT) 更新 3 次。每当将新数据添加到这些表中时，团队都会设置一个运行的作业。<a id="ref-idm140087954620368"></a>完成后，该作业在公司的每日聚合表中进行条目。

<!-- English original
<a id="ref-machine_learning"></a>
-->

<a id="ref-machine_learning"></a>

<!-- English original
<a id="sec-4"></a>
-->

<a id="sec-4"></a>

<!-- English original
### Machine Learning
-->

### 机器学习

<!-- English original
Machine learning (ML) applications are used for a variety of purposes, <a id="ref-idm140087954624208"></a>like helping predict cancer, classifying<a id="ref-idm140087954623072"></a> spam, and personalizing product recommendations for users. Typically, an ML system has the following stages:
-->

机器学习（ML） 应用程序用于各种目的，<a id="ref-idm140087954624208"></a> 类似于帮助预测癌症、分类 <a id="ref-idm140087954623072"></a> 垃圾邮件和为用户提供个性化产品推荐。通常，ML 系统具有以下阶段：

<!-- English original
1. Data features and their [labels](http://bit.ly/2J8ZbQX) are extracted from a larger data set.
2. An ML algorithm trains a model on the extracted features.
3. The model is evaluated on a test set of data.
4. The model is made available (served) to other services.
5. Other systems make decisions using the responses served by the model.
-->

1. 数据特征及其[标签](http://bit.ly/2J8ZbQX)是从更大的数据集中提取的。
2. ML 算法在提取的特征上训练模型。
3. 该模型在一组测试数据上进行评估。
4. 该模型可用于（服务）其他服务。
5. 其他系统使用模型提供的响应做出决策。

<!-- English original
To demonstrate an ML pipeline in action, let’s consider an example of a fictional company, Dressy, that sells dresses online. The company wants to increase their revenue by offering targeted recommendations to their users. When a new product is uploaded to the site, Dressy wants their system to start incorporating that product into user recommendations within 12 hours. Ultimately, Dressy would like to present users with near-real-time recommendations as they interact with the site and rate dresses. As a first step in their recommender system, Dressy investigates the following approaches:
-->

为了展示 ML 流水线的实际应用，让我们考虑一个虚构的公司 Dressy 在线销售连衣裙的例子。该公司希望通过向用户提供有针对性的建议来增加收入。当新产品上传到网站时，Dressy 希望他们的系统在 12 小时内开始将该产品纳入用户推荐中。最终，Dressy 希望在用户与网站交互并评价连衣裙时向用户提供近乎实时的建议。作为其推荐系统的第一步，Dressy 研究了以下方法：

<!-- English original
**<dfn>Collaborative</dfn>**
-->

**<dfn>共同</dfn>**

<!-- English original
Show products that are similar to each other.
-->

显示彼此相似的产品。

<!-- English original
**<dfn>Clustering</dfn>**
-->

**<dfn>聚类</dfn>**

<!-- English original
Show products that have been liked by a similar user.
-->

显示已被类似用户喜欢的产品。

<!-- English original
**<dfn>Content-based</dfn>**
-->

**<dfn>基于内容</dfn>**

<!-- English original
Show products that are similar to other products that the user has viewed or liked.
-->

显示与用户查看或喜欢的其他产品相似的产品。

<!-- English original
As an online shop, Dressy has a data set of user profile information and reviews, so they opt to use a clustering filter. <a id="ref-idm140087954612976"></a>New products that are uploaded to their system don’t have structured data or consistent labels (e.g., some vendors may include extra information about color, size, and features of the dress using different categories and formats). Consequently, they need to implement a pipeline to preprocess the data into a format compatible with [TensorFlow](https://www.tensorflow.org/) that joins both the product information and user profile data. The ML system includes pipelines to preprocess data from multiple sources needed to train the model. Using the training data, Dressy’s development team creates a TensorFlow model to serve the appropriate recommendations to customers. [Figure 13-1](#ref-ml_data_processing_pipeline) shows the full ML solution. We detail each step afterward.
-->

作为一家在线商店，Dressy 拥有一组用户个人资料信息和评论的数据集，因此他们选择使用集群过滤器。<a id="ref-idm140087954612976"></a> 上传到系统的新产品没有结构化数据或一致的标签（例如，一些供应商可能会包含有关使用不同类别和格式的衣服的颜色、尺寸和特征的额外信息）。因此，他们需要实现一个流水线，将数据预处理成与[TensorFlow](https://www.tensorflow.org/)兼容的格式，该格式将产品信息和用户配置文件数据连接起来。ML 系统包括用于预处理训练模型所需的多个来源的数据的流水线。使用培训数据，Dressy 的开发团队创建了 TensorFlow 模型，为客户提供适当的建议。[图 13-1](#ref-ml_data_processing_pipeline) 显示了完整的 ML 溶液。之后我们会详细介绍每一步。

<!-- English original
<a id="ref-ml_data_processing_pipeline"></a>
-->

<a id="ref-ml_data_processing_pipeline"></a>

<!-- English original
![ML data processing pipeline](assets/tsrw_1301.png)
-->

![ML 数据处理流水线](assets/tsrw_1301.png)

<!-- English original
<em>Figure 13-1. ML data processing pipeline</em>
-->

<em>图 13-1　ML 数据处理流水线</em>

<!-- English original
1. The development team elects to use a streaming dataflow pipeline, Google Cloud Dataflow, to preprocess the data into a format of labeled dresses by sending images to an image classification service that returns a list of characteristics.
2. The team preprocesses data from multiple sources that will be used to train a model that returns the top five most similar dresses. Their workflow generates an ML model from the dress product data and purchase history from customer profiles stored in BigQuery.
3. They choose to use a streaming Dataflow pipeline to preprocess the data into a format of customer personalization profiles. These profiles are used as input to train a TensorFlow model. The trained TensorFlow model binary is stored in a [Google Cloud Storage (GCS) bucket](https://cloud.google.com/storage/). Before being promoted to production, the team ensures the model passes accuracy checks when evaluated against a test set of the preprocessed data used for model evaluation.
4. A service provides the recommendations for a given customer, which the web and mobile frontends use. The team uses TensorFlow with the [Cloud ML online prediction service](https://cloud.google.com/ml-engine/).
5. A customer-facing, frontend service for making purchases serves the user data based on the up-to-date dress recommendations from the prediction service.
-->

1. 开发团队选择使用流式数据流流水线 Google Cloud Dataflow 将数据预处理为标记的连衣裙格式，通过将图像发送到返回特征列表的图像分类服务。
2. 团队对来自多个来源的数据进行预处理，这些数据将用于训练一个模型，该模型返回最相似的五件衣服。他们的工作流程从 BigQuery 中存储的客户资料中生成 ML 模型和购买历史记录。
3. 他们选择使用流数据流流水线将数据预处理为客户个性化配置文件的格式。这些配置文件用作训练 TensorFlow 模型的输入。经过训练的 TensorFlow 模型二进制存储在 [Google Cloud 存储（GCS） 存储桶中](https://cloud.google.com/storage/)。在被提升生产之前，团队确保模型在针对用于模型评估的预处理数据的测试集进行评估时通过准确性检查。
4. 服务为特定客户提供建议，Web 和移动前端使用这些建议。该团队将 TensorFlow 与 [Cloud ML 在线预测服务](https://cloud.google.com/ml-engine/) 一起使用。
5. 一种面向客户的前端服务，用于根据来自预测服务的最新着装建议为用户数据提供服务。

<!-- English original
Dressy has noticed that occasionally a new model doesn’t get published for over 24 hours, and the recommendations trigger intermittent errors. This is a common issue when a new model is deployed for the first time; however, there are some simple steps you can take to resolve this problem. If you start to notice that decisions, classifications, or recommendations either aren’t being surfaced or are stale or incorrect, ask yourself:
-->

Dressy 注意到偶尔会在 24 小时内不会发布新模型，并且这些建议会引发间歇性错误。这是首次部署新模型时的常见问题；但是，你可以采取一些简单的步骤来解决此问题。如果你开始注意到决策、分类或建议没有浮出水面或陈旧或不正确，请问问自己：

<!-- English original
- Is data stuck coming into the pipeline before it can be preprocessed to train the model?
- Do we have a poor ML model caused by a software bug? Is there a lot of spam? Are the features used to train the model poorly chosen?
- Has a new version of the ML model been recently generated, or is a stale version of the model running in production?
-->

- 数据是否在可以预处理以训练模型之前进入流水线？
- 我们是否有一个由软件错误引起的 ML 模型不良？有很多垃圾邮件吗？用于训练模型的功能是否选择得不好？
- ML 模型的新版本是最近生成的，还是正在生产中运行的模型的陈旧版本？

<!-- English original
Luckily, Dressy has a set of tools to monitor and detect an issue before their customers experience any problems. If and when an outage occurs, these tools can help them to quickly repair or roll back any offending code.<a id="ref-idm140087954585888"></a> For more details on implementing monitoring and alerting, see [Chapter 4](04-monitoring.md#ref-monitoring).
-->

幸运的是，在客户遇到任何问题之前，Dressy 拥有一套工具来监控和检测问题。如果发生中断，这些工具可以帮助他们快速修复或回滚任何违规代码。<a id="ref-idm140087954585888"></a> 有关实现监控和告警的更多详细信息，请参阅 [第 4](04-monitoring.md#ref-monitoring) 章。

<!-- English original
<a id="ref-pipeline_best_practices"></a>
-->

<a id="ref-pipeline_best_practices"></a>

<!-- English original
<a id="sec-5"></a>
-->

<a id="sec-5"></a>

<!-- English original
## Pipeline Best Practices
-->

## 流水线最佳实践

<!-- English original
The following pipeline best practices apply to pipelines that are run as a service (i.e., pipelines that are responsible for correctly processing data in a timely manner for consumption by other systems). <a id="ref-ix_dppipebp"></a>Multiple steps are required to properly deploy a pipeline as a service. These steps range from defining and measuring your customer needs with an SLO, to gracefully responding to degradations and failures, to writing documentation and creating a development lifecycle that catches issues before they reach production.
-->

以下流水线最佳实践适用于作为服务运行的流水线（即负责及时正确处理数据以供其他系统使用的流水线）。<a id="ref-ix_dppipebp"></a>需要多个步骤才能正确部署流水线即服务。这些步骤的范围从使用 SLO 定义和衡量客户需求，到优雅地响应退化和故障，再到编写文档以及创建在问题到达生产之前捕获问题的开发生命周期。

<!-- English original
<a id="ref-define_and_measure_service_level_objectiv"></a>
-->

<a id="ref-define_and_measure_service_level_objectiv"></a>

<!-- English original
<a id="sec-6"></a>
-->

<a id="sec-6"></a>

<!-- English original
### Define and Measure Service Level Objectives
-->

### 定义并度量服务等级目标

<!-- English original
It’s important to automatically detect when your pipeline is unhealthy and if you are failing to meet your customer’s needs.<a id="ref-ix_dppipebpSLO"></a><a id="ref-idm140087954580768"></a> Receiving notifications when you’re in danger of exceeding your error budget (for more details on error budget, see [Chapter 2](02-implementing-slos.md#ref-implementing_slos)) helps to minimize customer impact. At the same time, it’s important to strike a comfortable balance between reliability and feature launches—your customers care about both. The remainder of this section provides examples of pipeline SLOs and how to maintain them.
-->

自动检测你的流水线何时不健康以及你是否未能满足客户的需求非常重要。<a id="ref-ix_dppipebpSLO"></a><a id="ref-idm140087954580768"></a> 当你有超出错误预算的危险时接收通知（有关错误预算的更多详细信息，请参阅 [第 2](02-implementing-slos.md#ref-implementing_slos) 章）有助于最大限度地减少客户影响。同时，在可靠性和功能发布之间取得舒适的平衡也很重要——你的客户关心两者。本节的其余部分提供了流水线 SLO 以及如何维护它们的示例。

<!-- English original
<a id="ref-data_freshness"></a>
-->

<a id="ref-data_freshness"></a>

<!-- English original
<a id="sec-7"></a>
-->

<a id="sec-7"></a>

<!-- English original
#### Data freshness
-->

#### 数据新鲜度

<!-- English original
Most pipeline<a id="ref-idm140087954575568"></a> data freshness SLOs are in<a id="ref-idm140087954572352"></a> one of the<a id="ref-idm140087954570544"></a> following formats:
-->

大多数 Pipeline<a id="ref-idm140087954575568"></a> 数据新鲜度 SLO 属于 <a id="ref-idm140087954572352"></a> 以下格式之一的 <a id="ref-idm140087954570544"></a>：

<!-- English original
- <em>X</em>% of data processed in <em>Y</em> [seconds, days, minutes].
- The oldest data is no older than <em>Y</em> [seconds, days, minutes].
- The pipeline job has completed successfully within <em>Y</em> [seconds, days, minutes].
-->

- <em>x</em>% 在 <em>y</em> [秒、天、分钟] 中处理的数据。
- 最早的数据不超过 <em>y</em> [秒、天、分钟]。
- 流水线作业已在 <em>y</em> [秒、天、分钟] 内成功完成。

<!-- English original
For example, the <em>Shave the Yak</em> mobile game could choose to target an SLO requiring 99% of all user actions that impact the user score to be reflected in the scoreboard within 30 minutes.
-->

例如，<em>Shave the Yak</em> 手机游戏可以选择 SLO，需要 99% 的用户操作，这些操作会影响用户分数，以便在 30 分钟内反映在记分板上。

<!-- English original
<a id="ref-data_correctness"></a>
-->

<a id="ref-data_correctness"></a>

<!-- English original
<a id="sec-8"></a>
-->

<a id="sec-8"></a>

<!-- English original
#### Data correctness
-->

#### 数据正确性

<!-- English original
Creating SLOs for data correctness ensures that you are alerted about potential data errors in your pipeline.<a id="ref-idm140087954561968"></a><a id="ref-idm140087954560976"></a><a id="ref-idm140087954558576"></a> For example, a correctness error in a billing pipeline could result in customers being charged too much or too little. A correctness target can be difficult to measure, especially if there is no predefined correct output. If you don’t have access to such data, you can generate it. For example, use test accounts to calculate the expected output. Once you have this “golden data,” you can compare expected and actual output. From there, you can create monitoring for errors/discrepancies and implement threshold-based alerting as test data flows through a real production system.
-->

为数据正确性创建 SLO 可确保你收到流水线中潜在的数据错误的告警。<a id="ref-idm140087954561968"></a><a id="ref-idm140087954560976"></a><a id="ref-idm140087954558576"></a> 例如，计费流水线中的正确性错误可能导致客户收费过多或过少。正确性目标可能难以测量，特别是在没有预定义的正确输出时。如果你无法访问此类数据，则可以生成它。例如，使用测试帐户计算预期产出。一旦你有了这些“黄金数据”，你就可以比较预期和实际输出。从那里，你可以创建对错误/差异的监控，并在测试数据流经真实生产系统时实施基于阈值的告警。

<!-- English original
Another data correctness SLO involves backward-looking analysis. For example, you might set a target that no more than 0.1% of your invoices are incorrect per quarter. You might set another SLO target for the number of hours/days that bad data or errors are served from the pipeline output data. The notion of data correctness varies by product and application.
-->

另一个数据正确性 SLO 涉及向后看的分析。例如，你可能会设定一个目标，即每季度不超过 0.1% 的发票不正确。你可以为从流水线输出数据提供错误数据或错误的小时数/天数设置另一个 SLO 目标。数据正确性的概念因产品和应用而异。

<!-- English original
<a id="ref-data_isolationsolidusload_balancing"></a>
-->

<a id="ref-data_isolationsolidusload_balancing"></a>

<!-- English original
<a id="sec-9"></a>
-->

<a id="sec-9"></a>

<!-- English original
#### Data isolation/load balancing
-->

#### 数据隔离与负载均衡

<!-- English original
Sometimes you will have segments of data that are higher in priority or that require more resources to process.<a id="ref-idm140087954550304"></a><a id="ref-idm140087954547040"></a> If you promise a tighter SLO on high-priority data, it’s important to know that this data will be processed before lower-priority data if your resources become constrained. The implementation of this support varies from pipeline to pipeline, but often manifests as different queues in task-based systems or different jobs. Pipeline workers can be configured to take the highest available priority task. There could be multiple pipeline applications or pipeline worker jobs running with different configurations of resources—such as memory, CPU, or [network tiers](https://cloud.google.com/network-tiers)—and work that fails to succeed on lower provisioned workers could be retried on higher provisioned ones.<a id="ref-idm140087954541760"></a> In times of resource or system constraints, when it’s impossible to process all data quickly, this separation allows you to preferentially process higher-priority items over lower ones.
-->

有时你会拥有更高优先级或需要更多资源来处理的数据段。<a id="ref-idm140087954550304"></a><a id="ref-idm140087954547040"></a> 如果你在高优先级数据上承诺更严格的 SLO，那么重要的是要知道，如果你的资源受到限制，将在优先级较低的数据之前处理这些数据。这种支持的实现因流水线而异，但通常表现为基于任务的系统或不同作业中的不同队列。流水线工作人员可以配置为执行最高可用的优先级任务。可能有多个流水线应用程序或流水线工作作业以不同的资源配置（例如内存、CPU 或 [网络层](https://cloud.google.com/network-tiers)）运行，并且在配置较少的工作人员上失败的工作可以在更高配置的工作人员上重试。<a id="ref-idm140087954541760"></a> 在资源或系统限制的时候，当无法快速处理所有数据时，这种分离允许你优先处理优先级更高的项目而不是较低的项目。

<!-- English original
<a id="ref-end_to_end_measurement"></a>
-->

<a id="ref-end_to_end_measurement"></a>

<!-- English original
<a id="sec-10"></a>
-->

<a id="sec-10"></a>

<!-- English original
#### End-to-end measurement
-->

#### 端到端度量

<!-- English original
If your pipeline has a series of stages, it can be tempting to measure a per-stage or per-component SLO.<a id="ref-idm140087954544064"></a> However, <a id="ref-idm140087954543552"></a>measuring <a id="ref-idm140087954555696"></a>SLOs in this fashion doesn’t capture your customer’s experience or the end-to-end health of your system. For example, imagine you have an event-based pipeline such as Google Analytics. The end-to-end SLO includes log input collection and any number of pipeline steps that happen before data reaches the serving state. You could monitor each stage individually and offer an SLO on each one, but customers only care about the SLO for the sum of all stages. If you’re measuring SLOs for each stage, you would be forced to tighten your per-component alerting, which could result in more alerts that don’t model the user experience.
-->

如果你的流水线有一系列阶段，那么测量每个阶段或每个组件的 SLO 可能很诱人。<a id="ref-idm140087954544064"></a> 然而，<a id="ref-idm140087954543552"></a>以这种方式测量 <a id="ref-idm140087954555696"></a>SLO 并不能捕捉你的客户体验或系统的端到端健康状况。例如，假设你有一个基于事件的流水线，例如 Google Analytics。端到端 SLO 包括日志输入集合和在数据到达服务状态之前发生的任何数量的流水线步骤。你可以单独监控每个阶段并提供每个阶段的 SLO，但客户只关心所有阶段的 SLO。如果你要为每个阶段测量 SLO，你将被迫收紧每个组件的告警，这可能会导致更多的告警无法模拟用户体验。

<!-- English original
Additionally, if you measure data correctness only per stage, you could miss end-to-end data corruption bugs. For example, each stage in your pipeline could report that all is well, but one stage introduces a field that it expects a downstream job to process. This upstream stage assumes that the extra data has been processed and used to serve requests to users. A downstream job doesn’t expect the additional field, so it drops the data. Both jobs think they are correct, but the user doesn’t see the data.<a id="ref-idm140087954553888"></a>
-->

此外，如果你仅衡量每个阶段的数据正确性，你可能会错过端到端的数据损坏错误。例如，流水线中的每个阶段都可以报告一切正常，但一个阶段会引入一个它期望下游作业处理的字段。此上游阶段假定额外的数据已被处理并用于向用户提供请求。下游作业不会期望附加字段，因此它会删除数据。这两个工作都认为它们是正确的，但用户没有看到数据。<a id="ref-idm140087954553888"></a>

<!-- English original
<a id="ref-plan_for_dependency_failure"></a>
-->

<a id="ref-plan_for_dependency_failure"></a>

<!-- English original
<a id="sec-11"></a>
-->

<a id="sec-11"></a>

<!-- English original
### Plan for Dependency Failure
-->

### 为依赖项故障做好准备

<!-- English original
Once you define your SLO, it’s good practice to confirm that you aren’t overdepending on the SLOs/SLAs of other products<a id="ref-idm140087954539792"></a> that fail to meet their commitments.<a id="ref-idm140087954530832"></a><a id="ref-idm140087954538192"></a> Many products, such as Google Cloud Platform, list their [SLA promises](https://cloud.google.com/terms/sla) on their sites. Once you identify any third-party dependencies, at a minimum, design for the largest failure accounted for in their advertised SLAs. For example, when defining an SLO, the owner of a pipeline that reads or writes data to Cloud Storage would ensure that the [uptimes and guarantees advertised](https://cloud.google.com/storage/sla) are appropriate. If the single-region uptime guarantee was less than required by the pipeline to meet its SLO on data processing time, the pipeline owner may choose to replicate the data across regions to get the higher availability.<a id="ref-idm140087954529264"></a>
-->

一旦你定义了 SLO，最好确认你没有过度依赖其他产品的 SLO/SLA<a id="ref-idm140087954539792"></a> 未能兑现其承诺。<a id="ref-idm140087954530832"></a><a id="ref-idm140087954538192"></a> 许多产品，例如 Google Cloud Platform，在其网站上列出了他们的 [SLA 承诺](https://cloud.google.com/terms/sla)。一旦你确定了任何第三方依赖项，至少在其广告 SLA 中考虑的最大故障设计。例如，在定义 SLO 时，将数据读取或写入到云存储的流水线的所有者将确保广告 [的运行时间和保证是适当的](https://cloud.google.com/storage/sla)。如果单区域的正常运行时间保证低于流水线满足其数据处理时间的 SLO 要求，流水线所有者可以选择跨区域复制数据以获得更高的可用性。<a id="ref-idm140087954529264"></a>

<!-- English original
When a service provider’s infrastructure breaks its SLAs, the result can negatively impact dependent pipelines. If your pipeline depends on more strict guarantees than the service provider advertises, your service could fail even if the service provider remains within their SLA. Sometimes, realistically planning for dependency failure can mean accepting a lower level of reliability and offering a looser SLA to your customers.<sup><a id="ref-ch13fn2-marker"></a>[2](#ref-ch13fn2)</sup>
-->

当服务提供商的基础设施破坏其 SLA 时，结果可能会对依赖流水线产生负面影响。如果你的流水线依赖于比服务提供商宣传的更严格的保证，即使服务提供商仍保留在其 SLA 中，你的服务也可能会失败。有时，实际规划依赖失败可能意味着接受较低级别的可靠性并为你的客户提供更宽松的 SLA。<sup><a id="ref-ch13fn2-marker"></a>[2](#ref-ch13fn2)</sup>

<!-- English original
At Google, to encourage pipeline development with dependency failure in mind, we stage planned outages. For example, many pipelines at Google depend on the availability of the datacenter where they run.<a id="ref-idm140087954523104"></a> Our Disaster Recovery Testing (DiRT) frequently targets these systems, simulating a regional outage. When a regional outage occurs, pipelines that have planned for failure automatically fail over to another region. Other pipelines are delayed until the operator of the failed pipeline is alerted by their monitoring and manually fails over. Successful manual failover assumes that the pipeline can obtain enough resources to bring up a production stack in another region. In a best-case scenario, an unsuccessful manual failover prolongs an outage. In a worst-case scenario, processing jobs may have continued processing stale data, which introduces out-of-date or incorrect data in any downstream pipelines. Recovery tactics from an incident like this vary depending on your setup. For example, if correct data was overwritten with incorrect data, you may have to restore data from a previous backup version and reprocess any missing data.
-->

在 Google，为了鼓励在考虑依赖失败的情况下开发流水线，我们分阶段计划中断。例如，Google 的许多流水线取决于它们运行的数据中心的可用性。<a id="ref-idm140087954523104"></a> 我们的灾难恢复测试（DIRT） 经常针对这些系统，模拟区域中断。当发生区域中断时，计划故障的流水线会自动故障转移到另一个区域。其他流水线被延迟，直到故障流水线的操作员通过其监控告警并手动故障转移。成功的手动故障转移假设流水线可以获得足够的资源来在另一个区域中启动生产堆栈。在最佳情况下，不成功的手动故障转移会延长中断时间。在最坏的情况下，处理作业可能会继续处理陈旧的数据，这会在任何下游流水线中引入过时或不正确的数据。像这样的事件的恢复策略因你的设置而异。例如，如果用不正确的数据覆盖了正确的数据，你可能必须从以前的备份版本中恢复数据并重新处理任何丢失的数据。

<!-- English original
In summary, it’s good practice to prepare for the day when the systems you depend on are unavailable. Even the best products will fail and experience outages. Regularly practice disaster recovery scenarios to ensure your systems are resilient to common and uncommon failures. Assess your dependencies and automate your system responses as much as possible.
-->

总而言之，为你所依赖的系统不可用的那一天做好准备是很好的做法。即使是最好的产品也会失败并经历中断。定期练习灾难恢复场景，以确保你的系统能够应对常见和不常见的故障。评估你的依赖关系并尽可能自动化你的系统响应。

<!-- English original
<a id="ref-create_and_maintain_pipeline_documentatio"></a>
-->

<a id="ref-create_and_maintain_pipeline_documentatio"></a>

<!-- English original
<a id="sec-12"></a>
-->

<a id="sec-12"></a>

<!-- English original
### Create and Maintain Pipeline Documentation
-->

### 编写和维护流水线文档

<!-- English original
When well written and maintained, system documentation can help engineers visualize the data pipeline and its dependencies, understand complex system tasks, and potentially shorten downtime in an outage. <a id="ref-idm140087954515712"></a><a id="ref-idm140087954516320"></a>We recommend three categories of documentation for your pipeline.
-->

编写和维护良好时，系统文档可以帮助工程师可视化数据流水线及其依赖关系，了解复杂的系统任务，并可能缩短停机时间。<a id="ref-idm140087954515712"></a><a id="ref-idm140087954516320"></a>我们为你的流水线推荐了三类文档。

<!-- English original
<a id="ref-system_diagrams"></a>
-->

<a id="ref-system_diagrams"></a>

<!-- English original
<a id="sec-13"></a>
-->

<a id="sec-13"></a>

<!-- English original
#### System diagrams
-->

#### 系统图

<!-- English original
System diagrams, <a id="ref-idm140087954513024"></a>similar to [Figure 13-2](#ref-pipeline_system_diagram_left_parenthesisp), can help on-call engineers quickly find potential failure points. At Google, we encourage teams to draw system diagrams that show each component (both pipeline applications and data stores), and the transformations that happen at each step. Each of the components and transformations shown in your diagram can get stuck, causing data to stop flowing through the system. Each component can also introduce a software or application configuration bug that impacts data correctness.
-->

系统图，<a id="ref-idm140087954513024"></a>类似于 [图 13-2](#ref-pipeline_system_diagram_left_parenthesisp)，可以帮助值班工程师快速找到潜在的故障点。在 Google 上，我们鼓励团队绘制系统图，显示每个组件（流水线应用程序和数据存储），以及每个步骤中发生的转换。图中显示的每个组件和转换都可能卡住，导致数据停止流经系统。每个组件还可以引入影响数据正确性的软件或应用程序配置错误。

<!-- English original
A system diagram should contain quick links to other monitoring and debugging information at different pipeline stages. Ideally, these links should pull from live monitoring information, displaying the current status of each stage (e.g., waiting for dependent job to finish/processing/complete). Displaying historical runtime information can also indicate if a pipeline stage is taking longer than expected. This delay can foreshadow performance degradation or an outage.
-->

系统图应包含指向不同流水线阶段的其他监控和调试信息的快速链接。理想情况下，这些链接应从实时监控信息中提取，显示每个阶段的当前状态（例如，等待相关作业完成/处理/完成）。显示历史运行时信息还可以指示流水线阶段是否花费的时间比预期的要长。这种延迟可能预示着性能下降或中断。

<!-- English original
Finally, even in complex systems, a system diagram makes it easier for developers to analyze data dependencies they should be aware of during feature launches.
-->

最后，即使在复杂的系统中，系统图也使开发人员更容易分析他们在功能发布期间应该意识到的数据依赖关系。

<!-- English original
<a id="ref-pipeline_system_diagram_left_parenthesisp"></a>
-->

<a id="ref-pipeline_system_diagram_left_parenthesisp"></a>

<!-- English original
![Pipeline system diagram (PII = personally identifiable information)](assets/tsrw_1302.png)
-->

![流水线系统图（PII = 个人可识别信息）](assets/tsrw_1302.png)

<!-- English original
<em>Figure 13-2. Pipeline system diagram (PII = personally identifiable information)</em>
-->

<em>图 13-2　流水线系统图（PII = 个人可识别信息）</em>

<!-- English original
<a id="ref-process_documentation"></a>
-->

<a id="ref-process_documentation"></a>

<!-- English original
<a id="sec-14"></a>
-->

<a id="sec-14"></a>

<!-- English original
#### Process documentation
-->

#### 流程文档

<!-- English original
It’s important to document how to perform common tasks, such as releasing a new version of a pipeline or introducing a change to the data format.<a id="ref-idm140087954507728"></a> Ideally, you should also document less common (often manual) tasks, such as initial service turnup or final service turndown in a new region. Once your tasks are documented, investigate the possibility of automating away any manual work. If the tasks and system are automated, consider generating your documentation directly from the source so you can keep both in sync.
-->

记录如何执行常见任务非常重要，例如发布新版本的流水线或引入更改数据格式。<a id="ref-idm140087954507728"></a> 理想情况下，你还应该记录不太常见的（通常是手动）任务，例如在新区域中的初始服务复苏或最终服务关闭。记录你的任务后，调查自动化任何手动工作的可能性。如果任务和系统是自动化的，请考虑直接从源代码生成文档，以便你可以保持同步。

<!-- English original
<a id="ref-playbook_entries"></a>
-->

<a id="ref-playbook_entries"></a>

<!-- English original
<a id="sec-15"></a>
-->

<a id="sec-15"></a>

<!-- English original
#### Playbook entries
-->

#### 操作手册条目

<!-- English original
Each alert condition in your system should have a corresponding playbook entry that describes the steps to recovery. <a id="ref-idm140087954508992"></a>At Google, we find it useful to link this documentation in any alert messages sent to on-call engineers. Playbook entries are discussed in more detail in [Chapter 11 of our first book](http://bit.ly/2JgUBU7).
-->

系统中的每个告警条件都应有一个相应的 PlayBook 条目，用于描述恢复的步骤。<a id="ref-idm140087954508992"></a>在 Google 上，我们发现在发送给值班工程师的任何告警消息中链接此文档很有用。剧本条目在我们第一本书的第 11 章 [章节中更详细地讨论了](http://bit.ly/2JgUBU7)。

<!-- English original
<a id="ref-map_your_development_lifecycle"></a>
-->

<a id="ref-map_your_development_lifecycle"></a>

<!-- English original
<a id="sec-16"></a>
-->

<a id="sec-16"></a>

<!-- English original
### Map Your Development Lifecycle
-->

### 梳理开发生命周期

<!-- English original
As shown in [Figure 13-3](#ref-pipeline_development_lifecycle_with_relea), the development lifecycle of a pipeline (or a change to a pipeline) isn’t too different from the development lifecycle of other systems.<a id="ref-ix_dppipebpmap"></a><a id="ref-ix_devmapdpp"></a> This section follows a typical release flow through each stage of the pipeline development lifecycle.
-->

如[图 13-3](#ref-pipeline_development_lifecycle_with_relea)所示，流水线的开发生命周期（或对流水线的更改）与其他系统的开发生命周期没有太大区别。<a id="ref-ix_dppipebpmap"></a><a id="ref-ix_devmapdpp"></a> 本节遵循流水线开发生命周期每个阶段的典型发布流程。

<!-- English original
<a id="ref-pipeline_development_lifecycle_with_relea"></a>
-->

<a id="ref-pipeline_development_lifecycle_with_relea"></a>

<!-- English original
![Pipeline development lifecycle with release workflow](assets/tsrw_1303.png)
-->

![发布工作流程的流水线开发生命周期](assets/tsrw_1303.png)

<!-- English original
<em>Figure 13-3. Pipeline development lifecycle with release workflow</em>
-->

<em>图 13-3　发布工作流程的流水线开发生命周期</em>

<!-- English original
<a id="ref-prototyping"></a>
-->

<a id="ref-prototyping"></a>

<!-- English original
<a id="sec-17"></a>
-->

<a id="sec-17"></a>

<!-- English original
#### Prototyping
-->

#### 原型设计

<!-- English original
The first phase of development involves prototyping your pipeline and verifying semantics. Prototyping ensures that you can express the business logic necessary to execute your pipeline. You may discover that one programming language allows you to better express your business logic, or that a particular language more easily integrates with your existing libraries. A particular programming model may suit your specific use case (e.g., Dataflow versus MapReduce, batch versus streaming). For an example of a completed programming model comparison, see our blog post [“Dataflow/Beam &amp; Spark: A Programming Model Comparison”](http://bit.ly/2Jj0VdA). If you are adding a feature to an existing pipeline, we recommend adding your code and running unit tests in the prototype stage.
-->

开发的第一阶段涉及对流水线进行原型设计并验证语义。原型设计可确保你可以表达执行流水线所需的业务逻辑。你可能会发现一种编程语言可以更好地表达你的业务逻辑，或者特定语言更容易与你现有的库集成。特定的编程模型可能适合你的特定用例（例如，Dataflow 与 MapReduce、批处理与流式传输）。有关完整编程模型比较的示例，请参阅我们的博客文章 [“数据流/波束和火花：编程模型比较”](http://bit.ly/2Jj0VdA)。如果要向现有流水线中添加功能，我们建议在原型阶段添加代码并运行单元测试。

<!-- English original
<a id="ref-testing_with_a_1percent_dry_run"></a>
-->

<a id="ref-testing_with_a_1percent_dry_run"></a>

<!-- English original
<a id="sec-18"></a>
-->

<a id="sec-18"></a>

<!-- English original
#### Testing with a 1% dry run
-->

#### 用 1% 的数据试运行

<!-- English original
Once you have completed your prototype, it’s helpful to run a small setup on the full stack using production data. For example, run your pipeline using an experimental set, or a 1% dry run of production data in a nonproduction environment. Gradually scale up, tracking your pipeline performance to ensure you don’t encounter any bottlenecks. When your product has launched to customers, run performance tests. These tests are an integral development step that helps prevent outages caused by new feature rollouts.
-->

完成原型后，使用生产数据在整个堆栈上运行一个小设置会很有帮助。例如，在非生产环境中使用实验集或 1% 的生产数据试运行流水线。逐步扩大规模，跟踪你的流水线性能，以确保你不会遇到任何瓶颈。当你的产品向客户发布时，运行性能测试。这些测试是一个完整的开发步骤，有助于防止因新功能发布而导致的中断。

<!-- English original
<a id="ref-staging"></a>
-->

<a id="ref-staging"></a>

<!-- English original
<a id="sec-19"></a>
-->

<a id="sec-19"></a>

<!-- English original
#### Staging
-->

#### 预发布

<!-- English original
Before deploying to production, it’s useful to run your system in a preproduction (or staging) environment. The data in your staging environment should be as close to actual production data as possible. We recommend keeping a full copy of production data or at least a representative subset. Unit tests won’t catch all pipeline issues, so it’s important to let the data flow through the system end-to-end to catch integration issues.
-->

在部署到生产环境中之前，在预生产（或暂存）环境中运行系统非常有用。暂存环境中的数据应尽可能接近实际生产数据。我们建议保留生产数据的完整副本或至少有代表性的子集。单元测试不会捕获所有流水线问题，因此让数据端到端流过系统以捕获集成问题非常重要。

<!-- English original
Integration tests can also identify errors. Using both unit and integration tests, run an A/B comparison of your newly generated data to previously generated known good data. For example, check your previous release for expected or unexpected differences before certifying the release and marking it ready to move to production.
-->

集成测试还可以识别错误。使用单元测试和集成测试，对新生成的数据与先前生成的已知良好数据进行 A/B 比较。例如，在验证发布并标记它准备好进入生产之前，检查你之前的版本是否有预期或意外的差异。

<!-- English original
<a id="ref-canarying"></a>
-->

<a id="ref-canarying"></a>

<!-- English original
<a id="sec-20"></a>
-->

<a id="sec-20"></a>

<!-- English original
#### Canarying
-->

#### 金丝雀发布

<!-- English original
Pipeline testing and verification requires more time and care than stateless jobs—the data is persisted and the transformations are often complex. <a id="ref-idm140087954482640"></a>If something goes wrong in your production release, it’s important to catch the issue early so you can limit the impact. Canarying your pipeline can help! Canarying is a process whereby you partially deploy your service (in this case, the pipeline application) and monitor the results. For a more detailed discussion of canarying, see [Chapter 16](16-canarying-releases.md#ref-canarying_releases). Canarying is tied to the entire pipeline rather than a single process. During a canary phase, you may choose to process the same real production data as the live pipeline but skip writes to production storage; techniques such as two-phase mutation can help (see the section [“Idempotent and Two-Phase Mutations”](#ref-idempotent_and_two_phase_mutations)). Often, you’ll have to wait for the complete cycle of processing to finish before you can discover any customer-impacting issues. After your dry run (or two-phase mutation), compare the results of your canary pipeline with your live pipeline to confirm their health and check for data differences.
-->

流水线测试和验证比无状态作业需要更多的时间和关怀——数据是持久的，转换通常很复杂。<a id="ref-idm140087954482640"></a>如果你的制作版本中出现问题，请尽早发现问题以限制影响非常重要。金丝雀部署你的流水线可以提供帮助！金丝雀部署是你部分部署服务（在本例中为 Pipeline 应用程序）并监控结果的过程。有关金丝雀部署的更详细讨论，请参阅 [第 16](16-canarying-releases.md#ref-canarying_releases) 章。金丝雀部署与整个流水线而不是单个进程相关联。在金丝雀阶段，你可以选择处理与实时流水线相同的真实生产数据，但跳过写入生产存储；两相突变等技术可以提供帮助（参见[“幂等和两相突变”部分](#ref-idempotent_and_two_phase_mutations)）。通常，你必须等待完整的处理周期才能发现任何影响客户的问题。在你的试运行（或两阶段突变）之后，将金丝雀流水线的结果与你的实时流水线进行比较，以确认其健康状况并检查数据差异。

<!-- English original
Sometimes it is possible to progress through the canary by gradually updating tasks of a job or by updating first in one region and then another, but this is not always possible with pipelines. Pipelines that use replicated data, such as Dataproc<sup><a id="ref-ch13fn3-marker"></a>[3](#ref-ch13fn3)</sup> and Dataflow,<sup><a id="ref-ch13fn4-marker"></a>[4](#ref-ch13fn4)</sup> support regional endpoints<sup><a id="ref-ch13fn5-marker"></a>[5](#ref-ch13fn5)</sup> and prevent this kind of canary progression—you can’t reload one cell in isolation from another. If you run a multihomed pipeline, it may not be possible to deploy to a single region (or a percentage of servers) like you might with a serving job. Instead, perform a rollout for a small percentage of data first, or as described earlier, roll out in dry-run mode first.
-->

有时可以通过逐步更新作业的任务或首先在一个区域然后在另一个区域更新来完成金丝雀，但这并不总是可以通过流水线进行。使用复制数据的流水线，例如 Dataproc<sup><a id="ref-ch13fn3-marker"></a>[3](#ref-ch13fn3)</sup> 和 Dataflow，<sup><a id="ref-ch13fn4-marker"></a>[4](#ref-ch13fn4)</sup> 支持区域端点<sup><a id="ref-ch13fn5-marker"></a>[5](#ref-ch13fn5)</sup> 并防止这种金丝雀进展——你不能将一个单元与另一个单元隔离重新加载。如果你运行多宿主流水线，则可能无法像使用服务作业那样部署到单个区域（或一定比例的服务器）。相反，首先对一小部分数据进行部署，或者如前所述，首先在干运行模式下发布。

<!-- English original
During verification of your canary or preproduction environment, it is important to assess the health of your pipeline. Usually, you can use the same metrics you use to track your SLOs. Verifying your canary is a task that lends itself well to automation.
-->

在验证你的金丝雀或生产前环境时，评估流水线的健康状况非常重要。通常，你可以使用与用于跟踪 SLO 的相同指标。验证你的金丝雀是一项适合自动化的任务。

<!-- English original
<a id="ref-performing_a_partial_deployment"></a>
-->

<a id="ref-performing_a_partial_deployment"></a>

<!-- English original
<a id="sec-21"></a>
-->

<a id="sec-21"></a>

<!-- English original
#### Performing a partial deployment
-->

#### 局部部署

<!-- English original
In addition to canarying your changes, you may also want to perform a partial deployment, particularly if there is a <a id="ref-idm140087954459200"></a>major feature launch or change that could impact system performance and resource usage. It can be difficult to predict the impact of these kinds of launches without first testing your changes on a subset of real traffic. You can implement a partial deployment as a flag or configuration option in your pipeline that accepts an allowed subset of data. Consider first processing your new features on one or two accounts, then gradually ramping up the amount of data (e.g., ~1%, ~10%, ~50%, and finally, 100% of your sample data).
-->

除了金丝雀部署你的更改之外，你可能还需要执行部分部署，特别是如果有 <a id="ref-idm140087954459200"></a> 主要功能启动或更改可能影响系统性能和资源使用情况。如果不首先测试你对真实流量子集的更改，就很难预测此类发射的影响。你可以在流水线中实现部分部署作为接受允许的数据子集的标志或配置选项。考虑首先在一个或两个帐户上处理你的新功能，然后逐渐增加数据量（例如，~1%、~10%、~50%，最后是 100% 的样本数据）。

<!-- English original
There are a number of ways your partial deployment can go wrong: the input data might be incorrect or delayed, your data processing might have a bug, or your final storage might have an error. Any of these issues can result in an outage. Avoid promoting a corrupt set of data to your low-latency frontends. Aim to catch these types of issues as early as possible, before they reach your users.
-->

你的部分部署可能有多种方式出错：输入数据可能不正确或延迟，你的数据处理可能有错误，或者你的最终存储可能有错误。这些问题中的任何一个都可能导致中断。避免将一组损坏的数据推广到低延迟前端。旨在在这些类型的问题到达你的用户之前尽早发现这些类型的问题。

<!-- English original
<a id="ref-deploying_to_production"></a>
-->

<a id="ref-deploying_to_production"></a>

<!-- English original
<a id="sec-22"></a>
-->

<a id="sec-22"></a>

<!-- English original
#### Deploying to production
-->

#### 部署到生产环境

<!-- English original
Once you have fully promoted your new pipeline binaries and/or config to production, you should be reasonably confident that you’ve vetted any potential issues (and if an issue does occur, that your monitoring will alert you).<a id="ref-idm140087954454496"></a> If your deployment goes wrong, be able to quickly restore from a known good state (e.g., roll back the binaries) and mark any potentially broken data as bad (e.g., replace the bad data with data from a previous backup version, make sure no jobs read the affected data, and/or reprocess the data if necessary).<a id="ref-idm140087954464576"></a><a id="ref-idm140087954455472"></a>
-->

一旦你将新的流水线二进制文件和/或配置完全推广到生产中，你应该有理由相信你已经审查了任何潜在的问题（如果确实发生了问题，你的监控将提醒你）。<a id="ref-idm140087954454496"></a> 如果你的部署出现错误，可以从已知的良好状态（例如，回滚二进制文件）快速恢复并将任何可能损坏的数据标记为坏数据（例如，用以前备份版本的数据替换坏数据，确保没有作业读取受影响的数据，和/或重新处理数据必要）。<a id="ref-idm140087954464576"></a><a id="ref-idm140087954455472"></a>

<!-- English original
<a id="ref-reduce_hotspotting_and_workload_patterns"></a>
-->

<a id="ref-reduce_hotspotting_and_workload_patterns"></a>

<!-- English original
<a id="sec-23"></a>
-->

<a id="sec-23"></a>

<!-- English original
### Reduce Hotspotting and Workload Patterns
-->

### 减少热点，平衡工作负载

<!-- English original
Hotspotting happens when a resource becomes overloaded from excessive access, resulting in an operation failure. <a id="ref-idm140087954450224"></a><a id="ref-idm140087954448400"></a>Pipelines are susceptible to workload patterns—both through reads and writes—that can cause delays in isolated regions of data. Some common examples of hotspotting include:
-->

当资源因过度访问而过载时，会发生热点，导致操作失败。<a id="ref-idm140087954450224"></a><a id="ref-idm140087954448400"></a>流水线容易受到工作负载模式的影响——通过读取和写入——这可能会导致数据的孤立区域出现延迟。热点的一些常见示例包括：

<!-- English original
- Errors thrown because multiple pipeline workers are accessing a single serving task, causing overload.
- CPU exhaustion due to concurrent access to a piece of data that is available on only one machine. Often, the internals of your data storage have a lowest level of granularity that may become unavailable if accessed heavily (e.g., a [Spanner tablet](http://bit.ly/2J9fnSj) can become overloaded due to a problematic section of data even though most of the data storage is fine).
- Latency due to row-level lock contention in a database.
- Latency due to concurrent access to a hard drive, which exceeds the physical ability of the drive head to move fast enough to quickly locate the data. In this case, consider using solid state drives.
- A large work unit that requires many resources.
-->

- 引发错误，因为多个流水线工作人员正在访问单个服务任务，从而导致过载。
- CPU 耗尽是由于并发访问仅一台机器上可用的数据片段。通常，数据存储的内部结构具有最低的粒度级别，如果大量访问，可能会变得不可用（例如，[spanner tablet](http://bit.ly/2J9fnSj)由于数据部分有问题，即使大多数数据存储都是有问题的很好）。
- 由于数据库中的行级锁争用导致的延迟。
- 由于并发访问硬盘驱动器的延迟，这超出了驱动器头的物理能力，以足够快的速度移动以快速定位数据。在这种情况下，请考虑使用固态驱动器。
- 一个需要大量资源的大型工作单元。

<!-- English original
Hotspotting can be isolated to a subset of data. To combat hotspotting, you can also block fine-grained data such as individual records. If that data is blocked, the rest of the pipeline can progress. Typically, your infrastructure can provide this functionality. If a chunk of processing work is consuming a disproportionate amount of resources, the pipeline framework can dynamically rebalance by breaking the work into smaller pieces. To be safe, it’s still best to build an emergency shutdown into your client logic to allow you to stop processing and isolate fine-grained chunks of processing work characterized by large resource usage or errors. For example, you should be able to quickly set a flag or push a config that allows you to skip input data that matches a certain pattern or problematic user.
-->

热点可以隔离到数据的子集。为了对抗热点，你还可以阻止细粒度的数据，例如单个记录。如果该数据被阻塞，流水线的其余部分可以进行。通常，你的基础设施可以提供此功能。如果一大块处理工作消耗了不成比例的资源，流水线框架可以通过将工作分解成更小的部分来动态地重新平衡。为了安全起见，最好在客户端逻辑中构建一个紧急关闭，以允许你停止处理并隔离以大量资源使用或错误为特征的处理工作的细粒度处理工作。例如，你应该能够快速设置标志或推送配置，以允许你跳过与某个模式或有问题的用户匹配的输入数据。

<!-- English original
Other strategies to reduce hotspotting include:
-->

减少热点的其他策略包括：

<!-- English original
- Restructuring your data or access patterns to spread the load evenly
- Reducing the load (e.g., statically allocate some or all of your data)
- Reducing lock granularity to avoid data lock contention
-->

- 重组数据或访问模式以均匀分布负载
- 减少负载（例如，静态分配部分或全部数据）
- 减少锁粒度以避免数据锁争用

<!-- English original
<a id="ref-implement_autoscaling_and_resource_planni"></a>
-->

<a id="ref-implement_autoscaling_and_resource_planni"></a>

<!-- English original
<a id="sec-24"></a>
-->

<a id="sec-24"></a>

<!-- English original
### Implement Autoscaling and Resource Planning
-->

### 实施自动扩缩容与资源规划

<!-- English original
Spikes in workload are common and can lead to service outages if you’re unprepared for them.<a id="ref-idm140087954436896"></a><a id="ref-idm140087954436192"></a> Autoscaling can help you handle these spikes. By using autoscaling, you don’t have to provision for peak load 100% of the time (for more details on autoscaling, see [Chapter 11](11-managing-load.md#ref-managing_load)). Constantly running the number of workers required for peak capacity is an expensive and inefficient use of resources. Autoscaling turns down idle workers so you won’t pay for resources you don’t need. This strategy is particularly important for streaming pipelines and workloads that are variable. Batch pipelines may run simultaneously and will consume as many resources as are available.
-->

工作负载的峰值很常见，如果你对它们没有准备，可能会导致服务中断。<a id="ref-idm140087954436896"></a><a id="ref-idm140087954436192"></a> 自动扩缩容可以帮助你处理这些尖峰。通过使用自动扩缩容，你不必在 100% 的时间内预留峰值负载（有关自动扩缩容的更多详细信息，请参见 [第 11](11-managing-load.md#ref-managing_load) 章）。不断运行所需的高峰容量工人数量是昂贵且效率低下的资源使用。自动扩缩容会拒绝闲置工作人员，因此你不会为不需要的资源付费。这种策略对于可变的流式流水线和工作负载尤为重要。批处理流水线可以同时运行，并将消耗尽可能多的资源。

<!-- English original
Predicting the future growth of your system and allocating capacity accordingly ensures that your service won’t run out of resources. <a id="ref-idm140087954424032"></a><a id="ref-idm140087954421504"></a>It’s also important to weigh the cost of resources against the engineering effort needed to make the pipeline more efficient. When conducting resource planning with an estimate of future growth, keep in mind that costs may not be isolated to just running your pipeline job. You may also be paying the data storage and network bandwidth costs for replicating data across regions or cross-region writes and reads. Additionally, some data store systems are more expensive than others. Even though unit storage costs are low, these costs can quickly add up for very large data sets or expensive data access patterns that use a lot of computing resources on the storage servers. It’s good practice to help drive down costs by periodically examining your data set and pruning unused content.
-->

预测系统的未来增长并相应地分配容量可确保你的服务不会耗尽资源。<a id="ref-idm140087954424032"></a><a id="ref-idm140087954421504"></a>权衡资源成本与提高流水线效率所需的工程努力也很重要。在对未来增长进行估计的资源规划时，请记住，成本可能与仅运行你的流水线工作相比，成本可能并不孤立。你可能还要支付数据存储和网络带宽成本，以跨区域或跨区域的写入和读取数据复制数据。此外，一些数据存储系统比其他数据存储系统更昂贵。尽管单元存储成本很低，但对于使用大量存储服务器上的大量计算资源的非常大的数据集或昂贵的数据访问模式，这些成本可能会迅速增加。通过定期检查你的数据集和修剪未使用的内容来帮助降低成本是很好的做法。

<!-- English original
Although the effectiveness of a series of pipeline stages should be measured according to its end-to-end SLO, the pipeline efficiency and resource usage should be measured at each individual stage. For example, imagine that you have many jobs using BigQuery and notice a significant increase in BigQuery resource usage after a release. If you can quickly determine which jobs are responsible, you can focus your engineering effort on those jobs to drive down costs.
-->

尽管一系列流水线阶段的有效性应根据其端到端 SLO 来衡量，但应在每个阶段测量流水线效率和资源使用情况。例如，假设你有许多使用 BigQuery 的作业，并注意到发布后 BigQuery 资源的使用情况显着增加。如果你可以快速确定哪些工作是负责的，你可以将你的工程工作集中在这些工作上以降低成本。

<!-- English original
<a id="ref-adhere_to_access_control_and_security_pol"></a>
-->

<a id="ref-adhere_to_access_control_and_security_pol"></a>

<!-- English original
<a id="sec-25"></a>
-->

<a id="sec-25"></a>

<!-- English original
### Adhere to Access Control and Security Policies
-->

### 遵守访问控制和安全策略

<!-- English original
Data flows through your system and is often persisted along the way.<a id="ref-idm140087954410832"></a> When managing any persisted data, we recommend <a id="ref-idm140087954418624"></a>you adhere to <a id="ref-idm140087954411248"></a>the following privacy, security, and data integrity principles:
-->

数据流经你的系统，并且通常会持续存在。<a id="ref-idm140087954410832"></a> 管理任何持久数据时，我们建议 <a id="ref-idm140087954418624"></a> 遵守 <a id="ref-idm140087954411248"></a> 遵循以下隐私、安全和数据完整性原则：

<!-- English original
- Avoid storing personally identifiable information (PII) in temporary storage. If you’re required to store PII temporarily, make sure the data is properly encrypted.
- Restrict access to the data. Grant each pipeline stage only the minimal access it needs to read the output data from the previous stage.
- Put time to live (TTL) limits on logs and PII.
-->

- 避免将个人身份信息（PII） 存储在临时存储中。如果你需要暂时存储 PII，请确保数据已正确加密。
- 限制对数据的访问。仅授予每个流水线阶段读取前一阶段的输出数据所需的最小访问权限。
- 为日志和 PII 留出时间（TTL） 限制。

<!-- English original
Consider a BigQuery instance that is tied to a GCP project whose access permissions can be managed with Google Cloud Identity and Access Management (e.g., the Dressy example described earlier). Creating different projects and instances per function allows more fine-grained scoping to restrict access. Tables can have a master project and cross-create views among client projects to allow them controlled access. For example, Dressy has restricted access to tables containing sensitive customer information for jobs from specific project roles.
-->

考虑一个与 GCP 项目相关联的 BigQuery 实例，该项目的访问权限可以通过 Google Cloud Identity 和 Access Management（例如，前面描述的 Dressy 示例）进行管理。每个函数创建不同的项目和实例允许更细粒度的范围限制访问。表可以具有主项目和客户端项目之间的交叉创建视图，以允许它们受控访问。例如，Dressy 限制了对包含特定项目角色的作业的敏感客户信息的表的访问。

<!-- English original
<a id="ref-plan_escalation_paths"></a>
-->

<a id="ref-plan_escalation_paths"></a>

<!-- English original
<a id="sec-26"></a>
-->

<a id="sec-26"></a>

<!-- English original
### Plan Escalation Paths
-->

### 规划升级处理路径

<!-- English original
It is important to design your pipeline to be resilient so that a system failure (like a machine or zonal outage) never triggers an SLO violation page. <a id="ref-idm140087954409904"></a>By the time you get paged, you need to manually intervene because all automated measures have been exhausted. If you have well-defined SLOs and reliable metrics and alert detection, you’ll be alerted before your customers notice or report issues. When an SLO is violated, it’s important to respond quickly and send proactive communication to your customers.<a id="ref-idm140087954401408"></a>
-->

将流水线设计为韧性非常重要，以便系统故障（如机器或区域中断）永远不会触发 SLO 违规值班告警。<a id="ref-idm140087954409904"></a>当你被发送值班告警时，你需要手动干预，因为所有自动化措施都已用尽。如果你有明确的 SLO 和可靠的指标和告警检测，你将在客户注意到或报告问题之前收到告警。当 SLO 被违反时，重要的是要快速响应并向你的客户发送主动的沟通。<a id="ref-idm140087954401408"></a>

<!-- English original
<a id="ref-pipeline_requirements_and_design"></a>
-->

<a id="ref-pipeline_requirements_and_design"></a>

<!-- English original
<a id="sec-27"></a>
-->

<a id="sec-27"></a>

<!-- English original
## Pipeline Requirements and Design
-->

## 流水线需求与设计

<!-- English original
Today’s market provides many pipeline technology and framework options, and it can be overwhelming to identify which one best suits your use case.<a id="ref-ix_dppipereq"></a> Some platforms provide fully managed pipelines. Others give you more flexibility but require more hands-on management. In SRE, we often take a significant amount of time during the design phase to assess which technology is the best fit. We compare and contrast the various design options based on user needs, product requirements, and system constraints. This section discusses tools you can use to both assess your pipeline technology options and make improvements to existing pipelines.
-->

今天的市场提供了许多流水线技术和框架选项，确定哪一种最适合你的用例可能会让人不知所措。<a id="ref-ix_dppipereq"></a> 一些平台提供完全托管的流水线。其他给你更多的灵活性，但需要更多的动手管理。在 SRE 中，我们经常在设计阶段花费大量时间来评估哪种技术最适合。我们根据用户需求、产品需求和系统约束比较和对比各种设计选项。本节讨论你可以用来评估你的流水线技术选项并改进现有流水线的工具。

<!-- English original
<a id="ref-what_features_do_you_needquestion_mark"></a>
-->

<a id="ref-what_features_do_you_needquestion_mark"></a>

<!-- English original
<a id="sec-28"></a>
-->

<a id="sec-28"></a>

<!-- English original
### What Features Do You Need?
-->

### 需要哪些功能？

<!-- English original
[Table 13-1](#ref-recommended_data_pipeline_features) provides a list of features we recommend you optimize for when managing a data processing pipeline.<a id="ref-idm140087954397104"></a><a id="ref-idm140087954398128"></a> Some of these features may already be present in your existing pipeline technology (e.g., via managed pipeline platforms, client application logic, or operational tools). Your application may not need some of these features—for example, you don’t need “exactly once” semantics if your work units are idempotent and can be performed more than once for the same result.
-->

[表 13-1](#ref-recommended_data_pipeline_features) 提供了我们建议你在管理数据处理流水线时优化的功能列表。<a id="ref-idm140087954397104"></a><a id="ref-idm140087954398128"></a> 其中一些功能可能已经存在于你现有的流水线技术中（例如，通过托管流水线平台、客户端应用程序逻辑或操作工具）。你的应用程序可能不需要其中一些功能——例如，如果你的工作单元是幂等的并且可以为相同的结果执行一次以上，则不需要“完全一次”语义。

<!-- English original
<table class="border" id="ref-recommended_data_pipeline_features">
<caption>Table 13-1. Recommended data pipeline features</caption>
<thead>
<tr>
<th><strong>Pipeline item</strong></th>
<th><strong>Feature</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>Latency</td>
<td>Use an API that supports streaming, batch, or both. Streaming processing is generally better than batch processing at supporting lower-latency applications. If you choose batch but might at some point want streaming, an API that is interchangeable may reduce the migration cost later.</td>
</tr>
<tr>
<td>Data correctness</td>
<td>
<p>Exactly-once semantics globally. You can require that data is processed (at most) once to get correct results.</p>
<p>Two-phase mutations.</p>
<p>Windowing functions for event processing and aggregations. You may want fixed time, session, or sliding windows to divide data (since data is not always processed in the order in which it’s received). You may also want in-order guarantees.</p>
<p>Black-box monitoring.</p>
<p>The ability to control the flow of multiple jobs or stages of your pipeline. This control should allow you to gate a job until another completes so the job does not process incomplete data.</p>
</td>
</tr>
<tr>
<td>High availability</td>
<td>
<p>Multihoming.</p>
<p>Autoscaling.</p>
</td>
</tr>
<tr>
<td>Mean Time to Resolve (MTTR) incidents in data processing</td>
<td>
<p>Tie your code changes to a release, which allows for fast rollbacks.</p>
<p>Have tested data backup and restore procedures in place.</p>
<p>In the event of an outage, ensure that you can easily drain a region from serving or processing.</p>
<p>Have useful alert messages, dashboards, and logs for debugging. In particular, your monitoring should be quick to identify the reason(s) why a pipeline is delayed and/or why data is corrupt.</p>
<p>Use data checkpointing to help recover faster when a pipeline is interrupted.</p>
</td>
</tr>
<tr>
<td>Mean Time to Detect (MTTD) outages</td>
<td>Ensure you have SLO monitoring in place. Monitoring out-of-SLO alerts allows you to detect issues that impact your customers. Alerting on the <a href="http://bit.ly/2J5tPum">symptom (versus the cause)</a> reduces monitoring gaps.</td>
</tr>
<tr>
<td>Development lifecycle to prevent errors from reaching production</td>
<td>We recommend running any changes in a canary environment before deploying to production. This strategy lowers the possibility of a change impacting SLOs in production.</td>
</tr>
<tr>
<td>Inspect and predict resource usage or cost</td>
<td>
<p>Create (or use an existing) resource accounting dashboard. Be sure to include resources like storage and network.</p>
<p>Create a metric that allows you to correlate or predict growth.</p>
</td>
</tr>
<tr>
<td>Ease of development</td>
<td>
<p>Support a language that best fits your use case. Often pipeline technologies limit your options to one or two languages.</p>
<p>Use a simple API for defining data transformations and expressing your pipeline logic. Consider the tradeoff between simplicity and flexibility.</p>
<p>Reuse base libraries, metrics, and reporting. When you’re creating a new pipeline, reusable resources allow you to focus development on any new business logic.</p>
</td>
</tr>
<tr>
<td>Ease of operation</td>
<td>
<p>Use existing automation and operational tools as much as possible. Doing so reduces operational costs, as you don’t need to maintain your own tools.</p>
<p>Automate as many operational tasks as possible.</p>
<p>Larger tasks that are performed infrequently may include a chain of dependencies and prerequisites that can be too numerous or complex for a human to assess in a timely manner (e.g., moving your data and pipeline stack from region A to region B, then turning down region A). To ease a transition like this, consider investing in automation. Perhaps introduce some pipeline health checks on the pipeline stack in region B before putting it into production.</p>
</td>
</tr>
</tbody>
</table>
-->

<table class="border" id="ref-recommended_data_pipeline_features">
<caption>表 13-1　推荐的数据流水线功能</caption>
<thead>
<tr>
<th><strong>流水线项目</strong></th>
<th><strong>特征</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>延迟</td>
<td>使用支持流式传输、批处理或两者兼而有之的 API。在支持低延迟应用的情况下，流处理通常优于批处理。如果你选择 Batch 但在某些时候可能想要流式传输，则可互换的 API 可能会在以后降低迁移成本。</td>
</tr>
<tr>
<td>数据正确性</td>
<td>
<p>正好是全球一次的语义。你可以要求（最多）处理一次数据以获得正确的结果。</p>
<p>两相突变。</p>
<p>用于事件处理和聚合的窗口函数。你可能需要固定的时间、会话或滑动窗口来划分数据（因为数据并不总是按照接收的顺序进行处理）。你可能还需要按顺序保证。</p>
<p>黑盒监控。</p>
<p>能够控制流水线中多个作业或阶段的流程。此控件应允许你在另一个完成之前完成作业，因此作业不会处理不完整的数据。</p>
</td>
</tr>
<tr>
<td>高可用性</td>
<td>
<p>多归宿。</p>
<p>自动扩缩容。</p>
</td>
</tr>
<tr>
<td>数据处理中的平均解决时间（MTTR）事件</td>
<td>
<p>将你的代码更改绑定到发布，从而实现快速回滚。</p>
<p>已测试数据备份和恢复程序。</p>
<p>确保发生故障时能轻松将服务流量或处理任务迁出受影响的区域。</p>
<p>具有用于调试的有用告警消息、仪表盘和日志。特别是，你的监控应快速确定流水线延迟和/或数据损坏原因的原因。</p>
<p>当流水线被中断时，使用数据检查点帮助更快地恢复。</p>
</td>
</tr>
<tr>
<td>平均检测时间（MTTD）中断</td>
<td>确保你有 SLO 监控到位。监控 Out-of-SLO 告警允许你检测影响客户的问题。告警 <a href="http://bit.ly/2J5tPum"> 症状（相对于原因）</a> 可以缩小监控间隙。</td>
</tr>
<tr>
<td>开发生命周期以防止错误到达生产</td>
<td>在部署到生产环境之前，我们建议在金丝雀环境中运行任何更改。这种策略降低了影响生产 SLO 的变化的可能性。</td>
</tr>
<tr>
<td>检查和预测资源使用或成本</td>
<td>
<p>创建（或使用现有的）资源会计控制面板。一定要包括存储和网络等资源。</p>
<p>创建一个允许你关联或预测增长的指标。</p>
</td>
</tr>
<tr>
<td>易于发展</td>
<td>
<p>支持最适合你的用例的语言。流水线技术通常将你的选项限制为一种或两种语言。</p>
<p>使用简单的 API 来定义数据转换和表达流水线逻辑。考虑简单性和灵活性之间的权衡。</p>
<p>重用基础库、指标和报告。当你创建新的流水线时，可重用的资源可让你将开发集中在任何新的业务逻辑上。</p>
</td>
</tr>
<tr>
<td>易于操作</td>
<td>
<p>尽可能使用现有的自动化和操作工具。这样做可以降低运营成本，因为你不需要维护自己的工具。</p>
<p>自动化尽可能多的操作任务。</p>
<p>不经常执行的较大任务可能包括一系列依赖项和先决条件，这些依赖项和先决条件可能过多或复杂，无法及时评估（例如，将数据和流水线堆栈从区域 A 移动到 B 区域，然后向下关闭区域 A）。为了缓解这样的过渡，考虑投资自动化。也许在投入生产之前对 B 区的流水线堆栈进行一些流水线健康检查。</p>
</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-idempotent_and_two_phase_mutations"></a>
-->

<a id="ref-idempotent_and_two_phase_mutations"></a>

<!-- English original
<a id="sec-29"></a>
-->

<a id="sec-29"></a>

<!-- English original
### Idempotent and Two-Phase Mutations
-->

### 幂等变更与两阶段变更

<!-- English original
Pipelines can process large amounts of data. When a pipeline fails, some data must be reprocessed.<a id="ref-idm140087954363680"></a> You can use the <em>idempotent mutations</em> design pattern to prevent storing duplicate or incorrect data.<a id="ref-idm140087954360400"></a> An [idempotent](http://bit.ly/2xyQqhP) mutation is a type of mutation that can be applied multiple times with the same result. <a id="ref-idm140087954356768"></a>Implementing this design pattern allows separate executions of a pipeline with the same input data to always produce the same result.
-->

流水线可以处理大量数据。当流水线出现故障时，必须重新处理一些数据。<a id="ref-idm140087954363680"></a> 你可以使用 <em>幂等突变</em> 设计模式来防止存储重复或不正确的数据。<a id="ref-idm140087954360400"></a> [幂等](http://bit.ly/2xyQqhP) 突变是一种可以多次应用并得到相同结果的突变。<a id="ref-idm140087954356768"></a>实现这种设计模式允许对具有相同输入数据的流水线进行单独的执行，以始终产生相同的结果。

<!-- English original
When testing or canarying a pipeline, you need to know if your applied mutations are acceptable to the pipeline owner according to the expected output.<a id="ref-idm140087954357168"></a> The <em>two-phase mutation</em> design pattern can help here. Typically, the data is read from a source and transformed, and then a mutation is applied. With two-phase mutation, the mutations themselves are stored in a temporary location. A separate verification step (or pipeline) can run against these potential mutations to validate them for correctness. A follow-up pipeline step applies the verified mutations only after the mutations pass validation. [Figure 13-4](#ref-two_phase_mutation) shows an example of two-phase mutation.
-->

在测试流水线或金丝雀部署流水线时，你需要根据预期的输出知道你的应用突变是否被流水线所有者接受。<a id="ref-idm140087954357168"></a> <em>两相突变</em> 设计模式可以在这里提供帮助。通常，从源读取数据并进行变换，然后应用突变。对于两相突变，突变本身存储在临时位置。单独的验证步骤（或流水线）可以针对这些潜在的突变运行，以验证它们的正确性。后续流水线步骤仅在突变通过验证后应用验证的突变。[图 13-4](#ref-two_phase_mutation) 显示了一个两相突变的例子。

<!-- English original
<a id="ref-two_phase_mutation"></a>
-->

<a id="ref-two_phase_mutation"></a>

<!-- English original
![Two-phase mutation](assets/tsrw_1304.png)
-->

![两相突变](assets/tsrw_1304.png)

<!-- English original
<em>Figure 13-4. Two-phase mutation</em>
-->

<em>图 13-4　两相突变</em>

<!-- English original
<a id="ref-checkpointing"></a>
-->

<a id="ref-checkpointing"></a>

<!-- English original
<a id="sec-30"></a>
-->

<a id="sec-30"></a>

<!-- English original
### Checkpointing
-->

### 设置检查点

<!-- English original
Typically, pipelines are long-running processes that analyze or mutate large amounts of data. <a id="ref-idm140087954348976"></a><a id="ref-idm140087954349664"></a>Without special consideration, pipelines that are terminated early will lose their state, requiring the entire pipeline to be executed again. This is especially true for pipelines that create AI models, as each iteration of the model calculation relies on previous calculations. <em>Checkpointing</em> is a technique that enables long-running processes like pipelines to periodically save partial state to storage so that they can resume the process later.
-->

通常，流水线是分析或修改大量数据的长期运行过程。<a id="ref-idm140087954348976"></a><a id="ref-idm140087954349664"></a>如果不考虑特别考虑，提前终止的流水线将失去其状态，要求重新执行整个流水线。对于创建 AI 模型的流水线来说尤其如此，因为模型计算的每次迭代都依赖于先前的计算。<em>Checkpointing</em> 是一种技术，它使像流水线这样的长时间运行的进程能够周期性地将部分状态保存到存储中，以便它们以后可以恢复该过程。

<!-- English original
While checkpointing is often used for the failure case, it’s also useful when a job needs to be preempted or rescheduled (e.g., to change CPU or RAM limits). The job can be cleanly shut down, and upon rescheduling, it’s able to detect which work units have already been processed. Checkpointing has the added advantage of enabling a pipeline to skip potentially expensive reads or computations because it already knows the work is done.
-->

虽然检查点通常用于故障情况，但当需要抢占或重新安排作业时（例如，更改 CPU 或 RAM 限制），它也很有用。工作可以干净地关闭，在重新安排时，它能够检测到哪些工作单元已经被处理过。Checkpointing 具有使流水线能够跳过可能昂贵的读取或计算的额外优势，因为它已经知道工作已完成。

<!-- English original
<a id="ref-code_patterns"></a>
-->

<a id="ref-code_patterns"></a>

<!-- English original
<a id="sec-31"></a>
-->

<a id="sec-31"></a>

<!-- English original
### Code Patterns
-->

### 代码模式

<!-- English original
Some common code patterns can make your pipelines more efficient to manage and reduce the effort required to make changes or updates.<a id="ref-idm140087954338064"></a><a id="ref-idm140087954346944"></a>
-->

一些常见的代码模式可以使你的流水线更有效地管理和减少进行更改或更新所需的工作量。<a id="ref-idm140087954338064"></a><a id="ref-idm140087954346944"></a>

<!-- English original
<a id="ref-reusing_code"></a>
-->

<a id="ref-reusing_code"></a>

<!-- English original
<a id="sec-32"></a>
-->

<a id="sec-32"></a>

<!-- English original
#### Reusing code
-->

#### 复用代码

<!-- English original
If you operate multiple similar pipelines and want to implement a new monitoring capability or metric, you have to instrument each separate system.<a id="ref-idm140087954337376"></a> This common workflow isn’t difficult if you use the right strategy. Implementing reusable code libraries allows you to add a metric for monitoring in one place and share it across multiple pipelines or stages. Shared libraries allow you to:
-->

如果你操作多个类似的流水线并希望实施新的监控功能或指标，则必须对每个单独的系统进行检测。<a id="ref-idm140087954337376"></a> 如果你使用正确的策略，这种常见的工作流程并不难。实现可重用的代码库允许你在一个地方添加监控指标，并在多个流水线或阶段共享它。共享库允许你：

<!-- English original
- Gain insight across all data pipelines in a standard way.
- Reuse other data analytics systems for each pipeline (e.g., a traffic report that works for all of your pipelines).
- Alert on the same metric for multiple jobs, such as a generic data freshness alert.
-->

- 以标准方式在所有数据流水线中获得洞察力。
- 为每个流水线重用其他数据分析系统（例如，适用于所有流水线的流量报告）。
- 针对多个作业（例如通用数据新鲜度告警）在同一指标上发出告警。

<!-- English original
<a id="ref-using_the_microservice_approach_to_creati"></a>
-->

<a id="ref-using_the_microservice_approach_to_creati"></a>

<!-- English original
<a id="sec-33"></a>
-->

<a id="sec-33"></a>

<!-- English original
#### Using the microservice approach to creating pipelines
-->

#### 采用微服务方式构建流水线

<!-- English original
When using microservices, it’s important to have a service perform a single task and do it well. <a id="ref-idm140087954329776"></a>It’s easier to operate a group of microservices that use the same core libraries, varying only in their business logic, than it is to operate many custom services. A similar pattern can apply to pipelines. Instead of creating one monolithic pipeline application, create smaller pipelines that you can release and monitor separately. In doing so, you will get the same benefits as you get from a microservices architecture.<a id="ref-idm140087954330176"></a>
-->

使用微服务时，让服务执行单个任务并做好工作非常重要。<a id="ref-idm140087954329776"></a> 操作一组使用相同核心库的微服务比操作许多定制服务更容易，这些库仅在其业务逻辑上有所不同。类似的模式可以应用于流水线。与创建一个整体流水线应用程序，不如创建更小的流水线，你可以单独发布和监控。这样做，你将获得与微服务架构相同的好处。<a id="ref-idm140087954330176"></a>

<!-- English original
<a id="ref-pipeline_production_readiness"></a>
-->

<a id="ref-pipeline_production_readiness"></a>

<!-- English original
<a id="sec-34"></a>
-->

<a id="sec-34"></a>

<!-- English original
### Pipeline Production Readiness
-->

### 流水线上线准备

<!-- English original
As <a id="ref-idm140087954326400"></a>discussed in [Chapter 18](18-sre-engagement-model.md#ref-sre_engagement_model), a PRR (Production Readiness Review) is the process that Google SRE teams use to onboard a new service.<a id="ref-ix_dppipereqpr"></a><a id="ref-ix_proddpp"></a> In the same spirit, we use a <em>pipeline maturity matrix</em> when consulting on the choice or design of a pipeline technology.
-->

如<a id="ref-idm140087954326400"></a>在[第 18](18-sre-engagement-model.md#ref-sre_engagement_model)章中讨论的，PRR（生产就绪评审）是 Google SRE 团队使用的流程。<a id="ref-ix_dppipereqpr"></a><a id="ref-ix_proddpp"></a> 本着同样的精神，我们在咨询流水线技术的选择或设计时使用 <em>流水线成熟度矩阵</em>。

<!-- English original
<a id="ref-pipeline_maturity_matrix"></a>
-->

<a id="ref-pipeline_maturity_matrix"></a>

<!-- English original
<a id="sec-35"></a>
-->

<a id="sec-35"></a>

<!-- English original
#### Pipeline maturity matrix
-->

#### 流水线成熟度矩阵

<!-- English original
The matrix in [Table 13-2](#ref-pipeline_maturity_matrix-id00070) measures five key characteristics (but you can extend the matrix to measure <a id="ref-ix_matdpp"></a>other characteristics you wish to optimize or standardize for):
-->

[表 13-2](#ref-pipeline_maturity_matrix-id00070) 中的矩阵测量了五个关键特征（但你可以扩展矩阵以测量 <a id="ref-ix_matdpp"></a> 其他你希望优化或标准化的特性：

<!-- English original
- Failure tolerance
- Scalability
- Monitoring and debugging
- Transparency and ease of implementation
- Unit and integration testing
-->

- 容错
- 可扩展性
- 监控和调试
- 透明和易于实施
- 单元和集成测试

<!-- English original
The maturity matrix represents the collective knowledge of many pipeline experts at Google. These individuals are responsible for running pipelines across multiple Google products and productionizing the associated systems.
-->

成熟度矩阵代表了 Google 许多流水线专家的集体知识。这些人负责跨多个 Google 产品运行流水线并生产相关系统。

<!-- English original
Each characteristic is measured on a scale of 1 to 5, where 1 represents “Chaotic” (unplanned, ad hoc, risky, fully manual) and 5 represents “Continuous improvement.” To score your system, read the descriptions for each characteristic below, and select the best matching milestone. If more than one milestone applies, use the score in the middle (i.e., 2 or 4). A completed scoresheet will give you a clear picture of where your system needs improvement.
-->

每个特征都以 1 到 5 的等级进行测量，其中 1 代表“混乱”（计划外的、有风险的、完全手动的），5 代表“持续改进”。要对你的系统进行评分，请阅读下面每个特征的描述，并选择最佳匹配里程碑。如果适用于不止一个里程碑，请使用中间的分数（即 2 或 4）。完整的评分表将让你清楚地了解你的系统需要改进的位置。

<!-- English original
We recommend that you spend the time to make improvements in any weak areas identified by the matrix. Instrumenting monitoring, alerting, and other tooling recommended by the matrix can be time-intensive. When making improvements, you can start by looking for existing products or open source tools that fit your needs instead of creating your own. At Google, we encourage teams to use existing pipeline technologies or tools that provide out-of-the-box pipeline support and features. The more tools and processes that can be reused, the better.
-->

我们建议你花时间对矩阵确定的任何弱点进行改进。由矩阵推荐的仪表监控、告警和其他工具可能是耗时的。在进行改进时，你可以首先寻找适合你需求的现有产品或开源工具，而不是创建自己的工具。在 Google 中，我们鼓励团队使用现有的流水线技术或工具，以提供开箱即用的流水线支持和功能。可以重复使用的工具和流程越多越好。

<!-- English original
<table class="border pagebreak-before" id="ref-pipeline_maturity_matrix-id00070">
<caption>Table 13-2. Pipeline maturity matrix, with example milestones for beginning, medium, and advanced maturity</caption>
<thead>
<tr>
<th> </th>
<th><strong>1. Chaotic</strong></th>
<th><strong>3. Functional</strong></th>
<th><strong>5. Continuous improvement</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="6"><strong>Failure tolerance</strong></td>
</tr>
<tr>
<td>Failover</td>
<td>No <a id="ref-idm140087954307568"></a>support for failover</td>
<td>Some support for work unit retries (even if manual)</td>
<td>Multihomed with automatic failover</td>
</tr>
<tr>
<td>Global work scheduling</td>
<td>No support for global work scheduling, multihoming, or failover</td>
<td>Support for hot/hot/hot processing (process same work in all three regions so if any region is unavailable, there is at least one still running)</td>
<td>Support for effective warm/warm/warm processing (distribute work in all three regions and store work centrally to deal with any region loss)</td>
</tr>
<tr>
<td>Failed task management</td>
<td>No support for failed work units</td>
<td>—</td>
<td>
<p>Automatic retries for failed work units</p>
<p>Automatic quarantine of bad work units</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>Scalability</strong></td>
</tr>
<tr>
<td>Automatic scaling<a id="ref-idm140087954288912"></a> of available worker pool</td>
<td>No autoscaling; manual intervention required</td>
<td>Autoscaling works with the use of additional manual tools</td>
<td>Built-in automatic autoscaling support with no requirement for configuration inside a third-party tool</td>
</tr>
<tr>
<td>Automatic dynamic resharding to effect balanced load across the pool</td>
<td>Work units are fixed with no ability to make changes</td>
<td>Supports manual resharding of work, or resharding can be achieved automatically with additional code</td>
<td>Built-in support for dynamic subsharding to balance work across the available worker pool</td>
</tr>
<tr>
<td>Load shedding/task prioritization</td>
<td>No work unit prioritization exists</td>
<td>Some capability for work unit prioritization</td>
<td>
<p>An easy-to-use feature for work unit prioritization exists</p>
<p>Built-in support for load shedding</p>
<p>Workers understand preemption notification, after which a worker will clean up (finish work/mitigate)</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>Monitoring and debugging</strong></td>
</tr>
<tr>
<td>Debugging tools and capabilities</td>
<td>No logs; no way to identify or track failed work units</td>
<td>There is a solution to identify a failed work<a id="ref-idm140087954275088"></a> unit and extract associated logs</td>
<td>
<p>There is a solution <a id="ref-idm140087954273648"></a>that allows a user to access logs for the time at which the work unit failed; this data is retrieved directly from the failed work unit</p>
<p>There is a solution to automatically quarantine and replay a failed work unit</p>
</td>
</tr>
<tr>
<td>Dashboards and visualizations</td>
<td>No dashboards or visualization solutions<a id="ref-idm140087954269184"></a> that support the display of pipeline information</td>
<td>
<p>There is an easy-to-configure dashboard showing the following information:</p>
<ul>
<li>
<p>Number of work units in various stages of completion</p>
</li>
<li>
<p>Latency and aging information for each stage</p>
</li>
</ul>
</td>
<td>
<p>A fine-grained visualization of the entire execution map for a pipeline</p>
<p>A<a id="ref-idm140087954263968"></a> visualization for delays up to each stage</p>
<p>A visualization and rationale for throttling and pushback</p>
<p>Information about limiting factors due to resource usage</p>
<p>Information about the distribution of internal state worker machines (e.g., stack graph)</p>
<p>Information about how many work units are failing, stuck, or slow</p>
<p>Historical run statistics are presented and preserved</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>Ease of implementation and transparency</strong></td>
</tr>
<tr>
<td>Discoverability</td>
<td>No feature for discoverability (a list of the pipelines that are running and their status)</td>
<td>Some support for <a id="ref-idm140087954256816"></a>discoverability; manual setup might be required, or not all pipelines are discoverable</td>
<td>Built-in support for automatic discoverability; a global data registry service that allows the listing of configured pipelines</td>
</tr>
<tr>
<td>Code</td>
<td>Significant setup cost for using the technology</td>
<td>Some reusable components available</td>
<td>
<p>Base frameworks are available and require minimum code</p>
<p>The pipeline can be configured in machine-readable format</p>
<p>Zero config</p>
<p>Libraries with semantics similar to other pipeline solutions that are most heavily used in related teams</p>
</td>
</tr>
<tr>
<td>Documentation and best practices</td>
<td>Sparse or outdated documentation</td>
<td>Minimal setup documentation for each component</td>
<td>
<p>Comprehensive and up-to-date documentation</p>
<p>Training examples for new users</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>Unit and integration testing</strong></td>
</tr>
<tr>
<td>Unit testing framework</td>
<td>No support or unit testing framework</td>
<td>
<p>Tests take a long time to run and frequently time<a id="ref-idm140087954242288"></a> out</p>
<p>Too many resource requirements</p>
<p>No code coverage support</p>
<p>Easy to switch data sources to test a resource</p>
</td>
<td>
<p>Runs with <a href="https://github.com/google/sanitizers">sanitizers</a> (ASAN, TSAN, etc.)</p>
<p>The build dependency graph is as small as possible</p>
<p>Code coverage support</p>
<p>Provides debugging info and results</p>
<p>No external dependencies</p>
<p>Built-in test data generation library</p>
</td>
</tr>
<tr>
<td>Ease of configuration (this has direct relevance to the scalability aspect of the pipeline)</td>
<td>Test configuration is not supported or requires a significant amount of time to learn, in addition to learning about the pipeline itself—for example, testing uses a different programming language and a different API than the pipeline</td>
<td>The first integration test requires significant setup, but subsequent tests are either a copy/paste or an extension to the first with minimal overrides—for example, a test data generator could be minimally tweaked to support collecting test data for many different pipeline applications</td>
<td>Decoupling from production configuration, while not preventing reuse; easier to define integration test configuration and reuse relevant parts of prod configuration</td>
</tr>
<tr>
<td>Support for integration testing frameworks (this describes how well a pipeline should interact and support various integration testing methodologies, which are not necessarily part of the pipeline itself)</td>
<td>Using Cloud or third-party open source tools for diffing, monitoring, integration testing, and so on, can be difficult to implement and/or resource-intensive; requires in-house tools or tools do not exist</td>
<td>
<p>Minimal documentation and examples of integration testing tools and methodologies used in conjunction with the pipeline</p>
<p>Large amount of time required even for data sets with minimal input</p>
<p>Difficult to trigger on-demand execution for testing scenarios</p>
<p>Difficult to separate production from nonproduction concerns (e.g., all event logs go to production logging service)</p>
</td>
<td>
<p>Built-in support for scaled-down input data</p>
<p>Support for diffing of output data (e.g., persisting output test data)</p>
<p>Configurable monitoring for test run validation</p>
<p>Ample documentation and examples of integration tests built for the pipeline</p>
</td>
</tr>
</tbody>
</table>
-->

<table class="border pagebreak-before" id="ref-pipeline_maturity_matrix-id00070">
<caption>表 13-2　流水线成熟度矩阵，具有初级、中期和高级成熟度的示例里程碑</caption>
<thead>
<tr>
<th> </th>
<th><strong>1.混乱</strong></th>
<th><strong>3. 功能性</strong></th>
<th><strong>5. 持续改进</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="6"><strong>容错</strong></td>
</tr>
<tr>
<td>故障转移</td>
<td>否 <a id="ref-idm140087954307568"></a>支持故障转移</td>
<td>一些支持工作单元重试（即使是手动）</td>
<td>自动故障转移的多宿主</td>
</tr>
<tr>
<td>全球工作调度</td>
<td>不支持全局工作调度、多宿主或故障转移</td>
<td>支持热/热/热处理（在所有三个区域中处理相同的工作，因此如果任何区域不可用，至少仍有一个正在运行）</td>
<td>支持有效的暖/暖/暖处理（在所有三个地区分发工作，集中存储工作以应对任何地区损失）</td>
</tr>
<tr>
<td>任务管理失败</td>
<td>不支持失败的工作单元</td>
<td>—</td>
<td>
<p>故障工作单元的自动重试</p>
<p>坏工单元的自动隔离</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>可扩展性</strong></td>
</tr>
<tr>
<td>可用工作池的自动扩缩容<a id="ref-idm140087954288912"></a></td>
<td>没有自动扩缩容；需要人工干预</td>
<td>使用附加手动工具自动扩缩容</td>
<td>内置自动自动扩缩容支持，无需在第三方工具内配置</td>
</tr>
<tr>
<td>自动动态重新分片，以实现整个池的平衡负载</td>
<td>工作单元是固定的，无法进行更改</td>
<td>支持手动重新分片，或者可以通过附加代码自动实现重新分片</td>
<td>内置对动态子分片的支持，以平衡可用的工作池之间的工作</td>
</tr>
<tr>
<td>减载/任务优先级</td>
<td>不存在工作单元优先级</td>
<td>工作单元优先级的一些能力</td>
<td>
<p>存在一个易于使用的工作单元优先级功能</p>
<p>内置减载支持</p>
<p>工作进程能够识别抢占通知，收到通知后会进行清理（完成手头的工作或采取止血措施）</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>监控和调试</strong></td>
</tr>
<tr>
<td>调试工具和功能</td>
<td>没有日志；无法识别或跟踪失败的工作单元</td>
<td>有一个解决方案可以识别失败的工作<a id="ref-idm140087954275088"></a> 单元并提取相关的日志</td>
<td>
<p>有一个解决方案 <a id="ref-idm140087954273648"></a> 允许用户在工作单元失败的时间内访问日志；此数据直接从失败的工作单元中检索</p>
<p>有一个解决方案可以自动隔离和重播失败的工作单元</p>
</td>
</tr>
<tr>
<td>仪表盘和可视化</td>
<td>没有支持流水线信息显示的仪表盘或可视化解决方案<a id="ref-idm140087954269184"></a></td>
<td>
<p>有一个易于配置的仪表盘，显示以下信息：</p>
<ul>
<li>
<p>完成各个阶段的工作单元数量</p>
</li>
<li>
<p>每个阶段的延迟和老化信息</p>
</li>
</ul>
</td>
<td>
<p>流水线整个执行映射的细粒度可视化</p>
<p>A<a id="ref-idm140087954263968"></a> 可视化到每个阶段的延迟</p>
<p>节流和推迟的可视化和理由</p>
<p>有关资源使用限制因素的信息</p>
<p>有关内部状态工作机器分布的信息（例如，堆栈图）</p>
<p>关于有多少工作单元发生故障、卡住或缓慢的信息</p>
<p>呈现和保存历史运行统计数据</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>易于实施和透明度</strong></td>
</tr>
<tr>
<td>发现性</td>
<td>没有可发现性的功能（正在运行的流水线列表及其状态）</td>
<td>一些支持 <a id="ref-idm140087954256816"></a> 可发现性；可能需要手动设置，或者不是所有流水线都可以发现</td>
<td>内置支持自动可发现性；允许列出已配置流水线的全局数据注册表服务</td>
</tr>
<tr>
<td>代码</td>
<td>使用该技术的显着设置成本</td>
<td>一些可重复使用的组件</td>
<td>
<p>基本框架可用并需要最少的代码</p>
<p>流水线可以配置为机器可读格式</p>
<p>零配置</p>
<p>具有类似于相关团队中使用最多的其他流水线解决方案的语义库</p>
</td>
</tr>
<tr>
<td>文档和最佳实践</td>
<td>稀疏或过时的文档</td>
<td>每个组件的最小设置文档</td>
<td>
<p>全面和最新的文档</p>
<p>新用户培训示例</p>
</td>
</tr>
<tr>
<td colspan="6"><strong>单元和集成测试</strong></td>
</tr>
<tr>
<td>单元测试框架</td>
<td>没有支持或单元测试框架</td>
<td>
<p>测试需要很长时间才能运行并经常使用时间<a id="ref-idm140087954242288"></a></p>
<p>资源需求过多</p>
<p>无代码覆盖支持</p>
<p>易于切换数据源以测试资源</p>
</td>
<td>
<p>使用 <a href="https://github.com/google/sanitizers">Sanitizers</a> 运行（Asan、Tsan 等）</p>
<p>构建依赖关系图尽可能小</p>
<p>代码覆盖支持</p>
<p>提供调试信息和结果</p>
<p>没有外部依赖项</p>
<p>内置测试数据生成库</p>
</td>
</tr>
<tr>
<td>易于配置（这与流水线的可伸缩性方面有直接相关性）</td>
<td>不支持测试配置或需要大量时间来学习，例如，测试使用不同的编程语言和与流水线不同的 API</td>
<td>第一个集成测试需要大量设置，但后续测试要么是复制/粘贴，要么是对第一个的扩展，覆盖最少的覆盖物——例如，可以对测试数据生成器进行最小程度的调整，以支持为许多不同的流水线应用收集测试数据</td>
<td>与生产配置分离，同时不阻止重用；更轻松地定义集成测试配置并重用产品配置的相关部分</td>
</tr>
<tr>
<td>支持集成测试框架（这描述了流水线应该如何交互和支持各种集成测试方法，这些方法不一定是流水线本身的一部分）</td>
<td>使用云或第三方开源工具进行差异、监控、集成测试等，可能难以实施和/或资源密集型；需要内部工具或工具不存在</td>
<td>
<p>与流水线结合使用的集成测试工具和方法的最少文档和示例</p>
<p>即使是输入最少的数据集也需要大量时间</p>
<p>难以触发测试场景的按需执行</p>
<p>难以将生产与非生产问题分开（例如，所有事件日志都转到生产记录服务）</p>
</td>
<td>
<p>内置缩小输入数据的支持</p>
<p>支持输出数据的差异（例如，持续输出测试数据）</p>
<p>用于测试运行验证的可配置监控</p>
<p>为流水线构建的大量文档和集成测试示例</p>
</td>
</tr>
</tbody>
</table>

<!-- English original
<a id="ref-pipeline_failures_prevention_and_response"></a>
-->

<a id="ref-pipeline_failures_prevention_and_response"></a>

<!-- English original
<a id="sec-36"></a>
-->

<a id="sec-36"></a>

<!-- English original
## Pipeline Failures: Prevention and Response
-->

## 预防和应对流水线故障

<!-- English original
A pipeline can fail for many <a id="ref-idm140087954224560"></a>reasons, but the most common<a id="ref-idm140087954221744"></a> culprits <a id="ref-idm140087954220416"></a>are data delay and data corruption.<a id="ref-ix_dppipefail"></a> When an outage <a id="ref-ix_faildpp"></a>occurs, finding and repairing the issue quickly will greatly reduce its impact. At Google, when an outage or SLO violation occurs, we track metrics for MTTD and MTTR. Tracking these metrics indicates how effective we are at detecting and repairing an issue. In the postmortem that follows any outage at Google, we analyze the cause of the outage to elicit any patterns and address sources of operational toil.
-->

由于许多 <a id="ref-idm140087954224560"></a> 原因，流水线可能会失败，但最常见的 <a id="ref-idm140087954221744"></a> 罪魁祸首 <a id="ref-idm140087954220416"></a> 是数据延迟和数据损坏。<a id="ref-ix_dppipefail"></a> 当中断 <a id="ref-ix_faildpp"></a> 发生时，快速发现和修复问题将大大减少其影响。在 Google 中，当发生中断或 SLO 违规时，我们会跟踪 MTTD 和 MTTR 的指标。跟踪这些指标表明我们在检测和修复问题方面的有效性。在 Google 中断后的事后复盘中，我们分析了中断的原因，以引出任何模式和解决操作琐碎事务的来源。

<!-- English original
This section describes some common failure modes, methods to effectively respond to pipeline failures, and strategies to help you prevent future pipeline failures.
-->

本节介绍了一些常见的故障模式、有效响应流水线故障的方法以及帮助你防止未来流水线故障的策略。

<!-- English original
<a id="ref-potential_failure_modes"></a>
-->

<a id="ref-potential_failure_modes"></a>

<!-- English original
<a id="sec-37"></a>
-->

<a id="sec-37"></a>

<!-- English original
### Potential Failure Modes
-->

### 潜在故障模式

<!-- English original
<a id="ref-delayed_data"></a>
-->

<a id="ref-delayed_data"></a>

<!-- English original
<a id="sec-38"></a>
-->

<a id="sec-38"></a>

<!-- English original
#### Delayed data
-->

#### 数据延迟

<!-- English original
A pipeline can fail if its input or output is delayed. <a id="ref-idm140087954210912"></a>Without the proper precautions, a downstream job may start running even though it doesn’t have the necessary data. <a id="ref-idm140087954211440"></a><a id="ref-idm140087954207952"></a>Stale data is almost always better than incorrect data. If your pipeline processes incomplete or corrupt data, errors will propagate downstream. Restoring or reprocessing bad data takes time and can prolong an outage. Instead, if your pipeline stalls, waits for data, and then resumes once the data becomes available, the data remains high quality. Creating data dependencies that are respected by all stages is important.
-->

如果流水线的输入或输出延迟，流水线可能会失败。<a id="ref-idm140087954210912"></a>如果没有适当的预防措施，下游作业可能会开始运行，即使它没有必要的数据。<a id="ref-idm140087954211440"></a><a id="ref-idm140087954207952"></a>陈旧的数据几乎总是比不正确的数据好。如果你的流水线处理不完整或损坏的数据，错误将向下传播。恢复或重新处理不良数据需要时间，并且可能会延长中断时间。相反，如果你的流水线停滞、等待数据，然后在数据可用时恢复，数据仍保持高质量。创建所有阶段都尊重的数据依赖关系非常重要。

<!-- English original
Depending on the type of pipeline, the impact of delayed data can range from stale application data to stalled pipelines. In batch processing pipelines, each stage waits for its predecessor to finish before it begins. Streaming systems are more flexible: using event-time processing, such as Dataflow, a downstream stage can start a portion of work as soon as the corresponding upstream portion completes, rather than waiting for all portions to complete.
-->

根据流水线的类型，延迟数据的影响范围从陈旧的应用数据到停滞的流水线。在批处理流水线中，每个阶段都等待其前身在开始之前完成。流系统更灵活：使用事件时间处理（如数据流），下游阶段可以在相应的上游部分完成后立即开始一部分工作，而不是等待所有部分完成。

<!-- English original
When an outage of this nature occurs, you will likely need to notify any dependent services. If the outage is user-visible, you may also have to notify your customers. When you’re debugging pipeline outages, it’s helpful to see the progress of current and past pipeline runs, and to have direct links to log files and a diagram of the flow of data. It’s also useful to be able to trace a unit of work through the system while analyzing its counters and statistics.
-->

当发生这种性质的中断时，你可能需要通知任何依赖服务。如果中断是用户可见的，你可能还必须通知你的客户。当你调试流水线中断时，查看当前和过去流水线运行的进度以及直接链接到日志文件和数据流图表是很有帮助的。在分析其计数器和统计数据的同时，通过系统跟踪一个工作单元也很有用。

<!-- English original
<a id="ref-corrupt_data"></a>
-->

<a id="ref-corrupt_data"></a>

<!-- English original
<a id="sec-39"></a>
-->

<a id="sec-39"></a>

<!-- English original
#### Corrupt data
-->

#### 数据损坏

<!-- English original
If undetected, corrupt pipeline data (input and/or output) can cause user-facing issues.<a id="ref-idm140087954205264"></a> You can circumvent many user-facing issues by having tests that identify corrupt data in place, and using logic that alerts you to potential corruption. For example, pipeline systems can implement blocking policies and abuse/spam detection to automatically or manually filter out bad sources of data.
-->

如果未检测到，损坏的流水线数据（输入和/或输出）可能会导致面向用户的问题。<a id="ref-idm140087954205264"></a> 你可以通过使用识别损坏数据的测试并使用提醒你潜在损坏的逻辑来规避许多面向用户的问题。例如，流水线系统可以实施阻止策略和滥用/垃圾邮件检测，以自动或手动过滤掉不良数据源。

<!-- English original
Corrupt data can have many causes: software bugs, data incompatibility, unavailable regions, configuration bugs, and so on. There are two main steps involved in fixing corrupt data:
-->

损坏的数据可能有很多原因：软件错误、数据不兼容、不可用区域、配置错误等。修复损坏的数据涉及两个主要步骤：

<!-- English original
1. Mitigate the impact by preventing further corrupt data from entering the system.
2. Restore your data from a previously known good version, or reprocess to repair the data.
-->

1. 通过防止进一步损坏的数据进入系统来减轻影响。
2. 从以前已知的良好版本中恢复数据，或重新处理以修复数据。

<!-- English original
If a single region is serving corrupt data, you may need to drain your serving jobs and/or data processing from that region. If a software or configuration bug is at fault, you may need to quickly roll back the relevant binary. Often, data corruption can cause windows of data that are incorrect and need to be reprocessed once the underlying issue has been fixed, such as fixing a software bug in a pipeline binary. To reduce the cost of reprocessing, consider selective reprocessing—read in and process only the user or account information impacted by the data corruption. Alternatively, you could persist some intermediate data that can serve as a checkpoint to avoid reprocessing a pipeline from end to end.
-->

如果只有一个区域在返回损坏的数据，可能需要将提供服务的作业、数据处理任务或两者一起迁出该区域。如果原因是软件或配置缺陷，可能还需要迅速回滚相关的二进制文件。数据损坏往往会导致某些时间窗口内的数据有误，修复底层问题（例如流水线程序中的软件缺陷）后，必须重新处理这些数据。为了降低成本，可以选择性地重新处理，只读取并处理受影响的用户或账号信息。也可以持久化部分中间数据作为检查点，以免从头到尾重新运行整条流水线。

<!-- English original
If the output of your pipeline is corrupt, downstream jobs may propagate the corrupt data or serving jobs may serve incorrect data. Even with the best testing, development, and release practices in place, a software or configuration bug can introduce data corruption. We recommend that you plan for this eventuality and have the ability to quickly reprocess and restore your data. Recovering from this kind of data corruption is labor-intensive and difficult to automate.
-->

如果流水线的输出已损坏，下游作业可能会传播损坏的数据或服务作业可能提供不正确的数据。即使有了最好的测试、开发和发布实践，软件或配置错误也会引入数据损坏。我们建议你为这种可能性进行计划，并能够快速重新处理和恢复你的数据。从这种数据损坏中恢复是劳动密集型且难以自动化的。

<!-- English original
<a id="ref-potential_causes"></a>
-->

<a id="ref-potential_causes"></a>

<!-- English original
<a id="sec-40"></a>
-->

<a id="sec-40"></a>

<!-- English original
### Potential Causes
-->

### 潜在原因

<!-- English original
<a id="ref-pipeline_dependencies"></a>
-->

<a id="ref-pipeline_dependencies"></a>

<!-- English original
<a id="sec-41"></a>
-->

<a id="sec-41"></a>

<!-- English original
#### Pipeline dependencies
-->

#### 流水线依赖项

<!-- English original
When you’re trying to determine the cause of an outage, it’s useful to investigate pipeline dependencies, such<a id="ref-idm140087954183472"></a> as storage, network systems, or other services.<a id="ref-idm140087954182320"></a><a id="ref-idm140087954194096"></a> These dependencies may be throttling your requests/traffic or, if they are out of resources, refusing any new data. The rate of input/output can slow for a variety of reasons:
-->

当你尝试确定中断的原因时，将流水线依赖项（例如 <a id="ref-idm140087954183472"></a>）作为存储、网络系统或其他服务进行调查是很有用的。<a id="ref-idm140087954182320"></a><a id="ref-idm140087954194096"></a> 这些依赖项可能会限制你的请求/流量，或者，如果它们没有资源，则拒绝任何新数据。由于多种原因，输入/输出速度可能会变慢：

<!-- English original
- The output sink or storage could be refusing writes of a piece of data.
- There could be a particular hotspot data range that cannot complete.
- There might be a storage bug.
-->

- 输出接收器或存储器可能拒绝写入一段数据。
- 可能有一个特定的热点数据范围无法完成。
- 可能有存储错误。

<!-- English original
Some pipeline dependency issues won’t resolve themselves. It’s important to file a ticket or bug, and to allow for enough time to add more resources or address traffic patterns. Implementing load balancing and dropping low-priority data may help mitigate the impact.
-->

一些流水线依赖性问题无法自行解决。提交工单或错误非常重要，并留出足够的时间来添加更多资源或解决流量模式。实现负载均衡和删除低优先级数据可能有助于减轻影响。

<!-- English original
<a id="ref-pipeline_application_or_configuration"></a>
-->

<a id="ref-pipeline_application_or_configuration"></a>

<!-- English original
<a id="sec-42"></a>
-->

<a id="sec-42"></a>

<!-- English original
#### Pipeline application or configuration
-->

#### 流水线应用程序或配置

<!-- English original
A pipeline failure could be the result of a bottleneck, a bug in your pipeline jobs, or a bug in the configurations <a id="ref-idm140087954180288"></a>themselves (e.g., CPU-intensive processing, performance regression, out-of-memory failures, abusive data prone to hotspotting, or configs that point to the incorrect input/output locations). Depending on the cause, there are several possible solutions:
-->

流水线故障可能是由于瓶颈、流水线作业中的错误或配置中的错误 <a id="ref-idm140087954180288"></a>themselves（例如，CPU 密集型处理、性能回归、内存不足故障、滥用数据倾向于到热点点，或指向错误输入/输出位置的配置）。根据原因，有几种可能的解决方案：

<!-- English original
- Roll back the binary/config, cherry-pick a fix, or repair any permission issues.
- Consider restructuring the data that’s causing the issue.
-->

- 回滚二进制/配置，挑选修复或修复任何权限问题。
- 考虑重组导致问题的数据。

<!-- English original
Application or <a id="ref-idm140087954174608"></a>configuration errors can introduce data incorrectness or lead to delayed data. These kinds of errors are the most common causes of outages. We recommend spending time on pipeline development and ensuring that new binaries and configurations perform well in a nonproduction environment before they are fully deployed.
-->

应用程序或 <a id="ref-idm140087954174608"></a> 配置错误可能会引入数据错误或导致数据延迟。这些类型的错误是中断的最常见原因。我们建议将时间花在流水线开发上，并确保在新的二进制文件和配置在完全部署之前在非生产环境中表现良好。

<!-- English original
<a id="ref-unexpected_resource_growth"></a>
-->

<a id="ref-unexpected_resource_growth"></a>

<!-- English original
<a id="sec-43"></a>
-->

<a id="sec-43"></a>

<!-- English original
#### Unexpected resource growth
-->

#### 资源用量意外增长

<!-- English original
A sudden and unplanned jump in system load may cause a pipeline to fail.<a id="ref-idm140087954169968"></a> You may need additional unplanned resources to keep your service running. Automatic scaling of your application jobs can help meet the demand of new load, but you should also be aware that an increased pipeline load can also put a strain on downstream dependencies—you may also need to plan for more storage and/or network resources.
-->

系统负载的突然和计划外的跳跃可能会导致流水线出现故障。<a id="ref-idm140087954169968"></a> 你可能需要额外的非计划资源来保持你的服务运行。自动扩展应用程序作业可以帮助满足新负载的需求，但你还应该意识到，增加的流水线负载也会给下游依赖带来压力——你可能还需要计划更多的存储和/或网络资源。

<!-- English original
Good resource planning and accurate growth prediction can help in these cases, but such predictions may not always be correct. We recommend becoming familiar with the process of requesting additional emergency resources. Depending on the nature of your pipeline’s deployment and the quantity of resources required, the time needed to acquire these resources can be substantial. Therefore, we recommend preparing interim solutions to keep your service up and running—for example, prioritize different classes of data through your pipeline.
-->

在这些情况下，良好的资源规划和准确的增长预测会有所帮助，但这种预测可能并不总是正确的。我们建议熟悉请求额外紧急资源的过程。根据流水线部署的性质和所需资源的数量，获取这些资源所需的时间可能很长。因此，我们建议准备临时解决方案以保持你的服务正常运行，例如，通过你的流水线优先考虑不同类别的数据。

<!-- English original
<a id="ref-region_level_outage"></a>
-->

<a id="ref-region_level_outage"></a>

<!-- English original
<a id="sec-44"></a>
-->

<a id="sec-44"></a>

<!-- English original
#### Region-level outage
-->

#### 区域级服务中断

<!-- English original
A regional outage is bad for all pipelines, but singly homed pipelines are particularly vulnerable.<a id="ref-idm140087954167696"></a> If your pipeline runs in a single region that suddenly becomes unavailable, the pipeline will stop until the region comes back up. If you have multihomed pipelines with automatic failover, your response may be as simple as draining processing or serving from an affected region until the outage is over. When a region is down, data can become stranded or delayed, resulting in incorrect output from your pipeline. As a result, the correctness of the data output from any dependent jobs or services may <a id="ref-idm140087954161808"></a>be compromised.<a id="ref-idm140087954157744"></a>
-->

区域中断对所有流水线都有影响，仅部署在单个区域的流水线尤其脆弱。<a id="ref-idm140087954167696"></a>如果唯一的运行区域突然不可用，流水线就会停下来，直到该区域恢复。如果流水线部署在多个区域且能自动故障转移，可能只需暂时把处理任务或服务流量迁出受影响的区域，待故障结束后再迁回。区域中断可能导致数据滞留或延迟，进而使流水线输出错误的结果。依赖这些结果的作业或服务，其输出数据的正确性也可能<a id="ref-idm140087954161808"></a>受到影响。<a id="ref-idm140087954157744"></a>

<!-- English original
<a id="ref-case_study_spotify"></a>
-->

<a id="ref-case_study_spotify"></a>

<!-- English original
<a id="sec-45"></a>
-->

<a id="sec-45"></a>

<!-- English original
## Case Study: Spotify
-->

## 案例研究：Spotify

<!-- English original
<em>by Igor Maravić</em>
-->

<em>作者：Igor Maravić</em>

<!-- English original
Spotify is the leading music streaming company in the world. Every day, tens of millions of people use Spotify to listen to their favorite songs, share music with their friends, and discover new artists.<a id="ref-ix_dppipecsSP"></a><a id="ref-ix_Spotcs"></a>
-->

Spotify 是世界领先的音乐流媒体公司。每天，数以千万计的人使用 Spotify 聆听他们最喜欢的歌曲，与朋友分享音乐，并发现新的艺术家。<a id="ref-ix_dppipecsSP"></a><a id="ref-ix_Spotcs"></a>

<!-- English original
This case study describes our event delivery system, which is responsible for reliably collecting instrumentation data generated from Spotify applications. The data produced by this system helps us to better understand our end users and to provide them with the right music at the right time.
-->

本案例研究描述了我们的事件传递系统，该系统负责可靠地收集 Spotify 应用程序生成的仪器数据。该系统产生的数据有助于我们更好地了解我们的最终用户，并在正确的时间为他们提供正确的音乐。

<!-- English original
> **Note**
>
> In this case study, a “customer” refers to the development teams within Spotify that use data from the event delivery system. “End user” refers to individuals that use the Spotify service to listen to music.
-->

> **注意**
>
> 在本案例研究中，“客户”是指 Spotify 中使用来自事件交付系统的数据的开发团队。“最终用户”是指使用 Spotify 服务收听音乐的个人。

<!-- English original
<a id="ref-event_delivery"></a>
-->

<a id="ref-event_delivery"></a>

<!-- English original
<a id="sec-46"></a>
-->

<a id="sec-46"></a>

<!-- English original
### Event Delivery
-->

### 事件投递

<!-- English original
We refer to end-user interactions as <em>events</em>. <a id="ref-idm140087954147856"></a>Every<a id="ref-idm140087954152304"></a> time a <a id="ref-idm140087954146912"></a>user listens to a song, clicks an ad, or follows a playlist, we record an event. Spotify captures and publishes hundreds of billions of events (of multiple types) to our servers daily. These events have many uses at Spotify, from A/B test analysis to showing play counts to powering personalized discovery playlists. Most importantly, we pay royalties to artists based on delivered events.<sup><a id="ref-ch13fn10-marker"></a>[6](#ref-ch13fn10)</sup> It’s imperative that we have a reliable means of event storage and delivery.
-->

我们将最终用户交互称为 <em>events</em>。<a id="ref-idm140087954147856"></a>每次<a id="ref-idm140087954152304"></a><a id="ref-idm140087954146912"></a>用户听一首歌、点击广告或跟随播放列表的时间，我们都会录制一个事件。Spotify 每天捕获数千亿事件（多种类型）并发布到我们的服务器。这些活动在 Spotify 有很多用途，从 A/B 测试分析到显示播放次数到支持个性化的发现播放列表。最重要的是，我们根据交付的活动向艺术家支付特许权使用费。<sup><a id="ref-ch13fn10-marker"></a>[6](#ref-ch13fn10)</sup> 我们必须拥有可靠的活动存储和交付方式。

<!-- English original
Before we can process event data, that data needs to be collected and delivered to persistent storage. We use an event delivery system to reliably collect and persist all published events. The event delivery system is one of the core pillars of our data infrastructure, as almost all of our data processing depends—either directly or indirectly—on the data it delivers.
-->

在我们处理事件数据之前，需要收集这些数据并将其交付到持久存储中。我们使用事件传递系统来可靠地收集和保存所有发布的事件。事件传递系统是我们数据基础设施的核心支柱之一，因为我们几乎所有的数据处理都依赖于它所传递的数据——直接或间接地——依赖于它所传递的数据。

<!-- English original
All delivered events are partitioned by type and publishing time. As shown in [Figure 13-5](#ref-delivered_hourly_buckets), events published during any given hour are grouped together and stored in a designated directory, called a <em>delivered hourly bucket</em>. These buckets are then grouped into event-type directories. This partitioning scheme simplifies data access control, ownership, retention, and consumption at Spotify.
-->

所有交付的事件都按类型和发布时间进行分区。如[图 13-5](#ref-delivered_hourly_buckets)所示，在任何给定时间内发布的事件被分组并存储在指定的目录中，称为<em>递送的每小时桶</em>。然后将这些存储桶分组到事件类型的目录中。此分区方案简化了 Spotify 的数据访问控制、所有权、保留和消耗。

<!-- English original
<a id="ref-delivered_hourly_buckets"></a>
-->

<a id="ref-delivered_hourly_buckets"></a>

<!-- English original
![Delivered hourly buckets](assets/tsrw_1305.png)
-->

![交付每小时桶](assets/tsrw_1305.png)

<!-- English original
<em>Figure 13-5. Delivered hourly buckets</em>
-->

<em>图 13-5　交付每小时桶</em>

<!-- English original
Hourly buckets are the only interface our data jobs have with the event delivery system. As a result, we measure performance and define SLOs for our event delivery system based on how well we deliver hourly buckets per event type.
-->

每小时存储桶是我们的数据作业与事件传递系统的唯一接口。因此，我们根据每个事件类型的每小时交付桶的效果来衡量性能并为事件传递系统定义 SLO。

<!-- English original
<a id="ref-event_delivery_system_design_and_architec"></a>
-->

<a id="ref-event_delivery_system_design_and_architec"></a>

<!-- English original
<a id="sec-47"></a>
-->

<a id="sec-47"></a>

<!-- English original
### Event Delivery System Design and Architecture
-->

### 事件投递系统的设计与架构

<!-- English original
Our hourly buckets reside on Google Cloud Storage (GCS).<a id="ref-idm140087954134288"></a><a id="ref-idm140087954141840"></a> Early in the design process, we decided to decouple data collection from data delivery within the system. To achieve this, we used a globally distributed persistent queue, Google Cloud [Pub/Sub](https://cloud.google.com/pubsub/), as an intermediate layer. Once decoupled, data collection and delivery act as independent failure domains, which limits the impact of any production issues and results in a more resilient system. [Figure 13-6](#ref-event_delivery_system_architecture) depicts the architecture of our event delivery system.
-->

我们的每小时存储桶位于 Google Cloud Storage (GCS).<a id="ref-idm140087954134288"></a><a id="ref-idm140087954141840"></a> 在设计过程的早期，我们决定将数据收集与系统内的数据交付分离。为此，我们使用了全局分布的持久队列 Google Cloud [pub/sub](https://cloud.google.com/pubsub/) 作为中间层。一旦解耦，数据收集和交付就作为独立的故障域，这限制了任何生产问题的影响，并导致了更具韧性的系统。[图 13-6](#ref-event_delivery_system_architecture) 描绘了我们的事件传递系统的架构。

<!-- English original
<a id="ref-event_delivery_system_architecture"></a>
-->

<a id="ref-event_delivery_system_architecture"></a>

<!-- English original
![Event delivery system architecture](assets/tsrw_1306.png)
-->

![事件传递系统架构](assets/tsrw_1306.png)

<!-- English original
<em>Figure 13-6. Event delivery system architecture</em>
-->

<em>图 13-6　事件传递系统架构</em>

<!-- English original
<a id="ref-data_collection"></a>
-->

<a id="ref-data_collection"></a>

<!-- English original
<a id="sec-48"></a>
-->

<a id="sec-48"></a>

<!-- English original
#### Data collection
-->

#### 数据采集

<!-- English original
Produced events<sup><a id="ref-ch13fn11-marker"></a>[7](#ref-ch13fn11)</sup> are grouped by event types. <a id="ref-idm140087954124960"></a>Each event type describes a user action in the Spotify application. For example, one event type could refer to a user subscribing to a playlist, while another event type could refer to a user starting playback of a song. To ensure that separate event types don’t impact each other, the system has full event type isolation. Individual events from different event types are published to their [allocated topics](http://bit.ly/2HcNruH) in Google Cloud Pub/Sub. Publishing is performed by our microservices, which run <a id="ref-idm140087954122464"></a>both in Spotify datacenters and on [Google Compute Engine (GCE)](http://bit.ly/2szT2Ga). In order to be delivered, each published event stream is handled by a dedicated instance of an ETL process.
-->

产生的事件<sup><a id="ref-ch13fn11-marker"></a>[7](#ref-ch13fn11)</sup>按事件类型分组。<a id="ref-idm140087954124960"></a>每个事件类型描述了 Spotify 应用程序中的用户操作。例如，一种事件类型可以指订阅播放列表的用户，而另一种事件类型可以指向开始播放歌曲的用户。为确保单独的事件类型不会相互影响，系统具有完全事件类型隔离。来自不同事件类型的单个事件被发布到它们的[分配的主题](http://bit.ly/2HcNruH)在 Google Cloud Pub/Sub 中。发布由我们运行的微服务执行<a id="ref-idm140087954122464"></a>在 Spotify 数据中心和上[Google 计算引擎（GCE）](http://bit.ly/2szT2Ga)。为了交付，每个发布的事件流由一个 ETL 进程的专用实例处理。

<!-- English original
<a id="ref-extract_transform_load"></a>
-->

<a id="ref-extract_transform_load"></a>

<!-- English original
<a id="sec-49"></a>
-->

<a id="sec-49"></a>

<!-- English original
#### Extract Transform Load
-->

#### 抽取、转换和加载

<!-- English original
The ETL process is responsible for delivering published events to <a id="ref-idm140087954118384"></a>the correct hourly buckets on GCS.<a id="ref-idm140087954117040"></a> The ETL process has three steps/components:
-->

ETL 流程负责将已发布的事件传递到 <a id="ref-idm140087954118384"></a>GCS 上的正确每小时存储分区。<a id="ref-idm140087954117040"></a> ETL 流程具有三个步骤/组件：

<!-- English original
1. A dedicated microservice consumes events from the event stream.
2. Another microservice assigns events to their hourly partitions.
3. A batch data job running on Dataproc deduplicates events from their hourly partitions and persists them to their final location on GCS.
-->

1. 专用的微服务会消耗事件流中的事件。
2. 另一个微服务将事件分配给其小时分区。
3. 在 Dataproc 上运行的批处理数据作业将事件从其每小时分区中重复删除，并将其持久化到 GCS 上的最终位置。

<!-- English original
Each ETL component has a single responsibility, which makes the components easier to develop, test, and operate.
-->

每个 ETL 组件都有一个责任，这使得组件更容易开发、测试和操作。

<!-- English original
<a id="ref-data_delivery"></a>
-->

<a id="ref-data_delivery"></a>

<!-- English original
<a id="sec-50"></a>
-->

<a id="sec-50"></a>

<!-- English original
#### Data delivery
-->

#### 数据投递

<!-- English original
Event type delivery is dynamically enabled or disabled directly by our customers (other engineering teams at Spotify). <a id="ref-idm140087954109504"></a>Delivery is controlled via simple configuration. In the configuration, customers define which event types should be delivered. As delivery of each event type is turned on or off, a microservice dynamically acquires and releases the Google GCE resources on which the ETL runs. The following code shows an example event type that a customer can enable/disable:
-->

事件类型交付由我们的客户（Spotify 的其他工程团队）动态启用或禁用。<a id="ref-idm140087954109504"></a>通过简单的配置控制交付。在配置中，客户定义应交付哪些事件类型。在打开或关闭每种事件类型的交付时，微服务会动态获取和释放 ETL 运行的 Google GCE 资源。以下代码显示了客户可以启用/禁用的示例事件类型：

<!-- English original
~~~
events:
    -CollectionUpdate
    -AddedToCollection
    -RemovedFromCollection
~~~
-->

~~~
events:
    -CollectionUpdate
    -AddedToCollection
    -RemovedFromCollection
~~~

<!-- English original
When a customer enables delivery of a new event type, we don’t know in advance what quantity of resources are required to guarantee the delivery. Consequently, manually determining necessary resources is very expensive. To achieve optimal resource utilization for delivery of different event types,<a id="ref-idm140087954100144"></a> we use GCE [Autoscaler](http://bit.ly/2kGlZN7).
-->

当客户启用新事件类型的交付时，我们不提前知道需要多少资源来保证交付。因此，手动确定必要的资源是非常昂贵的。为了实现不同事件类型的最佳资源利用率，<a id="ref-idm140087954100144"></a> 我们使用 GCE [AutoScaler](http://bit.ly/2kGlZN7)。

<!-- English original
<a id="ref-event_delivery_system_operation"></a>
-->

<a id="ref-event_delivery_system_operation"></a>

<!-- English original
<a id="sec-51"></a>
-->

<a id="sec-51"></a>

<!-- English original
### Event Delivery System Operation
-->

### 事件投递系统的运维

<!-- English original
Defining and <a id="ref-ix_dppipeevdelop"></a>communicating SLOs for our <a id="ref-idm140087954098336"></a>event delivery <a id="ref-ix_Spotcsevdel"></a>system helps in three ways:
-->

定义和 <a id="ref-ix_dppipeevdelop"></a> 为我们的 <a id="ref-idm140087954098336"></a> 事件传递 <a id="ref-ix_Spotcsevdel"></a> 系统提供以下三种方式的通信 SLO：

<!-- English original
**<dfn>Design and development</dfn>**
-->

**<dfn>设计和开发</dfn>**

<!-- English original
When developing our systems, having clear SLOs in place gives us goals to work toward. These goals help us make pragmatic design choices and optimize our systems for simplicity.
-->

在开发我们的系统时，制定明确的 SLO 为我们提供了努力的目标。这些目标帮助我们做出务实的设计选择并优化我们的系统以实现简单性。

<!-- English original
**<dfn>Identify performance issues</dfn>**
-->

**<dfn>识别性能问题</dfn>**

<!-- English original
Once our systems are deployed in production, SLOs help us to identify which parts of the system aren’t performing well and where we need to focus our efforts.
-->

一旦我们的系统部署在生产中，SLO 会帮助我们确定系统的哪些部分表现不佳以及我们需要将精力集中在哪里。

<!-- English original
**<dfn>Set customer expectations</dfn>**
-->

**<dfn>设定客户期望</dfn>**

<!-- English original
SLOs allow us to manage our customer expectations and avoid unnecessary support requests. When the limits of our system are clear to our customers, they are empowered to decide how to design, build, and operate their own systems that depend on our data.
-->

SLO 允许我们管理客户期望并避免不必要的支持请求。当我们的系统限制对我们的客户来说，他们有权决定如何设计、构建和操作他们自己的系统取决于我们的数据。

<!-- English original
We provide our customers with three SLO types for our event delivery system: timeliness, completeness, and skewness (discussed next). These SLOs are based on hourly data buckets provided by GCS. To be as objective as possible and to avoid bloating event delivery with features that have nothing to do with it, we measure all SLOs using independent external systems (e.g., Datamon, a data visualization tool explained in the next section).
-->

我们为客户提供三种 SLO 类型的活动交付系统：及时性、完整性和偏斜性（接下来讨论）。这些 SLO 基于 GCS 提供的每小时数据桶。为了尽可能客观并避免使用与之无关的功能的臃肿事件传递，我们使用独立的外部系统（例如，DataMon，下一节中解释的数据可视化工具）来测量所有 SLO。

<!-- English original
<a id="ref-timeliness"></a>
-->

<a id="ref-timeliness"></a>

<!-- English original
<a id="sec-52"></a>
-->

<a id="sec-52"></a>

<!-- English original
#### Timeliness
-->

#### 时效性

<!-- English original
Our timeliness SLO is defined as the <a id="ref-idm140087954088048"></a>maximum delay of delivering an hourly bucket of data. <a id="ref-idm140087954085808"></a>Delivery delay is calculated as the time difference between when the bucket was delivered and the earliest theoretical time the bucket could have been closed. [Figure 13-7](#ref-event_time_partitioning) provides an example of this delivery delay. The diagram shows the buckets for hours 12, 13, and 14. If the bucket for hour 13 was closed at 14:53, we would say the closing delay was 53 minutes.
-->

我们的时效性 SLO 被定义为交付每小时数据桶的 <a id="ref-idm140087954088048"></a> 的最大延迟。<a id="ref-idm140087954085808"></a> 送货延迟计算为桶交付时与桶可能关闭的最早理论时间之间的时间差。[图 13-7](#ref-event_time_partitioning) 提供了这种传递延迟的示例。该图显示了 12、13 和 14 小时的桶。如果 13 小时的桶在 14:53 关闭，我们会说关闭延迟为 53 分钟。

<!-- English original
<a id="ref-event_time_partitioning"></a>
-->

<a id="ref-event_time_partitioning"></a>

<!-- English original
![Event time partitioning](assets/tsrw_1307.png)
-->

![事件时间分区](assets/tsrw_1307.png)

<!-- English original
<em>Figure 13-7. Event time partitioning</em>
-->

<em>图 13-7　事件时间分区</em>

<!-- English original
Timeliness of data delivery is the metric we use to evaluate the performance of our data pipelines. To measure and visualize timeliness, we use a tool called Datamon, our internal data monitoring tool that was built around the notion of hourly buckets. [Figure 13-8](#ref-datamon_for_spotifyapostrophes_data_monit) shows a typical Datamon UI. Each green rectangle (in grayscale, the vast majority of the rectangles) represents an on-time hourly bucket. Gray rectangles (clustered here on the righthand side) indicate buckets that have not been delivered, while red rectangles (3 dark rectangles on the very top row) indicate buckets that weren’t delivered within the required SLO. Days when all hours were successfully delivered are shown as a single green rectangle.
-->

数据传递的及时性是我们用来评估数据流水线性能的指标。为了衡量和可视化及时性，我们使用了一个名为 Datamon 的工具，这是我们的内部数据监控工具，它围绕着小时桶的概念构建。[图 13-8](#ref-datamon_for_spotifyapostrophes_data_monit) 显示了一个典型的 Datamon UI。每个绿色矩形（在灰度中，绝大多数矩形）代表一个准时小时桶。灰色矩形（在右侧聚集在此处）表示未交付的桶，而红色矩形（最顶行中的 3 个深色矩形）表示未在所需 SLO 内交付的桶。成功交付所有时间的天数显示为单个绿色矩形。

<!-- English original
<a id="ref-datamon_for_spotifyapostrophes_data_monit"></a>
-->

<a id="ref-datamon_for_spotifyapostrophes_data_monit"></a>

<!-- English original
![Datamon for Spotify’s data monitoring system](assets/tsrw_1308.png)
-->

![Spotify 数据监控系统的 Datamon](assets/tsrw_1308.png)

<!-- English original
<em>Figure 13-8. Datamon for Spotify’s data monitoring system</em>
-->

<em>图 13-8　Spotify 数据监控系统的 Datamon</em>

<!-- English original
Downstream data jobs can’t start their processing until the hourly buckets on which they depend are delivered. Each data job periodically checks the delivery status of its dependencies before processing the data. Any delay in delivery affects the timeliness of downstream jobs. Our customers care deeply about having data delivered in a timely fashion. To help us prioritize delivery of events during an incident, our event delivery system’s timeliness SLO is split into three priority tiers: high, normal, and low. Our customers configure to the appropriate tier for their event type.
-->

在交付它们所依赖的每小时存储桶之前，下游数据作业无法开始处理。在处理数据之前，每个数据作业都会定期检查其依赖项的交付状态。任何延迟交付都会影响下游作业的及时性。我们的客户非常关心及时交付数据。为了帮助我们在事件中优先考虑事件的传递，我们的事件交付系统的及时性 SLO 分为三个优先级：高、正常和低。我们的客户为其事件类型配置适当的层。

<!-- English original
<a id="ref-skewness"></a>
-->

<a id="ref-skewness"></a>

<!-- English original
<a id="sec-53"></a>
-->

<a id="sec-53"></a>

<!-- English original
#### Skewness
-->

#### 数据倾斜

<!-- English original
We define our skewness SLO as the maximal percentage of <a id="ref-idm140087954077456"></a>data that can be misplaced on a daily basis.<a id="ref-idm140087954075472"></a> Skewness (and completeness) are concepts specific to our event delivery system and are not present in our other data pipelines. Defining an SLO for these concepts was a key requirement when we were designing our event delivery system, as it processes (among other event types) finance-bearing events. For all other events, best-effort delivery is good enough and we don’t expose a corresponding SLO. Whether or not an event is finance-bearing is determined by customer configuration.
-->

我们将我们的偏度 SLO 定义为 <a id="ref-idm140087954077456"></a> 数据的最大百分比，这些数据可能每天都错位。<a id="ref-idm140087954075472"></a> 偏度（和完整性）是特定于我们的事件传递系统的概念，不存在于我们的其他数据流水线中。当我们设计事件交付系统时，为这些概念定义 SLO 是一个关键要求，因为它会处理（以及其他事件类型）财务事件。对于所有其他事件，尽力而为，我们不会公开相应的 SLO。事件是否具有财务责任取决于客户配置。

<!-- English original
To determine when an hourly bucket should be delivered, our event delivery system uses heuristics. By definition, heuristics aren’t always completely correct. As a result, undelivered events from previously delivered buckets might be delivered to an incorrect future hourly bucket. This misplaced event is referred to as a <em>skew</em>. A skew can negatively impact jobs, since they might first underreport and then overreport values for some time periods. [Figure 13-9](#ref-delivery_of_skewed_data) shows an example of skewed data delivery.
-->

为了确定何时应交付每小时存储桶，我们的事件交付系统使用启发式方法。根据定义，启发式方法并不总是完全正确的。因此，先前交付的存储桶中未交付的事件可能会被交付到错误的未来小时存储桶中。这个错位的事件被称为 <em>skew</em>。偏斜会对工作产生负面影响，因为它们可能会在某些时间段内先少量报表，然后多报值。[图 13-9](#ref-delivery_of_skewed_data) 显示了一个歪斜数据传递的例子。

<!-- English original
<a id="ref-delivery_of_skewed_data"></a>
-->

<a id="ref-delivery_of_skewed_data"></a>

<!-- English original
![Delivery of skewed data](assets/tsrw_1309.png)
-->

![倾斜数据的传递](assets/tsrw_1309.png)

<!-- English original
<em>Figure 13-9. Delivery of skewed data</em>
-->

<em>图 13-9　倾斜数据的传递</em>

<!-- English original
<a id="ref-completeness"></a>
-->

<a id="ref-completeness"></a>

<!-- English original
<a id="sec-54"></a>
-->

<a id="sec-54"></a>

<!-- English original
#### Completeness
-->

#### 完整性

<!-- English original
Events can be lost in a distributed system in many ways—for example, a new release of our software may contain a bug, a cloud service may go down, or a developer might accidentally delete some persisted events.<a id="ref-idm140087954068496"></a> To ensure we are alerted about data loss, we measure completeness. We define completeness as the percentage of events that are delivered after they are successfully published to the system.
-->

事件可能会以多种方式在分布式系统中丢失——例如，我们的软件的新版本可能包含错误，云服务可能会故障，或者开发人员可能会意外删除一些持久性事件。<a id="ref-idm140087954068496"></a> 为确保我们收到有关数据丢失的告警，我们衡量完整性。我们将完整性定义为在成功发布到系统后传递的事件的百分比。

<!-- English original
We report on skewness and completeness daily. To measure these values, we use an internal auditing system that compares the counts for all published and delivered events. Any mismatch is reported, and we take appropriate action.
-->

我们每天报告偏度和完整性。为了衡量这些值，我们使用一个内部审计系统来比较所有已发布和交付的事件的计数。报告任何不匹配，我们采取适当的行动。

<!-- English original
In order to have timeliness, skewness, and completeness SLO guarantees, we assign events to our hourly buckets at the time they were received at our servers, not when they were produced on the clients. If our users are in offline mode, produced events can be buffered for up to 30 days on the clients before being published. Additionally, users can modify the system time on their device, which can result in inaccurately timestamped events. For these reasons, we use the timestamp from Spotify servers.
-->

为了获得及时性、偏斜度和完整性 SLO 的保证，我们将事件分配给我们的每小时存储桶，而不是在客户端生成事件时。如果我们的用户处于离线模式，在发布之前，可以在客户端上缓冲最多 30 天的生成事件。此外，用户可以修改其设备上的系统时间，这可能导致不准确的时间戳事件。由于这些原因，我们使用 Spotify 服务器的时间戳。

<!-- English original
We don’t provide any SLOs regarding the data quality or accuracy of events delivered via our event delivery system. We observed that in a majority of cases, quality depends on the content of each event, which is populated by the business logic of our customers. To allow our system to scale with the number of customers, we keep it focused exclusively on delivering data. In this regard, we use the analogy that event delivery should behave like a postal service: your mail should be delivered on time, intact, and unopened. We leave the responsibility of providing quality SLOs to our internal teams that own the business logic and therefore understand the contents of the data.<a id="ref-idm140087954067488"></a><a id="ref-idm140087954070032"></a>
-->

我们不提供任何关于通过我们的活动交付系统交付的事件的数据质量或准确性的 SLO。我们观察到，在大多数情况下，质量取决于每个事件的内容，这些内容由我们客户的业务逻辑填充。为了使我们的系统能够与客户数量扩展，我们将专注于提供数据。在这方面，我们使用事件传递应该表现得像邮政服务这样的类比：你的邮件应按时、完整和未打开的方式发送。我们将提供高质量 SLO 的责任留给拥有业务逻辑的内部团队，从而了解数据的内容。<a id="ref-idm140087954067488"></a><a id="ref-idm140087954070032"></a>

<!-- English original
<a id="ref-customer_integration_and_support"></a>
-->

<a id="ref-customer_integration_and_support"></a>

<!-- English original
<a id="sec-55"></a>
-->

<a id="sec-55"></a>

<!-- English original
### Customer Integration and Support
-->

### 客户接入与支持

<!-- English original
Many Spotify teams interact with the event delivery system daily.<a id="ref-ix_Spotcscus"></a><a id="ref-ix_dppipecsSPcus"></a> To encourage adoption and decrease the learning curve, we took the following steps to simplify user interaction with the event delivery system:
-->

许多 Spotify 团队每天都与活动交付系统进行交互。<a id="ref-ix_Spotcscus"></a><a id="ref-ix_dppipecsSPcus"></a> 为了鼓励采用并减少学习曲线，我们采取了以下步骤简化用户与事件交付系统的交互：

<!-- English original
**Event delivery as a fully managed service**
-->

**作为完全托管服务的事件交付**

<!-- English original
We wanted to avoid exposing the complexity of the system to our customers, allowing them to focus on the specific problems they’re trying to solve. We strived to hide any system complexities behind a well-defined and easy-to-understand API.
-->

我们希望避免将系统的复杂性暴露给我们的客户，让他们专注于他们试图解决的具体问题。我们努力将任何系统复杂性隐藏在一个定义明确且易于理解的 API 后面。

<!-- English original
**Limited functionality**
-->

**功能有限**

<!-- English original
To keep our APIs simple, we support only a limited set of functionalities. Events can be published only in a specific in-house format, and can be delivered only to hourly buckets with a single serialization format. These simple APIs cover the majority of our use cases.
-->

为了使我们的 API 简单，我们只支持一组有限的功能。事件只能以特定的内部格式发布，并且只能以单一序列化格式交付给每小时存储桶。这些简单的 API 涵盖了我们的大多数用例。

<!-- English original
**Delivery of each event needs to be explicitly enabled**
-->

**每个事件的传递都需要明确启用**

<!-- English original
When a customer enables delivery of an event, they define whether the event is financial-bearing and its associated timeliness requirements. Furthermore, event ownership needs to be explicitly defined as part of the enabling process. We strongly believe that holding our internal teams accountable for events they produce results in higher data quality. Explicit ownership of the events also gives us a clear channel of communication during incidents.
-->

当客户启用事件的交付时，他们定义事件是否具有财务价值及其相关的及时性要求。此外，事件所有权需要明确定义为支持过程的一部分。我们坚信，让我们的内部团队对其产生的事件负责，从而提高数据质量。事件的明确所有权也为我们提供了清晰的沟通渠道。

<!-- English original
<a id="ref-documentation"></a>
-->

<a id="ref-documentation"></a>

<!-- English original
<a id="sec-56"></a>
-->

<a id="sec-56"></a>

<!-- English original
#### Documentation
-->

#### 文档

<!-- English original
No matter how simple interacting with the system is, good documentation is required to provide a good customer experience. <a id="ref-idm140087954039952"></a><a id="ref-idm140087954041200"></a>Subpar and stale documentation is a common problem in fast-paced companies like Spotify. To address this, we treat our documentation like any other software product: all support requests that come to our team are treated either as issues with our documentation or as issues in the actual product. Most support requests are related to the system’s public APIs. Some examples of questions we try to answer when writing our documentation include:
-->

无论与系统交互多么简单，都需要良好的文档才能提供良好的客户体验。<a id="ref-idm140087954039952"></a><a id="ref-idm140087954041200"></a>Subpar 和陈旧的文档是 Spotify 等快节奏公司的常见问题。为了解决这个问题，我们将我们的文档视为任何其他软件产品：所有到达我们团队的支持请求都被视为我们文档的问题或实际产品中的问题。大多数支持请求都与系统的公共 API 相关。我们在编写文档时尝试回答的一些问题示例包括：

<!-- English original
- How is the delivery of an event type enabled?
- Where is the data delivered?
- How is the data partitioned?
- What are our SLOs?
- What kind of support should our customers expect during incidents?
-->

- 如何启用事件类型的传递？
- 数据在哪里交付？
- 数据是如何分区的？
- 我们的 SLO 是什么？
- 我们的客户应该在事件中获得什么样的支持？

<!-- English original
Our goal is to minimize the amount of support requests we receive as our customer base grows.
-->

我们的目标是在客户群增长时尽量减少我们收到的支持请求的数量。

<!-- English original
<a id="ref-system_monitoring"></a>
-->

<a id="ref-system_monitoring"></a>

<!-- English original
<a id="sec-57"></a>
-->

<a id="sec-57"></a>

<!-- English original
#### System monitoring
-->

#### 系统监控

<!-- English original
Monitoring our SLOs provides high-level insights into the general health of the system.<a id="ref-idm140087954029808"></a><a id="ref-idm140087954030096"></a> Our reliable catch-all monitoring solution ensures we always get alerted when something goes wrong. The main problem with using an SLO violation as criteria for monitoring is that we get alerted <em>after</em> our customers have been affected. To avoid this, we need sufficient operational monitoring of our system to resolve or mitigate issues before an SLO is broken.
-->

监控 SLO 有助于从整体上了解系统的健康状况。<a id="ref-idm140087954029808"></a><a id="ref-idm140087954030096"></a>这套可靠的兜底监控机制能确保系统一出问题，我们就会收到告警。用 SLO 违约作为告警条件的主要问题在于，客户受到影响<em>之后</em>，我们才会收到告警。为此，我们还需要充分监控系统的运行情况，以便在违反 SLO 之前解决问题或及时止血。

<!-- English original
We monitor the various components of our system separately, starting with basic system metrics, then building to more complex ones. For example, we monitor CPU usage as a signal for instance health. CPU usage is not always the most critical resource, but it works well as a basic signal.
-->

我们分别监控系统的各个组件，从基本系统指标开始，然后构建更复杂的系统。例如，我们监控 CPU 使用率作为实例运行状况的信号。CPU 使用率并不总是最关键的资源，但它可以作为基本信号。

<!-- English original
Sometimes system monitoring is insufficient when we’re trying to understand and fix production issues. To supplement our monitoring data, we also maintain application logs. These logs contain important information related to the operation and health of the component they describe. We take great care to ensure we gather only the correct amount of logging data, as it’s easy for irrelevant logs to drown useful ones. For example, a bad logging implementation might log all the incoming requests for a high-volume component that deals with incoming requests. Assuming that most of the requests are similar, logging every request doesn’t add much value. Additionally, when too many requests are logged, it becomes difficult to find other log entries, disk fills up faster, and the overall performance of our service starts to degrade. A better approach is to either rate-limit the amount of logged requests, or to log only interesting requests (like the ones that result in unhandled exceptions).
-->

有时，当我们试图了解和解决生产问题时，系统监控是不够的。为了补充我们的监控数据，我们还维护应用程序日志。这些日志包含与它们所描述的组件的操作和运行状况相关的重要信息。我们非常小心地确保我们只收集正确数量的日志数据，因为不相关的日志很容易淹没有用的日志。例如，一个错误的日志实现可能会记录处理传入请求的大容量组件的所有传入请求。假设大多数请求是相似的，记录每个请求不会增加太多价值。此外，当记录过多请求时，很难找到其他日志条目，磁盘填充速度更快，我们服务的整体性能开始下降。更好的方法是对记录的请求量进行速率限制，或者仅记录有趣的请求（例如导致未处理异常的请求）。

<!-- English original
Debugging components in production by reading through application logs is challenging, and should be a last resort.
-->

通过阅读应用程序日志在生产中调试组件是具有挑战性的，应该是最后的手段。

<!-- English original
<a id="ref-capacity_planning"></a>
-->

<a id="ref-capacity_planning"></a>

<!-- English original
<a id="sec-58"></a>
-->

<a id="sec-58"></a>

<!-- English original
#### Capacity planning
-->

#### 容量规划

<!-- English original
Reliable round-the-clock operation of the event delivery system requires the correct amount of allocated resources, especially<a id="ref-idm140087954021424"></a> since the components<a id="ref-idm140087954022800"></a> are deployed into a single GCP project and they share a common quota pool. We use capacity planning to determine how many resources each system component needs.
-->

事件传递系统的可靠全天候运行需要正确的分配资源量，特别是<a id="ref-idm140087954021424"></a>，因为组件<a id="ref-idm140087954022800"></a>部署到单个 GCP 项目中并且它们共享一个共同的配额池。我们使用容量规划来确定每个系统组件需要多少资源。

<!-- English original
For the majority of our system components, capacity planning is based on CPU usage. We provision each component to have 50% of CPU usage during peak hours. This provision acts as a safety margin that allows our system to handle unexpected bursts of traffic. When Spotify ran its own datacenters, we provided each component with static resources. This led to a waste of resources during off-peak hours and an inability to handle large bursts in traffic.<a id="ref-idm140087954017248"></a><a id="ref-idm140087954018976"></a> To improve resource utilization, we use GCE Autoscaler for some of our stateless components.
-->

对于我们的大多数系统组件，容量规划基于 CPU 使用率。我们将每个组件配置为在高峰时段占 CPU 使用率的 50%。该规定充当安全裕度，允许我们的系统处理意外的流量爆发。当 Spotify 运行自己的数据中心时，我们为每个组件提供了静态资源。这导致在非高峰时段浪费资源，无法处理流量中的大爆发。<a id="ref-idm140087954017248"></a><a id="ref-idm140087954018976"></a> 为了提高资源利用率，我们将 GCE AutoScaler 用于我们的一些无状态组件。

<!-- English original
We had some growing pains in the early days of implementing Autoscaler; under certain conditions, Autoscaler can cause failures. For example, we use CPU usage as a metric to perform autoscaling. Autoscaler itself depends on a strong correlation between CPU usage and the amount of work performed by each component instance. If the relationship is broken—either through the addition of CPU-hungry daemons to each component instance or due to component instances extensively burning CPU without doing any work—Autoscaler will start far too many instances.
-->

在实施 AutoScaler 的早期，我们遇到了一些成长问题。在某些情况下，自动扩缩容器可能会导致故障。例如，我们使用 CPU 使用率作为一个度量来执行自动扩缩容。AutoScaler 本身依赖于 CPU 使用率与每个组件实例执行的工作量之间的强相关性。如果关系被破坏——要么通过向每个组件实例添加 CPU 的守护程序，要么由于组件实例在不做任何工作的情况下广泛烧毁 CPU，AutoScaler 将启动太多的实例。

<!-- English original
When Autoscaler is presented with constantly increasing CPU usage that has no correlation with the amount of work performed, it will scale indefinitely until it uses all of the resources it can find. To prevent Autoscaler from using up all of our quota, we implemented some workarounds:
-->

当 AutoScaler 出现不断增加的 CPU 使用率时，与所执行的工作量无关，它将无限地扩展，直到它使用它可以找到的所有资源。为了防止 AutoScaler 用完我们所有的配额，我们实现了一些解决方法：

<!-- English original
- We limit the maximum number of instances Autoscaler can use.
- We heavily restrict the CPU usage of all daemons running on an instance.
- We aggressively throttle a component’s CPU usage as soon as we detect that no useful work is being done.
-->

- 我们限制了 AutoScaler 可以使用的最大实例数。
- 我们严格限制在实例上运行的所有守护程序的 CPU 使用率。
- 一旦我们发现没有任何有用的工作正在完成，我们就会积极地限制组件的 CPU 使用率。

<!-- English original
Even when using Autoscaler, we need to conduct capacity planning. We need to ensure that we have enough quota, and that the maximum number of instances Autoscaler can use is set high enough to serve traffic during peaks, but low enough to limit the impact of “runaway” autoscaling.
-->

即使在使用 AutoScaler 时，我们也需要进行容量规划。我们需要确保我们有足够的配额，并且 AutoScaler 可以使用的最大实例数量设置得足够高，以在高峰期间为流量提供服务，但又低到足以限制“失控”自动扩缩容的影响。

<!-- English original
<a id="ref-development_process"></a>
-->

<a id="ref-development_process"></a>

<!-- English original
<a id="sec-59"></a>
-->

<a id="sec-59"></a>

<!-- English original
#### Development process
-->

#### 开发流程

<!-- English original
To ship new features and improvements swiftly, we developed the event delivery system (shown in [Figure 13-10](#ref-development_process-id00071)) following the [continuous integration](http://bit.ly/2J9F19p) and [continuous delivery](http://bit.ly/2snAaey) (CI/CD) process.<a id="ref-idm140087954006912"></a><a id="ref-idm140087954002912"></a> According to this process, valid, proven, or reviewed system changes are deployed as soon as they’re made. Having sufficient test coverage is a prerequisite for each change to be successfully deployed without negatively impacting our SLOs.
-->

为了迅速发布新的功能和改进，我们开发了事件交付系统（如图所示[图 13-10](#ref-development_process-id00071)) 跟随[持续集成](http://bit.ly/2J9F19p)和[持续交付](http://bit.ly/2snAaey)(CI/CD) 过程。<a id="ref-idm140087954006912"></a><a id="ref-idm140087954002912"></a>根据此过程，一旦进行有效、经过验证或审查的系统更改，就会立即部署。有足够的测试覆盖率是成功部署每个更改的先决条件，而不会对我们的 SLO 产生负面影响。

<!-- English original
We write tests following a [“testing pyramid” philosophy](http://bit.ly/2kEMSRM). This <a id="ref-idm140087954000592"></a>means that for each of our components, we have plenty of unit tests that focus on components’ inner workings—in addition to a smaller number of integration tests that focus on components’ public API. At the highest level of the testing pyramid, we have a system-wide, end-to-end test. In this end-to-end test, all components are treated as black boxes so the system in the test environment resembles the one in production as much as possible.
-->

我们按照[“测试金字塔”哲学](http://bit.ly/2kEMSRM)编写测试。这 <a id="ref-idm140087954000592"></a> 意味着对于我们的每个组件，我们都有大量的单元测试，这些单元测试侧重于组件的内部工作——此外，除了少量关注组件公共 API 的集成测试。在测试金字塔的最高级别，我们有一个系统范围的端到端测试。在这个端到端测试中，所有组件都被视为黑盒，因此测试环境中的系统尽可能地与生产中的系统相似。

<!-- English original
After initial development, every change goes through a peer review. As a part of the review process, all tests are executed on a shared CI/CD server, and the results are presented to the developers. Changes can be merged only after the reviewers approve the change and all the tests have successfully passed. As soon as the change is merged, the deployment process is triggered.
-->

在初步开发之后，每一次变化都会经过同行评审。作为审核过程的一部分，所有测试都在共享的 CI/CD 服务器上执行，并将结果呈现给开发人员。只有在审阅者批准更改且所有测试均已成功通过后，才能合并更改。一旦合并更改，就会触发部署过程。

<!-- English original
The event delivery system is a critical component in Spotify’s infrastructure. If it stopped delivering data, all data processing in Spotify would stall. For this reason, we decided to take a more conservative approach to deployments and deploy each change in stages. We require a manual approval before a deployment can move from one stage to another.
-->

事件传递系统是 Spotify 基础设施中的关键组成部分。如果它停止传递数据，Spotify 中的所有数据处理都会停滞不前。出于这个原因，我们决定采用更保守的部署方法，分阶段部署每个更改。在部署可以从一个阶段转移到另一个阶段之前，我们需要手动批准。

<!-- English original
<a id="ref-development_process-id00071"></a>
-->

<a id="ref-development_process-id00071"></a>

<!-- English original
![Development process](assets/tsrw_1310.png)
-->

![开发流程](assets/tsrw_1310.png)

<!-- English original
<em>Figure 13-10. Development process</em>
-->

<em>图 13-10　开发过程</em>

<!-- English original
During the first deployment stage, the change is deployed to the staging environment. This low-risk staging system doesn’t handle production traffic. For testing purposes, a representative fraction of production traffic is mirrored in the staging system, which is a replica of the system running in production. At the second deployment stage, the change is deployed to a small subset of production instances, or canaries. We perform a full production deployment only after we ensure that everything went well, both in staging and canaries (see [Chapter 16](16-canarying-releases.md#ref-canarying_releases)).
-->

在第一个部署阶段，将更改部署到暂存环境。这个低风险的暂存系统无法处理生产流量。出于测试目的，生产流量的代表性部分在分级系统中被镜像，该系统是生产中运行的系统的副本。在第二个部署阶段，将更改部署到一小部分生产实例或金丝雀。只有在我们确保在分期和金丝雀中一切顺利之后，我们才执行全面的生产部署（参见 [第 16](16-canarying-releases.md#ref-canarying_releases) 章）。

<!-- English original
<a id="ref-incident_handling"></a>
-->

<a id="ref-incident_handling"></a>

<!-- English original
<a id="sec-60"></a>
-->

<a id="sec-60"></a>

<!-- English original
#### Incident handling
-->

#### 事件处理

<!-- English original
When dealing with an incident, our first priority is to mitigate the damage and return the system to a stable previous state.<a id="ref-idm140087953989088"></a><a id="ref-idm140087953992240"></a> To avoid making the situation worse, we refrain from deploying any major changes to our components during an incident. The exception to this rule is if we conclude that the incident was caused by recently deployed new code. In such cases, we immediately roll the system back to a previous working version.
-->

处理事件时，我们的首要任务是止血，让系统恢复到先前的稳定状态。<a id="ref-idm140087953989088"></a><a id="ref-idm140087953992240"></a>为了避免情况恶化，我们在事件处理期间不对组件部署重大变更。唯一的例外是确认事件由最近部署的新代码引起，此时我们会立即把系统回滚到之前正常运行的版本。

<!-- English original
Today, the most common operational failures we encounter are caused either by a system malfunction (e.g., we introduce a software bug or a performance regression) or a failure with an external service on which we depend (e.g., an update to a service API isn’t backward-compatible or a service breaks its SLO). We use many battle-tested Google Cloud and internal Spotify services, like Cloud Pub/Sub and [Helios](https://github.com/spotify/helios), to speed up development of our system and to reduce our operational load. In the event of an incident caused by an external service, we have a dedicated on-call team<sup><a id="ref-ch13fn12-marker"></a>[8](#ref-ch13fn12)</sup> who provides support. One drawback of using external services is that we can’t do much to mitigate the problem ourselves. Furthemore, communicating the issue to a third party takes valuable time during an incident. Nevertheless, we believe that the ability to delegate responsibility is worth the occasional feeling of powerlessness.
-->

今天，我们遇到的最常见的操作故障是由系统故障（例如，我们引入软件错误或性能回归）或我们所依赖的外部服务的故障（例如，服务 API 的更新不向后兼容或服务中断所引起的） 它的 SLO）。我们使用许多经过战斗测试的 Google Cloud 和内部 Spotify 服务，如 Cloud Pub/Sub 和 [Helios](https://github.com/spotify/helios)，以加快我们系统的开发并减少我们的运营负荷。如果发生外部服务事件，我们有一个专门的值班团队<sup><a id="ref-ch13fn12-marker"></a>[8](#ref-ch13fn12)</sup> 提供支持。使用外部服务的一个缺点是，我们自己无力缓解问题。此外，在事件中将问题传达给第三方需要宝贵的时间。尽管如此，我们认为委派责任的能力值得偶尔感到无能为力。

<!-- English original
Unexpected system behavior under heavy load is another common source of operational failure. Testing services under exact production conditions is impossible, so it’s hard to predict all of the edge cases that can happen. It can also be difficult to emulate the load our components face in production. Heavy load in combination with unforeseen edge cases can lead to interesting failure scenarios, such as the Autoscaler example described earlier in [“Capacity planning”](#ref-capacity_planning).
-->

重负荷下的意外系统行为是操作故障的另一个常见来源。在确切的生产条件下测试服务是不可能的，因此很难预测所有可能发生的边缘情况。也很难模拟我们的组件在生产中面临的负载。重负荷与不可预见的边缘情况相结合可能会导致有趣的故障场景，例如前面 [“容量规划”](#ref-capacity_planning) 中描述的自动扩缩容器示例。

<!-- English original
Operational system failures can cause our SLOs to break. If our data freshness SLO is broken, no customer action is expected; customers must simply wait for their data to arrive. However, if our skewness or completeness SLOs are breached, we might need to involve customers, as data quality is compromised. When we detect either completeness or skewness issues, the impacted events require reprocessing to be delivered correctly:
-->

操作系统故障可能导致我们的 SLO 中断。如果我们的数据新鲜度 SLO 被破坏，则不会出现客户的操作；客户只需等待他们的数据到达。但是，如果我们的偏斜度或完整性 SLO 被破坏，我们可能需要让客户参与进来，因为数据质量受到损害。当我们检测到完整性或偏斜问题时，受影响的事件需要正确传递重新处理：

<!-- English original
- To deal with incompleteness, events need to be redelivered from the last checkpoint known to be good.
- To deal with excessive skewness, already delivered events are reshuffled and assigned to their correct hourly buckets.
-->

- 为了处理不完整性，需要从已知良好的最后一个检查点重新交付事件。
- 为了处理过度偏斜，已经交付的事件被重新调整并分配给他们正确的每小时桶。

<!-- English original
Both redelivery and reshuffling of events are done manually. After the delivered events are modified, we strongly advise our customers to reprocess them to produce data of sufficient quality. <a id="ref-idm140087953977136"></a><a id="ref-idm140087953994640"></a>
-->

事件的重新交付和重组都是手动完成的。修改交付的事件后，我们强烈建议我们的客户重新处理它们以产生足够质量的数据。 <a id="ref-idm140087953977136"></a><a id="ref-idm140087953994640"></a>

<!-- English original
<a id="ref-summary-id00072"></a>
-->

<a id="ref-summary-id00072"></a>

<!-- English original
<a id="sec-61"></a>
-->

<a id="sec-61"></a>

<!-- English original
### Summary
-->

### 小结

<!-- English original
Spotify’s event delivery system has evolved over the years. Because previous iterations were far less reliable, our engineers were paged every few nights. We spent the majority of our development sprints on incident remediations and postmortems. When designing the current incarnation, we focused on building a modularized system that does one core thing well: deliver events. Additionally, we wanted to provide event delivery as a product to the rest of Spotify. To achieve this, we needed to define and meet SLOs so that we could set clear expectations for our customers.
-->

Spotify 的活动交付系统多年来不断发展。因为以前的迭代不太可靠，我们的工程师每隔几个晚上就会进行一次呼叫。我们的大部分开发冲刺都花在了事件补救和事后复盘上。在设计当前的化身时，我们专注于构建一个模块化系统，可以很好地完成一项核心工作：交付事件。此外，我们希望将活动交付作为产品交付给 Spotify。为了实现这一目标，我们需要定义和满足 SLO，以便为客户设定明确的期望。

<!-- English original
We employ a range of strategies to keep the service up and running—from well-documented on-call procedures to using well-proven external services (such as Google Cloud Pub/Sub). Furthermore, a single team is responsible for the development and operation of the system throughout its entire lifecycle. This development structure allows us to use the team experience we gain from maintaining the system to continually improve it.
-->

我们采用一系列策略来保持服务的正常运行——从记录良好的值班程序到使用经过验证的外部服务（例如 Google Cloud Pub/Sub）。此外，一个团队负责整个系统的整个生命周期的开发和运行。这种开发结构使我们能够利用我们从维护系统中获得的团队经验来不断改进它。

<!-- English original
As a result of these efforts, we now have a reliable system that allows us to focus our time on meeting more ambitious completeness, skewness, and timeliness SLOs. This results in better usability and a better overall customer experience.<a id="ref-idm140087953969808"></a><a id="ref-idm140087953963264"></a>
-->

由于这些努力，我们现在有了一个可靠的系统，使我们能够专注于满足更雄心勃勃的完整性、偏斜和及时性 SLO。这导致更好的可用性和更好的整体客户体验。<a id="ref-idm140087953969808"></a><a id="ref-idm140087953963264"></a>

<!-- English original
<a id="ref-conclusion-id00073"></a>
-->

<a id="ref-conclusion-id00073"></a>

<!-- English original
<a id="sec-62"></a>
-->

<a id="sec-62"></a>

<!-- English original
## Conclusion
-->

## 结语

<!-- English original
Applying SRE best practices to pipelines can help you make smart design choices and develop automation tools so that pipelines are easy to operate, scale more effectively, and are more reliable. Spotify’s event delivery system is an example of a pipeline built and operated with core SRE principles in mind, using a variety of technologies—from in-house, Google Cloud, and third parties—chosen to meet the customer’s need for timely data processing. Without proper care for operational best practices, pipelines may be more prone to failure and require a lot of manual work, especially during periods of growth, migrations, feature launches, or cleanup after outages. As with any complex system design, it is important to know your requirements and the SLOs you have chosen to keep, assess the available technology, and document the design and how to perform common tasks.<a id="ref-idm140087953968624"></a>
-->

将 SRE 最佳实践应用于流水线可以帮助你做出明智的设计选择和开发自动化工具，以便流水线易于操作、更有效地扩展和更可靠。Spotify 的活动交付系统是一个以核心 SRE 原则构建和运营的流水线的示例，它使用了多种技术（来自内部、Google 云和第三方），以满足客户对及时数据处理的需求。如果没有适当的操作最佳实践，流水线可能更容易发生故障，并且需要大量的人工工作，尤其是在中断后的增长、迁移、功能启动或清理期间。与任何复杂的系统设计一样，了解你的要求和你选择的 SLO 以保留、评估可用技术并记录设计以及如何执行常见任务非常重要。<a id="ref-idm140087953968624"></a>

<!-- English original
## Notes
-->

## 注释

<!-- English original
<a id="ref-ch13fn1"></a><sup>[1](#ref-ch13fn1-marker)</sup> See Umeshwar Dayal et al., “Data Integration Flows for Business Intelligence,” in <em>Proceedings of the 12th International Conference on Extending Database Technology: Advances in Database Technology</em> (New York: ACM, 2000), 1–11.
-->

<a id="ref-ch13fn1"></a><sup>[1](#ref-ch13fn1-marker)</sup> 参见 Umeshwar Dayal 等人，“商业智能的数据集成流程”，<em>第十二届扩展数据库技术国际会议论文集：数据库技术的进展</em>（纽约：ACM，2000），1-11。

<!-- English original
<a id="ref-ch13fn2"></a><sup>[2](#ref-ch13fn2-marker)</sup> For more details about factoring dependencies into your service’s reliability, see Ben Treynor et al., “The Calculus of Service Availability,” <em>ACM Queue</em> 15, no. 2 (2017), [<em>https://queue.acm.org/detail.cfm?id=3096459</em>](https://queue.acm.org/detail.cfm?id=3096459).
-->

<a id="ref-ch13fn2"></a><sup>[2](#ref-ch13fn2-marker)</sup> 有关将依赖关系分解为服务可靠性的更多详细信息，请参阅 Ben Treynor 等人，“服务可用性的微积分”，<em>ACM Queue</em> 15，第 3 期。2 (2017), [<em>https://queue.acm.org/detail.cfm?id=3096459</em>](https://queue.acm.org/detail.cfm?id=3096459)。

<!-- English original
<a id="ref-ch13fn3"></a><sup>[3](#ref-ch13fn3-marker)</sup> [Cloud Dataproc](https://cloud.google.com/dataproc/) is a fully managed cloud service for running Apache Spark and Apache Hadoop clusters.
-->

<a id="ref-ch13fn3"></a><sup>[3](#ref-ch13fn3-marker)</sup> [Cloud DataProc](https://cloud.google.com/dataproc/) 是一个完全托管的云服务，用于运行 Apache Spark 和 Apache Hadoop 集群。

<!-- English original
<a id="ref-ch13fn4"></a><sup>[4](#ref-ch13fn4-marker)</sup> [Cloud Dataflow](https://cloud.google.com/dataflow/) is a fully managed cloud service for transforming data in stream and batch modes, with equal reliability and expressiveness.
-->

<a id="ref-ch13fn4"></a><sup>[4](#ref-ch13fn4-marker)</sup> [Cloud Dataflow](https://cloud.google.com/dataflow/) 是一种完全托管的云服务，用于在流和批处理模式下转换数据，具有相同的可靠性和表现力。

<!-- English original
<a id="ref-ch13fn5"></a><sup>[5](#ref-ch13fn5-marker)</sup> [Regional endpoints](https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) control workers, and store and handle metadata for a Cloud Dataflow job.
-->

<a id="ref-ch13fn5"></a><sup>[5](#ref-ch13fn5-marker)</sup> [区域端点](https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) 控制工作人员，并存储和处理云数据流作业的元数据。

<!-- English original
<a id="ref-ch13fn10"></a><sup>[6](#ref-ch13fn10-marker)</sup> Delivered events are events that have been delivered to persistent storage and are exposed in such a way that they can be consumed by customers of the event delivery system (e.g., data jobs).
-->

<a id="ref-ch13fn10"></a><sup>[6](#ref-ch13fn10-marker)</sup> 交付的事件是已传递到持久存储器的事件，并且以这样的方式被事件传递系统的客户（例如，数据作业）使用。

<!-- English original
<a id="ref-ch13fn11"></a><sup>[7](#ref-ch13fn11-marker)</sup> Produced events are both the events that have been delivered and the events that are currently flowing through the event delivery system.
-->

<a id="ref-ch13fn11"></a><sup>[7](#ref-ch13fn11-marker)</sup> 生成的事件既是已交付的事件，也是当前流经事件传递系统的事件。

<!-- English original
<a id="ref-ch13fn12"></a><sup>[8](#ref-ch13fn12-marker)</sup> The external service provider guarantees SLAs and has its own on-call team to ensure the product is meeting these SLAs.
-->

<a id="ref-ch13fn12"></a><sup>[8](#ref-ch13fn12-marker)</sup> 外部服务提供商保证 SLA 并拥有自己的值班团队，以确保产品满足这些 SLA。
