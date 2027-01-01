# 《站点可靠性工程》第二版英中术语表

本表整理翻译时识别的技术术语、缩写、方法名称和产品专名。中文列采用翻译词表或经校订的标题用语，可用于统一正文、目录及图表说明。缩写首次出现时可写作“中文术语（缩写）”。

## SRE 与服务等级

| 英文原文 | 缩写 | 简体中文 |
| --- | --- | --- |
| Site Reliability Engineering | SRE | 站点可靠性工程 |
| Site Reliability Engineer | SRE | 站点可靠性工程师 |
| SRE team | SRE | SRE 团队 |
| service reliability | | 服务可靠性 |
| service level objective | SLO | 服务等级目标 |
| service level indicator | SLI | 服务等级指标 |
| service level agreement | SLA | 服务等级协议 |
| error budget | | 错误预算 |
| burn rate | | 错误预算消耗速率 |
| critical user journey | CUJ | 关键用户路径 |
| implicit SLO | | 隐式 SLO |
| per-customer SLO | | 每个客户的 SLO |
| client-side SLO | | 客户侧 SLO |
| SRE engagement model | | SRE 协作模式 |
| Production Readiness Review | PRR | 生产就绪评审 |
| You-Build-It-You-Run-It | YBIYRI | 谁构建，谁运行 |
| DevOps | | DevOps |
| DevOps Research and Assessment | DORA | DevOps 研究与评估 |
| sociotechnical | | 社会技术 |
| stakeholder | | 利益相关方 |
| psychological safety | | 心理安全感 |
| Westrum’s typology of organizational culture | | Westrum 的组织文化分类 |

SRE 的含义随上下文变化。指学科时用“站点可靠性工程”，指个人时用“站点可靠性工程师”，指团队时用“SRE 团队”。

## 监控、事件与安全工程

| 英文原文 | 缩写 | 简体中文 |
| --- | --- | --- |
| observability | | 可观测性 |
| monitoring | | 监控 |
| telemetry | | 遥测 |
| high-availability telemetry | | 高可用性遥测 |
| analytics telemetry | | 分析型遥测 |
| distributed tracing | | 分布式追踪 |
| alert / alerting | | 告警 |
| time series | | 时间序列 |
| latency | | 延迟 |
| cardinality | | 基数 |
| incident management | | 事件管理 |
| incident response | | 事件响应 |
| incident commander | | 事件指挥官 |
| incident response team | IRT | 事件响应团队 |
| on-call | | 值班 |
| on-call rotation | | 轮值 |
| outage | | 服务中断 |
| downtime | | 停机时间 |
| mitigation | | 止血措施（名词），止血（动作） |
| mitigate | | 止血 |
| root cause | | 根本原因 |
| root cause analysis | | 根因分析 |
| postmortem | | 事后复盘 |
| blameless postmortem | | 不指责的复盘 |
| toil | | 琐碎事务 |
| System-Theoretic Accident Model and Processes | STAMP | 系统理论事故模型与过程 |
| System-Theoretic Process Analysis | STPA | 系统理论过程分析 |
| Causal Analysis based on Systems Theory | CAST | 基于系统理论的因果分析 |
| hazard analysis | | 危害分析 |
| forward-looking hazard analysis | | 前瞻性危害分析 |
| backward-looking accident analysis | | 回顾性事故分析 |
| Swiss cheese model | | 瑞士奶酪模型 |
| OODA loop | OODA | OODA 循环（观察、判断、决策、行动） |

## 基础设施、发布与数据

| 英文原文 | 缩写 | 简体中文 |
| --- | --- | --- |
| production environment | | 生产环境 |
| architectures | | 架构 | 
| distributed system | | 分布式系统 |
| data center | | 数据中心 |
| software engineering | | 软件工程 |
| platform engineering | | 平台工程 |
| deployment | | 部署 |
| rollback | | 回滚 |
| progressive rollout | | 渐进式发布 |
| canary testing | | 金丝雀测试 |
| fault injection testing | | 故障注入测试 |
| formal methods | | 形式化方法 |
| code review | | 代码审查 |
| technical debt | | 技术债务 |
| capacity planning | | 容量规划 |
| load balancing / load balancer | | 负载均衡 / 负载均衡器 |
| load shedding | | 负载卸载 |
| graceful degradation | | 优雅降级 |
| failure domain | | 故障域 |
| blast radius | | 影响范围 |
| availability | | 可用性 |
| resilience | | 韧性 |
| emergent reliability | | 涌现的可靠性 |
| emergent property | | 涌现属性 |
| hedging | | 对冲请求 |
| “roll forward” resolution strategies | | "前向滚动"修复 | 
| replication | | 复制 |
| snapshot | | 快照 |
| data residency | | 数据驻留 |
| Recovery Point Objective | RPO | 恢复点目标 |
| Restore Time Objective | RTO | 恢复时间目标 |
| Restore Window Objective | RWO | 恢复窗口目标 |
| point-in-time recovery | | 按时间点恢复 |
| full / incremental / differential backup | | 全量 / 增量 / 差异备份 |
| architectural generalist | | 具备全局架构视角的工程师 |

## AI 与软件开发

| 英文原文 | 缩写 | 简体中文 |
| --- | --- | --- |
| artificial intelligence | AI | 人工智能 |
| machine learning | ML | 机器学习 |
| generative AI systems | | 生成式 AI 系统 |
| large language model | LLM | 大语言模型 |
| agent | | 智能体 |
| agentic workflows| | 智能体工作流 |
| agentic software development | | 智能体辅助的软件开发 |
| model serving | | 模型服务 |
| accelerator hardware fungibility | | 加速器硬件的可替代性 |
| application programming interface | API | 应用程序编程接口 |
| software development lifecycle | SDLC | 软件开发生命周期 |
| continuous integration / continuous deployment | CI/CD | 持续集成 / 持续部署 |

## 公司、产品与项目名称

| 英文原文 | 中文稿用名 |
| --- | --- |
| Google | Google |
| Google Maps | Google 地图 |
| Google Meet | Google Meet |
| Google Cloud | Google Cloud |
| Persistent Disk | Persistent Disk |
| Microsoft Azure | Microsoft Azure |
| Spotify | Spotify |
| Disney Global SRE | 迪士尼全球 SRE |
| Etsy | Etsy |
| Waymo | Waymo |
| Kubernetes | Kubernetes |
| PagerDuty | PagerDuty |
| OpenTelemetry | OpenTelemetry |
| eBPF | eBPF |
| Waze | Waze |
| Borg | Borg |
| Spanner | Spanner |
| Bigtable | Bigtable |
| Maglev | Maglev |
| Monarch | Monarch |
| Boq | Boq |
| Production Excellence Program (ProdEx) | Google 卓越生产计划（ProdEx） |
| Detectr | Detectr |
| AI Operator | AI Operator |
| Tricorder | Tricorder |
| Clang-Tidy | Clang-Tidy |
| Clang Static Analyzer | Clang 静态分析器 |
| Fiat Cryptography | Fiat Cryptography |
| BoringSSL | BoringSSL |
| gShoe | gShoe |
| Fastly | Fastly |

## 其他

| 英文原文 | 缩写 | 简体中文 |
| --- | --- | --- |
| blameless culture | | 不指责的文化 |
| Contributor Bio | | 贡献者经历 |
