当凭据的基础信息、配置项或使用说明发生变化时，您可以通过编辑操作更新目标凭据。

## 操作说明

凭据修改后，新配置将用于后续凭据取用、OAuth 授权或 STS 临时凭证申请。若凭据已被运行中的 Agent 使用，参数变更可能导致后续业务请求出现鉴权失败、授权异常或权限不足。修改前，建议先核对凭据的引用关系及受影响的业务链路。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“身份与权限 ** \>**  凭据管理”。

3. 在目标凭据“操作”列，单击“编辑”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d6acbacc880fe96cb78ebdee1d643770.png)

4. 在编辑页面调整当前凭据类型支持修改的参数。字段含义和填写要求可参考：

   * [创建第三方 API Key 凭据](https://docs.volcengine.com/docs/agentkit/create-credential-via-third-party-api-key?lang=zh)

   * [创建 OAuth 连接凭据](https://docs.volcengine.com/docs/agentkit/connect-credential-via-oauth?lang=zh)

   * [创建角色凭据提供商](https://docs.volcengine.com/docs/86848/2596186?lang=zh)

   > **注意**

   > 不同凭据类型、创建方式和授权模式支持修改的字段可能不同，**不可修改的字段将以只读形式展示**，具体可编辑范围以控制台页面展示为准。

5. 核对变更内容及受影响的业务无误后，单击“确定”按钮，保存修改。

   > 修改凭据配置后会影响所有引用该凭据的业务，您可以按凭据类型校验引用该凭据的 Agent 与业务链路。
