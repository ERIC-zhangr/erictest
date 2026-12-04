本文面向空间管理员，介绍如何在 DeliveryAI 用户端查看、创建和维护 MCP Server 配置。MCP 用于连接代码仓库、测试平台或其他外部系统，使数字助理在执行任务时调用相应工具、读取上下文或执行指定操作。空间管理员完成 MCP 配置后，可以将其配置到数字助理或流程节点中。

## 前提条件

* 您已登录 DeliveryAI 用户端，并已进入目标空间。

* 您拥有当前空间的管理权限。

* 您已准备好 MCP Server 的访问地址、鉴权信息、Header 配置和用途说明。

* 如 MCP Server 需要读取环境变量，请先确认变量名称和取值来源已完成配置。

## 查看 MCP 列表

当您需要确认当前空间可用的 MCP Server 清单，或需要对已有 MCP Server 进行维护时，可在“MCP 管理”页查看。

1. 在 DeliveryAI 用户端左侧导航树中，选择“产品设置 \> 技能与工具”。

2. 在页面顶部，单击“MCP 管理”标签页。

3. 通过顶部筛选按钮“全部”、“系统内置”、“自定义”筛选范围，或是在搜索框中输入名称关键字，快速检索目标 MCP。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c019e1a99479f6ae2c181217acc3563d.png)

4. 单击目标 MCP 操作列的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ab4319c5a0d95750a3b5d1f4ff40c3ac.png)图标，查看 MCP 配置详情。

   |**参数** |**说明** |
   |---|---|
   |MCP 名称 |MCP Server 的展示名称，用于在列表和数字助理配置中识别该连接能力。 |
   |类型 |区分 MCP 的来源，例如“系统内置”或“自定义”。 |
   |URL |MCP Server 的访问地址。任务在运行时会通过该地址连接外部服务。 |
   |状态 |当前 MCP 是否处于启用状态，例如“已启用”。 |
   |传输方式 |MCP Server 与 DeliveryAI 之间的通信传输协议类型，用于定义连接与数据交换方式。 |
   |接入时间 |MCP Server 创建或接入到当前空间的时间，便于追溯变更。 |
   |MCP 描述 |MCP Server 的用途说明，建议写清可提供的能力与适用场景，便于后续选择和维护。 |
   |Header 配置摘要 |当前 MCP Server 请求头（Header）配置的汇总信息，用于快速查看是否已配置固定 Header 或从环境变量读取的 Header。该摘要通常用于辅助排查鉴权或请求头缺失问题。 |

## 创建 MCP Server

当现有 MCP Server 无法满足数字助理访问外部系统的要求时，您可以创建自定义 MCP Server，并将其作为可被数字助理选择的连接能力。

1. 在 DeliveryAI 用户端左侧导航树中，选择“产品设置 \> 技能与工具”。

2. 在页面顶部，单击“MCP 管理”标签页。

3. 在“MCP 管理”页面右上角，单击“创建 MCP Server”，打开创建面板。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b1a2373137e4a7b225ef09731938d2cc.png)

4. 参考以下表格，配置参数。

   |**参数** |**说明** |
   |---|---|
   |名称 |必填。MCP Server 的名称，建议体现外部系统和用途，例如“研发知识库 MCP”。 |
   |URL |必填。MCP Server 的访问地址，例如 https://mcp.example.com/mcp。请确认地址可访问且与目标环境一致。 |
   |Bearer 令牌环境变量 |可选。用于读取 Bearer Token 的环境变量名称，例如 MCP_BEARER_TOKEN。建议不要在页面中直接填写明文 Token。 |
   |Header |可选。配置需要随请求发送的固定 Header（名称和值），适用于外部服务要求固定请求头的场景。 |
   |来自环境变量的 Header |可选。配置 Header 名称和环境变量名称。系统会从环境变量读取实际值，适用于密钥、令牌等敏感信息。 |
   |描述 |可选。说明该 MCP Server 可提供的能力、适用场景与使用边界，便于后续选择与维护。 |

5. 单击“保存”按钮，完成创建操作。

## 其他操作

* **编辑自定义 MCP Server**：

   * **操作场景**：当 MCP Server 的访问地址、鉴权方式、Header 或描述信息发生变化时，可编辑配置以保持可用性。

   * **操作入口**：单击目标自定义 MCP Server 操作列的“编辑”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0aea5551c1a45d9dec388a45a0724a78.png)

* **删除自定义 MCP Server**：

   * **操作场景**：当 MCP Server 不再使用、或需要下线清理时，可删除该配置。

   * **操作入口**：单击目标自定义 MCP Server 操作列的“删除”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9db4768a9f388750d4921e880ed831de.png)
