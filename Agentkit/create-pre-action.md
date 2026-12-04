MCP 服务是 AgentKit 提供的统一服务接入能力，用于将外部工具、系统接口或已有服务接入平台，供智能体调用。通过创建 MCP 服务，可将不同来源、不同形态的外部能力纳入统一管理与调用体系，降低接入复杂度，提高能力复用和集成效率。

## 背景信息

MCP 协议用于简化大语言模型（LLM）与外部工具、API 和服务的交互。通过标准化接口，LLM 能够调用外部 API、运行脚本、访问数据库等，扩展了自身能力边界。

MCP 的传输层支持多种协议，确保数据高效、安全传输。典型应用场景包括智能助手与代理、企业级知识管理、开发者工具与 IDE 集成、多模态数据集成等。此外，MCP 还提供了交互式调试工具，帮助开发者高效测试和调试相关服务器与客户端。

## MCP 协议版本

MCP 协议版本用于定义消息格式、能力声明、初始化方式和调用行为；Streamable HTTP 是消息传输方式，二者是不同概念。当前 MCP 服务通过 Streamable HTTP 对外提供访问时，客户端仍需根据自身支持情况选择对应的 MCP 协议版本进行调用。AgentKit MCP 服务兼容以下 MCP 协议版本：

* **`2026-07-28`**

* **`2025-11-25`**

* **`2025-06-18`**

* **`2025-03-26`**

关于 MCP **`2026-07-28`**协议的兼容性 **、** 无状态机制与 MRTR（多轮往返请求）使用方式，详见 [MCP 协议版本兼容性说明](https://docs.volcengine.com/docs/agentkit/mcp-protocol-version-compatibility)。

## 创建方式说明

AgentKit 支持**部署 MCP 服务**、**导入 MCP 服务**、**HTTP 转 MCP** 三种创建方式，分别适用于从零部署、接入已有服务、改造现有 API 三类场景。

* 没有可直接接入的平台化服务、希望由 AgentKit 承载部署与访问 → 选**部署 MCP 服务。**

* 已有成熟可用的 MCP 服务 → 选**导入 MCP 服务**，接入周期更短。

* 主要沉淀的是 HTTP API 而非原生 MCP 服务 → 选 **HTTP 转 MCP**，降低改造成本。

> **注意**

> **MCP 服务为收费功能**，无论哪种方式均涉及计费。

* > 不同创建方式涉及的计费项不同，且服务接入共享网关和接入专属网关涉及的计费项不同，建议您在创建前先了解相关费用，详见 [计费说明](https://docs.volcengine.com/docs/agentkit/billing-items)。

* > 使用“部署 MCP 服务”创建 MCP 服务后，如果您的资源用量相对稳定，可按需购买套餐包，详见 [套餐包概述](https://docs.volcengine.com/docs/agentkit/package-overview?lang=zh)。

|**创建方式** |**适用场景** |
|---|---|
|[部署 MCP 服务](https://docs.volcengine.com/docs/agentkit/mcp-services) |* 适用于需要在 AgentKit 中直接部署 MCP 服务的场景，支持部署自研或公开 MCP 服务并提供对外访问，支持 Local MCP 自动转换为 Remote MCP。<br><br>* 重点是“从部署开始完成接入”，**适合新建服务或需统一托管的场景**。 |
|[导入 MCP 服务](https://docs.volcengine.com/docs/agentkit/create-mcp-service-other-ways) |* 适用于已有可用 MCP 服务、希望快速接入的场景，支持固定域名/函数服务等多种导入方式。<br><br>* 重点是“复用已有服务”，接入成本更低，**适合存量能力整合**。 |
|[HTTP 转 MCP](https://docs.volcengine.com/docs/agentkit/create-mcp-service-other-ways) |* 适用于已有 HTTP API、希望快速 MCP 化改造的场景，无需先单独开发原生 MCP 服务即可将现有系统 API 转换为 MCP 服务。<br><br>* 重点是“基于现有 API 快速改造”，**适合存量接口复用和快速验证**。 |
