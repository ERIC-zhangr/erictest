AgentKit已与AI应用性能无缝接入，部署在AgentKit的资源只需要开启应用监控，即可实现资源监控数据的自动接入。接入后可以实现自动收集Trace信息、自动生成Metric指标、以及调用链检索、日志检索等功能。

## 支持数据观测的资源

* 智能体运行时

* 记忆库

* 知识库

## 前提条件

下表中监控需先在对应资源中开启观测服务，方可查看相关监控数据。各监控开启方法如下：

|监控 |开启方法 |
|---|---|
|运行时总览 |* 创建智能运行时开启观测服务，智能运行时创建方式包括：<br><br>   * [使用场景模版一键部署智能运行时](https://www.volcengine.com/docs/86681/2120712)<br><br>   * [通过控制台创建运行时](https://www.volcengine.com/docs/86681/1844831)<br><br>   * [通过CLI工具创建运行时](https://www.volcengine.com/docs/86681/1844871)<br><br>* 创建智能运行后开启观测服务，详情请参见[开启/关闭观测服务](https://www.volcengine.com/docs/86681/2204796)。 |
|会话分析 ||
|Trace分析 ||
|模型监控 ||
|日志分析 ||
|告警模板 |首次使用应用性能监控时开通应用性能监控，详情请参见[开通应用性能监控](https://www.volcengine.com/docs/6431/1515918)。 |

## 查看观测数据

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在顶部导航栏，选择可观测所属的项目和地域。

3. 在左侧导航树，选择“可观测”，可查看如下信息：

   |监控项 |说明 |
   |---|---|
   |[运行时总览](https://www.volcengine.com/docs/86845/1963488) | AI应用性能监控可为AgentKit上部署的Agent提供Trace信息自动收集、Metric指标自动生成、调用链分析、日志检索等全方位观测支持，实时洞悉Agent的性能和可靠性。 |
   |[记忆库分析](https://www.volcengine.com/docs/86845/1963489) |AI应用性能监控可为AgentKit上的监控记忆库在Agent中的关键指标、Trace、Log和时间段，以获取关于记忆库资源性能、准确性、检索效果和可靠性的实时监控。 |
   |[知识库分析](https://www.volcengine.com/docs/86845/2068429) |AI 应用监控支持监控API调用次数、平均延时、总错误率等知识检测数据，可用于优化资源、系统稳定保障、提升体验，为业务决策提供依据。 |
   |[会话分析](https://www.volcengine.com/docs/86845/1963490) |AI应用性能监控针对AgentKit及其部署的Agent提供单独会话分析页面，用于追踪单个用户在特定时间段内与Agent的完整交互过程，方便问题定位。 |
   |[Trace分析](https://www.volcengine.com/docs/86845/1963491) |AI应用监控针对AgentKit及其部署的Agent提供单独Trace分析页面，用于追踪Agent应用的完整调用链路，方便查询调用关系，分析链路问题。 |
   |[模型监控](https://www.volcengine.com/docs/86845/1963492) |AI应用监控已经无缝接入AgentKit，可为其上部署的Agent提供Trace信息自动收集、Metric指标自动生成，以及调用链检索、日志检索等全方位观测支持。 |
   |[日志分析](https://www.volcengine.com/docs/86845/1963493) |AI应用监控针对AgentKit中创建的Agent Runtime提供单独日志分析页面，用于记录Agent Runtime过程产生的日志，方便进行故障排查和行为追踪。 |
   |[工具分析](https://www.volcengine.com/docs/86845/2191766) |AI 应用监控针对沙箱模板提供详细数据监控，支持查看工具调用数、错误率、平均响应时间等关键指标，方便检测系统稳定性，提升用户体验。 |
   |[洞察大盘](https://www.volcengine.com/docs/86845/2122013) |AI应用监控为AgentKit提供独立洞察大盘，支持AgentKit总览与Agent相关数据的统计及趋势分析，方便健康度检查、性能优化与异常检测。 |
   |[告警模板](https://www.volcengine.com/docs/86845/2196010) |AI应用性能监控为AgentKit中的智能体运行时、工具等资源提供告警监控能力，不仅支持自定义创建告警任务，而且可以使用系统预置告警模板快速创建告警任务。 |

   > **说明**

   > 您也可以进入[AI应用监控控制台](https://console.volcengine.com/observe/apmplus-server/region:apmplus-server+cn-beijing/server/ai_service)，查看上述表格中的监控指标。
