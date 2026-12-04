本文主要介绍新建智能体身份池及其关联 Agent 身份的查看、编辑、管理、删除等操作。

## 智能体身份池

### 查看身份池列表

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“身份与权限 \> 智能体身份管理”。

3. 在“智能体身份池”列表，单击目标身份池名称，查看默认存在 default 池和自定义创建的身份池基础信息及其关联的 Agent 身份。

   **基础信息**

基础信息模块下的主要信息说明如下表所示。

   |**字段** |**含义与用途** |
   |---|---|
   |ID |系统生成的短 ID，主要用于排查故障提交工单时识别智能体身份池。 |
   |TRN |智能体身份池的全局唯一资源名。<br><br>> **注意**<br><br><br>> 智能体身份池 TRN 是资源定位符，不能直接填进 IAM 信任策略当受信主体，如需让身份池里的 Agent 身份访问云资源，需要基于 OIDC 进行角色扮演。详细操作，请参见 [AssumeRoleWithOIDC](https://docs.volcengine.com/docs/IAM/AssumeRoleWithOIDC)。<br> |
   |关联凭据 |关联凭据决定该池内 Agent 可使用的外部凭据集合（例如 API Key / OAuth / 云角色），用于访问外部资源。 |
   |OIDC 发现端点 URL |该智能体身份池的 OIDC Metadata 地址，外部系统（火山引擎 IAM、客户自建网关）通过该 URL 拉取 Issuer、JWKS、公钥，验证 Agent 出示的 Token 签名。对接 [AssumeRoleWithOIDC](https://docs.volcengine.com/docs/IAM/AssumeRoleWithOIDC?lang=zh) 时需要将这条 URL 配到 IAM 身份提供商中。 |

   **Agent 身份**

显示该身份池关联的 Agent 身份列表及其详细信息。Agent 身份列表中的主要字段说明，请参见本文下方《Agent 身份》部分内容。

### 编辑身份池

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“身份与权限 \> 智能体身份管理”。

3. 在“智能体身份池”列表，找到目标身份池，单击右侧“操作”列中的“编辑”按钮，更新身份池描述。

   > **说明**

   > 目前仅支持更新描述，其余配置不支持更新。

### 删除身份池

> **注意**

* > 删除智能体身份池是高风险动作，系统不做级联删除，您必须先把身份池下所有 Agent 身份清理掉（即需先在“智能体运行时”中删掉对应的智能体），否则删除操作会被拦截。

* > 删除智能体身份池后将立即停止签发新 Token，但已签发的 Token 在自然过期前，受 JWKS 缓存、网关离线验签等机制影响，不能保证立即全部失效。

* > 若智能体身份池被 IAM 角色作为 OIDC Provider 信任引用，必须先在 IAM 中删除该信任关系，否则删除会被接口拒绝。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“身份与权限 \> 智能体身份管理”。

3. 在“智能体身份池”列表，找到目标身份池，单击右侧“操作”列中的“删除”按钮，删除身份池。

## Agent 身份

### 查看 Agent 身份

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“身份与权限 \> 智能体身份管理”。

3. 在“智能体身份池”列表，单击 Agent 身份所在目标身份池名称。

4. 在身份池详情页的“Agent 身份”区域列表中查看 Agent 身份详细信息。

   Agent 身份列表中的主要字段说明如下表所示。

   |**列** |**含义** |
   |---|---|
   |TRN |该 Agent 身份的全局资源名，在 Cedar 策略里作为 Principal 使用。 |
   |类别 |* **Agent**：业务智能体。<br><br>* **Tool**：被注册的工具身份。 |
   |创建来源 |* **AgentKit**：由您在 AgentKit 上创建 Agent 时自动注册。<br><br>* **用户创建**：由外部平台通过 API 注册。 |

   ###

### 编辑 Agent 身份

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“身份与权限 \> 智能体身份管理”。

3. 在“智能体身份池”列表，单击 Agent 身份所在目标身份池名称。

4. 在身份池详情页的“Agent 身份”区域列表中找到目标 Agent 身份，单击右侧“操作”列中的“编辑”按钮，更新 Agent 身份配置。

> **说明**

> 不支持更新身份名称和身份类型，其余可更新参数说明，请参见 [新建 Agent 身份](https://docs.volcengine.com/docs/agentkit/create-agent-identity?lang=zh)。

### 删除 Agent 身份

> **注意**

* > Agent 身份的删除，通常由 Agent 删除流程自动触发，手动删除后该身份对应的 Token 不可再签发。请谨慎操作。

* > 若身份仍被访问规则、凭据或 IAM 信任关系引用，系统会拦截删除，请根据界面提示逐一解除引用后，再重试删除。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“身份与权限 \> 智能体身份管理”。

3. 在“智能体身份池”列表，单击 Agent 身份所在目标身份池名称。

4. 在身份池详情页的“Agent 身份”区域列表中找到目标 Agent 身份，单击右侧“操作”列中的“删除”按钮，删除该 Agent 身份。
