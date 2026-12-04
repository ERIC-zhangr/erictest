AI应用监控与VeADK分别为AgentKit提供了一套埋点监控方案，通过统一、标准化的埋点设计与自动化数据采集，实现AgentKit全生命周期可观测，为系统稳定性、性能优化、问题定位、业务迭代提供数据支撑。

## AI应用监控

AI应用监控针对AgentKit提供一套埋点监控方案，在AgentKit SDK内部接入OpenTelemetry埋点，以更好观测AgentKit 智能体运行时调用过程。整体涵盖**分布式追踪（Tracing）** 和**指标监控（Metrics）** 两大核心模块。详情请参见[AgentKit埋点字段与指标说明](https://www.volcengine.com/docs/86845/1963487)。

## VeADK

VeADK针对Agent提供一套埋点监控方案，在VeADK SDK内部接入OpenTelemetry埋点，以更好观测VeADK调用Agent、运行Agent、调用模型、调用工具的过程。整体涵盖通用类、LLM类和Tool类三大核心模块。详情请参见[VeADK埋点与字段说明](https://volcengine.github.io/veadk-python/cn/docs/framework/span-attributes/)。
