专属网关实例创建完成后，您可以对其进行日常管理，包括查看实例详情与运行状态、管理实例下关联的模型服务和 MCP 资源，以及在不再需要时删除实例。本文档适用于已完成网关实例创建、需要对其进行运营维护的场景。

## 前提条件

已创建专属网关实例，详细操作请参见 [创建专属网关实例](https://docs.volcengine.com/docs/86681/2650686)。

## 操作步骤

### 管理网关实例

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 网关总览”，在“专属网关”页签网关实例列表单击目标网关名称，进入实例详情页。

   **查看网关实例配置信息**

**适用场景**：确认网关实例的基本配置和网络接入信息。

   **操作详情**：单击“配置信息”页签，查看网关实例的基本信息和网络配置，包括实例名称、ID、运行状态、规格、计费方式，以及入站访问地址、访问模式、私有网络与子网等网络配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d06f69d8d4f4694acd6c81fad464d9a6.png)

   **管理网关实例关联资源**

**适用场景**：查看并管理当前网关实例下已接入的资源。

   **操作详情**：

   * **模型网关**：单击“模型服务”页签，查看当前网关实例关联的模型服务中，已接入模型的名称、ID、状态、模型供应商、Proxy API Key等信息。

   * **MCP 网关**：单击“MCP”页签，查看当前网关实例已关联的 MCP 服务/MCP 工具集的信息。

      * 在“MCP 服务”页签，可单击“创建 MCP 服务”按钮，在当前网关实例下创建 MCP 服务。详细创建操作及参数配置说明请参见 [创建 MCP 服务](https://docs.volcengine.com/docs/86681/1844857)。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_03c593873b58b77ef880ac59ab94c0e3.png)

      * 在“MCP 工具集”页签，可单击“创建 MCP 工具集”按钮，在当前网关实例下创建 MCP 工具集。详细创建操作及参数配置说明请参见 [创建 MCP 工具集](https://docs.volcengine.com/docs/86681/1844858)。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_75281c358d174ce3d3eedee14a6b7efa.png)

### 删除网关实例

> **注意**

* > **删除前提**：网关实例存在关联的模型服务、智能体运行时或 MCP 资源时，不允许直接删除，请先删除全部已关联资源后再删除。以 MCP 网关为例，单击目标网关实例名称，在“MCP 页签”下删除所有关联资源，待“删除”按钮变为可操作状态后，再执行删除。

* > **操作不可逆**：网关实例删除后无法恢复，请谨慎操作。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 网关总览”，在“专属网关”页签网关实例列表中，单击目标网关“操作”列的“删除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5d98cbb620876528b8edca5334abaf7f.png)

3. 在弹出的对话框中，输入“确认删除”四个字，单击“删除”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2dd96a99034e7c650e9f6943bdbd083c.png)

4. 删除成功后刷新页面，网关实例列表中不再显示该实例，表示删除完成。
