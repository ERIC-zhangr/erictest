将 DeliveryAI 与飞书连接，用于在流程执行过程中调用飞书相关协同能力，例如发送消息通知、读取飞书文档内容、在需求协作群中承接讨论与接受 `@` 任务委托等。完成配置后，Agent 可在获得授权的前提下使用飞书办公协同能力，帮助团队在研发流程中同步消息、获取文档上下文并提升协作效率。

配置成功后可通过飞书机器人向空间成员推送节点变化通知，并支持需求协作群中的消息接收、任务`@`等事件，使关键节点、异常事件或结果回传能及时同步到指定渠道。

> **说明**

* > 此处配置的飞书机器人用于提供默认通知能力。当用户未配置个人专属机器人时，系统将使用该机器人发送节点变化等状态通知。

* > 此处配置同时用于完成用户侧飞书 CLI 授权，以支持流程执行过程中对飞书资源的访问（如文档读取）。

## 前提条件

* 已开通 DeliveryAI 服务并具备企业管理员权限。

* 已具备可用的飞书企业账号，并拥有该飞书组织的开发者/自建应用创建权限。

* 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 中获取 DeliveryAI 平台提供的飞书的 **OAuth Callback 地址**信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4ea47f4145f616376ce4a27e6fb6ca3d.png)

## 配置飞书应用

### 步骤一：创建飞书企业应用

1. 登录 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击“创建企业自建应用”按钮。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ecd03a1a4852b5a0ade099375d15769c.png)

2. 配置应用名称、描述及图标信息，单击“创建”按钮，完成操作。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2c43cf28a87a676cc6e230512208665b.png)

### 步骤二：配置飞书应用权限

1. （可选）在 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击进入新创建的企业自建应用（本例中名为“DeliveryAI”），如果您已在应用开发页面，请跳过此步骤。

2. 在左侧目录树选择“开发配置 \> 权限管理”，单击“批量导入/导出权限”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_36edbb3938475f6fc86104a368b809b8.png)

3. 在“导入”页签中，将如下权限替换原有示例，单击“下一步，确认新增权限”按钮。

   ```Python
   {
     "scopes": {
       "tenant": [
         "contact:user.base:readonly",
         "contact:user.email:readonly"
       ],
       "user": []
     }
   }
   ```

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_482b155211fe6b6422c604b04dbe13af.png)

4. 确认权限无误后，单击“申请开通”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7b60823d593b2e4d1e7944ae69b1b2f9.png)

5. 配置权限可访问的数据范围，默认与应用的可用范围一致，配置后保存然后单击“确认”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2e99567b3bc08093af9a56b7353a6d17.png)

6. 在左侧目录树选择“应用发布 \> 版本管理与发布”，单击“创建版本”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f058dd575c29e7eb525cf8c4d179c6e4.png)

7. 输入应用版本号和更新说明，单击“可用范围”处的“编辑”按钮，配置生效可用范围。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7bde4bc429365a4494073ce40528f76b.png)

8. 设置该企业应用的可用范围，添加需要使用 DeliveryAI 的目标部门或是企业员工的企业飞书账号，完成后单击“确定”按钮。

   > **说明**

   > 可以通过配置应用可见性范围来限定有哪些员工可以使用 DeliveryAI，如果对企业内使用 DeliveryAI 的人员不作限制，可配置为“全部成员”，配置后企业内的所有员工均可使用 DeliveryAI。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_269ed0eb3889ca18e93a5e0748ed7509.png)

9. 单击页面底部的“保存”按钮，创建版本。

   > **说明**

   > 如果您不是企业飞书的管理员，在申请企业应用时申请理由需要填写实际的业务场景和功能描述，以帮助企业飞书管理员审批此次企业应用的申请。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b585d192c788ec32cb0751206c6ffe45.png)

10. 发布应用。

   * 如果您此次申请免审批，单击页面右上角的“确认发布”按钮，完成应用发布。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c1fd39023993ece8150480ad3cdf93cf.png)

   * 如果您此次申请需要审批，单击页面右上角的“申请线上发布”按钮，等待企业飞书管理员审核通过后，完成应用发布。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7913960ffabb4a615aabff00ae086c88.png)

### 步骤三：获取应用凭证

1. （可选）在 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击进入新创建的企业自建应用（本例中名为“DeliveryAI”），如果您已在应用开发页面，请跳过此步骤。

2. 在左侧目录树选择“基础信息 \> 凭证与基础信息”，复制并保存 App ID 和 App Secret。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_683b07819c40e737643aceb54076e384.png)

### 步骤四：配置回调信息

1. （可选）在 [飞书开发者平台](https://open.larkoffice.com/app?lang=zh-CN)，单击进入新创建的企业自建应用（本例中名为“DeliveryAI”），如果您已在应用开发页面，请跳过此步骤。

2. 在左侧目录树选择“开发配置 \> 安全设置”。

3. 把从 DeliveryAI 中复制的“ **OAuth Callback 地址**”粘贴至**重定向 URL**（Redirect URL）中，单击“添加”按钮，添加后立即生效。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ef858cf6e93272a722730a2430b41a8c.png)

## 配置企业集成

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“企业集成”页签。

3. 在企业集成页签中单击“飞书”卡片右下角的“配置”按钮。

4. 参考下表配置参数。

   |**参数** |**说明** |
   |---|---|
   |飞书 OpenAPI 服务地址 |飞书项目服务地址，用于连接飞书项目服务，默认为`https://project.feishu.cn`。<br><br>> **注意**<br><br><br>> 若企业使用飞书项目的公有云 SaaS 版本，保持默认配置即可；若企业对飞书项目进行了私有化部署或 VPC 部署，请将上述地址替换为对应的私有服务地址。<br><br><br> |
   |App ID |输入企业飞书应用的 App ID，请参见 [步骤三：获取应用凭证](https://docs.volcengine.com/docs/86681/2644263?lang=zh&TagIDs=2%2C484%2C400#Adx7HHar) 获取，用于标识当前接入应用。 |
   |App Secret |输入企业飞书应用的 App Secret，请参见 [步骤三：获取应用凭证](https://docs.volcengine.com/docs/86681/2644263?lang=zh&TagIDs=2%2C484%2C400#Adx7HHar) 获取，用于鉴权，页面中通常以掩码方式展示。 |
   |开启 Bot 对话 |开启后，您可以通过飞书机器人直接发送消息，使用 DeliveryAI 平台能力；在需求协作群中，平台 Bot 还支持接收`@`提及、在原消息线程中回复，并处理交互卡片回调，帮助您在群内持续补充信息、跟进处理进度并完成协作操作。 |

5. 单击“确定”按钮保存配置，单击飞书卡片右上角的开关，启用此配置。

6. 单击飞书卡片下方的“测试”按钮进行连通性测试，待页面提示成功后表明连接测试通过。
