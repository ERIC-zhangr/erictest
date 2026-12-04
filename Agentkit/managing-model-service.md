模型服务创建完成后，您可以在模型服务详情页管理供应商与模型、模型组、Proxy API Key，并查看日志、监控数据或删除模型服务。本文主要介绍模型服务创建完成后的日常管理操作。

## 前提条件

请确保已登录 AgentKit 控制台，并已创建模型服务，详细操作请参见 [创建模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service)。

## 操作建议

* 不要在文档、代码仓库、日志或工单中明文记录供应商 API Key 和 Proxy API Key 信息。

* 为不同业务或场景创建不同的 Proxy API Key，避免所有业务共用同一个 Key。

* 生产环境 Proxy API Key 建议使用**自定义范围**，按最小权限原则授权模型访问范围。

* 模型组需单独授权给 Proxy API Key；指定供应商模型的调用权限不会自动覆盖模型组。

* 定期检查 Proxy API Key 的使用情况，及时删除不再使用的 Key。

* 如果发现 Key 可能泄露，请立即停用相关 Key。

* 配置模型限流，避免异常调用导致资源消耗过高。

## 操作步骤

### 管理供应商和模型

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 模型接入”，单击“供应商与模型管理”页签。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_15eb0640c578b7cebaf86f3179d5eb81.png)

3. 在供应商与模型管理页签中，您可以执行以下操作：查看已添加的供应商和模型信息、为已有供应商添加新模型，以及添加新供应商的模型。

   **查看已添加供应商和模型信息**

**适用场景**：只需确认某个供应商下当前配置了哪些模型或查看其 API Key、访问地址等信息。

   **操作详情**：单击目标模型供应商卡片，可查看该供应商下已配置的模型、供应商 API Key等信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_452fa0d0d1c919189b41e004c21dde11.png)

   **为已有供应商添加新模型**

**适用场景**：已有供应商需要扩充模型，例如同一家供应商新上线了模型、或业务需要调用该供应商下更多模型，可通过编辑已有供应商来添加新模型，而无需重新配置供应商信息。

   **操作详情**：在单击目标模型供应商卡片右上角“ **… ** \> ** ** 编辑”，在“编辑模型”页面配置模型信息，参数详细介绍和配置指导请参见 [创建模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service)，配置完成后单击“确定”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4cd23cc71e9a254e80933504620ba61c.png)

   **添加新供应商的模型**

**适用场景**：需要接入一个全新的模型来源（例如新增一家第三方供应商，或新增一个火山方舟的模型广场/Agent Plan/Coding Plan）。

   **操作详情**：单击“添加”按钮，在“添加模型”页面填写模型配置参数，参数详细介绍和配置指导请参见 [创建模型服务](https://docs.volcengine.com/docs/agentkit/creating-model-service)，配置完成后单击“确定”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_37d2da40207a15507572f4f350cb9a57.png)

### 管理 Proxy API Key

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 模型接入”，单击“Proxy API Key 管理”页签。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_551851e0816750bf64fb02eefe186175.png)

3. 您可查看已添加 Proxy API Key 信息、修改 Proxy API Key 信息、 添加新的 Proxy API Key 等。

   **查看 Proxy API Key 信息**

**适用场景**：获取已生成的 Proxy API Key 值，用于在应用或 Agent 中配置模型接入，或需要确认某个 Key 的可用模型范围和限额配置。

   **操作详情**：在 Proxy API Key 列表中，单击目标 Proxy API Key 所在行“Proxy Key”列的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8269671aad5b875bd9c243ebdce35753.png)图标，查看 Proxy Key 信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_605e392d626a2587280a7164cce53ca4.png)

   **修改 Proxy API Key 信息**

**适用场景**：调整已分配给调用方的权限（如修改可用模型列表）、调整 Token 使用限额，或修改 Key 的名称以方便识别管理。

   **操作详情**：在 Proxy API Key 列表中，单击目标 Proxy API Key 所在行“操作”列的“编辑”按钮，修改 Proxy API Key 的供应商模型权限、模型组权限、模型限流及限额信息。

   * **全部供应商模型/全部模型组：** 即该模型服务下，所有已配置的供应商模型/模型组模型均可调用。

   * **自定义范围**：指定特定供应商模型和模型组，用于限制不同调用方的使用范围。模型组授权与指定供应商模型授权相互独立。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_94958bbd4ad94c1f0f35f3ea88411a80.png)

   **添加新的 Proxy API Key**

**适用场景**：为新的业务线、开发者或 Agent 实例分配独立的访问凭证，以实现调用权限的隔离或精细化流量统计。

   **操作详情**：单击“添加”按钮，在添加页面输入 Proxy API Key 名称，设置供应商模型权限、模型组权限、模型限流及限额信息，单击“确定”按钮，完成操作，系统将自动生成对应的 Key 值。

   * **全部供应商模型/全部模型组：** 即该模型服务下，所有已配置的供应商模型/模型组模型均可调用。

   * **自定义范围**：指定特定供应商模型和模型组，用于限制不同调用方的使用范围。模型组授权与指定供应商模型授权相互独立。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a29ac885b920cdd3507216f10ce9a1cd.png)

   **删除 Proxy API Key**

**适用场景**：如果某个业务已下线、对应的调用方不再需要访问该模型服务，或怀疑某个 Key 存在安全风险，应及时将其删除以终止访问权限。

   > **注意**

   > 删除后使用该 Key 的调用将立即失败，且操作不可恢复。

   **操作详情：** 在 Proxy API Key 列表中，单击目标 Proxy API Key 所在行“操作”列的“更多 \> 删除”按钮，在弹出对话框中单击“删除”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_44a7a0933b23b4f84b28d9fef3feee70.png)

### 管理模型组

模型组将多个上游模型组合成统一的调用名称，在候选模型池中支持按权重、成本优先等路由规则，并提供组内重试和备用模型。模型组的创建、授权、调用调试及删除操作，请参见 [创建和管理模型组](https://docs.volcengine.com/docs/agentkit/create-and-manage-model-group)。

### 删除模型服务

> **注意**

> 删除前，请确认没有业务仍在使用该模型服务对应的 Proxy API Key。

* > **操作不可逆**：模型服务删除后无法恢复，模型供应商配置、Proxy API Key 等关联数据将一并删除。

* > **调用中断**：所有使用该模型服务的 Proxy API Key 将立即失效，依赖该服务的 Agent 或应用将无法正常调用模型，请提前确认业务已停止使用或已完成迁移。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择“网关 \> 模型接入”，单击右上角“删除”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0498c27853a5f7ba776abf72087a0110.png)

3. 在弹出的对话框中，单击“删除”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_11016313cfbdce3525d8a62ffb84873d.png)
