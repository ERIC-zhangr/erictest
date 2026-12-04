本文档将介绍如何为IAM用户授予AgentKit资源的全局权限或项目权限。您可以直接为IAM用户授权，或将IAM用户添加进用户组并向用户组授权，用户组中的成员将继承用户组的权限。

## 操作步骤

1. 使用账号登录[访问控制控制台](https://console.volcengine.com/iam/identitymanage/user)。

2. 进入IAM用户或用户组授权页。

   **IAM用户**

1. 在左侧导航栏，选择“用户管理 \> 用户”。

   2. （可选）若未创建IAM用户，请先完成[IAM用户创建](https://www.volcengine.com/docs/6257/64977)。

   3. 单击目标用户操作列的“添加权限”，进入授权页。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cd46ae8d6f4ab3936c0ce0c331ae1c0b.png)

   **用户组**

1. 在左侧导航栏，选择“用户管理 \> 用户组”。

   2. （可选）若未创建用户组，先完成[用户组创建](https://www.volcengine.com/docs/6257/104988#%E6%96%B0%E5%BB%BA%E7%94%A8%E6%88%B7%E7%BB%84)。

   3. （可选）若未创建IAM用户，请先完成[IAM用户创建](https://www.volcengine.com/docs/6257/64977)。

   4. （可选）将目标[IAM用户加入对应用户组](https://www.volcengine.com/docs/6257/104988#%E7%AE%A1%E7%90%86%E7%94%A8%E6%88%B7%E7%BB%84%E5%86%85%E7%94%A8%E6%88%B7%E5%8F%8A%E7%94%A8%E6%88%B7%E7%BB%84%E6%9D%83%E9%99%90)。

   5. 单击目标用户组操作列的“添加权限”，进入授权页。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d96c554741526744c5c34882587dbbcd.png)

3. 为IAM用户或用户组配置权限。

   1. 配置AgentKit系统权限**AgentKitDeveloperAccess（推荐）和**服务依赖权限 **。** [了解更多](https://www.volcengine.com/docs/86681/1860247)

      **AgentKitDeveloperAccess：** 被授权该策略后的IAM身份（IAM用户、用户组、角色），可获得权限范围（全局权限或项目权限）内AgentKit全功能的开发权限。

      该权限大于只读权限、小于完全管理权限：

               * 相比只读权限（AgentKitReadOnlyAccess）：支持资源的创建、配置、更新、调试与发布。

               * 相比完全管理权限（AgentKitFullAccess）：仅开放开发运行相关能力，不包含高危平台级管理操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9a970a3b7f28d8d5d39b0f9508cfa6af.png)

   2. 单击“提交”完成授权。

      * IAM用户

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e792eebb17e9139c92b58de981795eea.png)

      * 用户组

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3c0b78ca92e26c903ed99b5e6cc07be5.png)

   3. （可选）若您期望IAM用户或用户组仅可访问某个项目下的AgentKit资源，则需将AgentKit权限（AgentKitDeveloperAccess）限制到具体项目下，并配置依赖服务权限。否则，请跳过此步骤。

      1. 限制IAM用户或用户组仅访问某个项目下的AgentKit资源。

         1. 进入IAM用户或用户组“权限”页，单击AgentKitDeveloperAccess策略操作列的“修改项目限制”。

            * IAM用户

               ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1ccb2e0bf36843519c7733bdfa868193.png)

            * 用户组

               ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_568dc63fd6afd682ef7744a59f45c942.png)

         2. 在**作用范围**区域，选择**指定项目**，并在下拉框中选择目标项目（如project1）。

            ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4f600b62165690c582a82644d3b6dc13.png)

         3. 单击“确认”，完成操作。

            * IAM用户

               ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d81023b9b2f9443c6b6077c6d39d7a0f.png)

            * 用户组

               ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_acd5d98cef73ca9a6b872760f26517b1.png)

      2. 配置服务依赖权限。

         1. 单击“添加权限”，配置以下依赖权限。

            * 火山方舟：ArkGlobalInitAccess。

            * 智能体身份和权限管理平台：IDLimitedAccess。

            * 访问控制：IAMFullAccess。

            * （可选）如需开启安全围栏功能或了解防护业务安全状况，则需要配置大模型应用防火墙权限：LLMShieldFullAccess。

            * （可选）如需实时洞悉AgentKit各资源的性能、准确性和可靠性，则需要配置应用性能监控全链路版权限：APMPlusServerWithoutProjectAccess。

         2. 单击“提交”，完成授权。

            * IAM用户

               ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c3959003cd38d32b466db42a1961d354.png)

            * 用户组

               ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e1fb1f8d86a9018dd752a007852c0bf8.png)

4. 使用IAM用户登录[AgentKit控制台](https://console.volcengine.com/agentkit)。
