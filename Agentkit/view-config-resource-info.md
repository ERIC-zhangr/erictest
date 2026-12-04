Harness 详情页提供智能体（Agent）配置与运行状态的统一视图。您可以通过该页面查看智能体的基本属性、绑定的模型能力以及底层计算资源的运行规格。

主要应用场景包括：

* **获取访问信息**：检索服务访问 Endpoint 及鉴权配置，用于下游应用集成。

* **核对能力配置**：确认当前生效的模型版本、知识库、技能及工具组件，确保业务逻辑符合预期。

* **观测运行规格**：查看运行时实例的 CPU/内存规格、实例扩缩容范围及单实例并发请求上限，评估系统的负载承载能力。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“Harness”。

3. 单击目标Harness名称，进入详情页。

4. 在详情页中查看相关配置和运行资源信息。

   * **查看基础配置与模型能力**：

      默认进入**配置**页签。您可以查看基本信息（如名称、资源 ID、服务 Endpoint）系统提示词以及绑定的模型、知识库、Skill、MCP 和沙箱工具等能力配置。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3b591f01ef92b8da6e5fa29671819f63.png)

   * **查看底层运行资源、实例规格和环境变量**：

      选择**运行资源**页签，查看 Harness 关联的运行资源、实例规格和环境变量。

      * **运行资源**：查看关联的 Runtime、执行角色、入站身份认证、网络访问方式、私有网络（VPC）、子网、共享公网访问配置、网关及会话资源。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4379ebb7ec0ad4d8c4ef44420ce663ab.png)

      * **运行规格**：查看单实例的 vCPU 和内存规格、实例数量范围及单实例请求并发上限。例如，**2 vCPU · 4 GiB · 1\-4 实例 · 最大并发 10** 表示每个实例配置 2 vCPU 和 4 GiB 内存，最小实例数为 1、最大实例数为 4，单实例最多同时处理 10 个请求。

      * **环境变量**：在**环境变量**区域查看已配置的变量名称（Key）和变量值（Value）。变量值默认隐藏，可通过 **Value** 列旁的显示/隐藏图标查看或隐藏。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_aeae4fb64ba343532b04eb4f2abe71b4.png)
