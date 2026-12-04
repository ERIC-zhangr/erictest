本文主要介绍 AgentKit 智能体身份池的创建及配置方法，以及 Agent 身份如何和凭据/策略/IAM 角色联动等操作。

## 适用场景

AgentKit 提供默认智能体身份池（default），在大部分场景下默认池够用。只在以下情况才考虑新建智能体身份池：

* 要做环境强隔离（例如生产/测试各一个池，Token Issuer 完全分开）。

* 不同业务线要独立分账到不同 Project。

* 由外部平台（例如 CLI 工具 / 自建控制面）通过 API 自动创建并托管的专用身份池。

> **注意**

> 请勿为每个 Agent 单独创建身份池。智能体身份池是粗粒度身份边界，一个池可承载同一业务线下的所有 Agent。若默认池够用，则不建议建新智能体身份池。

## 注意事项

* 智能体身份池名称创建后作为下游业务键（Key），不建议后续改名。

* 列表中存在系统默认池 default，默认池不支持删除。

* 请勿修改池的 OIDC 发现端点 URL：修改后会让所有信任它的 IAM 角色/网关验签失败。

## 前提条件

至少已经创建过一个 Agent，否则池里的 Agent 身份列表会是空的。创建 Agent 相关操作，请参见 [1分钟快速部署智能体](https://docs.volcengine.com/docs/agentkit/Quick_start_with_AgentKit)、[开发并部署 Agent](https://docs.volcengine.com/docs/agentkit/Developing_and_deploying_agents)。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航栏，选择“身份与权限 \> 智能体身份管理”。

3. 在“智能体身份池”页面单击“新建智能体身份池”按钮。

4. 配置智能体身份池参数。

   |参数 |说明 |
   |---|---|
   |身份池名称 |根据系统提示的命名规则，自定义设置智能体身份池名称。<br><br>身份池名称在创建后将作为下游业务键（Business Key），参与 Token Issuer、IAM 信任策略等强引用。改名会导致大量下游失效，**请一次确定名称**。 |
   |所属项目 |选择智能体身份池归属的项目（Project），也可以单击“新建项目”按钮创建一个新项目。Project 决定分账和 IAM 授权范围，选错后续迁移成本高。 |
   |标签 |单击“添加标签”按钮，输入键值对，为该智能体身份池配置标签，便于列表筛选。 |
   |自动创建身份 |* 开启后，受信任的工作负载第一次来访问时，系统自动为它创建一个 Agent 身份。<br><br>* 不开启则由 Agent 创建流程显式注册或手动创建 Agent 身份。详细操作，请参见 [新建 Agent 身份](https://docs.volcengine.com/docs/agentkit/create-agent-identity?lang=zh)。 |

5. 单击“创建”按钮，创建新的智能体身份池。

## 验证结果

返回“智能体身份池”列表，可以看到新建的智能体身份池（名称、所属项目、标签等信息正确显示）；进入详情页可查看系统生成的 ID、TRN、OIDC 发现端点 URL。

## 后续操作

* [新建 Agent 身份](https://docs.volcengine.com/docs/agentkit/create-agent-identity?lang=zh)

* [管理身份池](https://docs.volcengine.com/docs/agentkit/view-and-manage-identity-pool)
