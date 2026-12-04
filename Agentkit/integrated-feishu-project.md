将 DeliveryAI 与“飞书项目”连接，用于读取项目空间、业务线、工作项等需求数据，并接收飞书项目事件回调。

## 前提条件

* 已开通 DeliveryAI 服务，具体操作请参见[开通服务](https://docs.volcengine.com/docs/86681/2624343)。

* 已具备飞书项目企业管理权限，可创建企业插件，并可在目标项目中安装插件。

* 在 [AgentKit控制台](https://console.volcengine.com/agentkit) 中获取 DeliveryAI 平台提供的飞书项目的 **Webhook 地址**信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d094f590ea0fe14e7eae0ce77b930db7.png)

## 在飞书项目创建并配置插件

### 步骤一：创建飞书项目插件

1. 登录[飞书项目开放平台](https://project.feishu.cn/openapp/home)，单击“创建插件”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a40c730b1fda7b1a1f66663f8b33ac28.png)

2. 配置插件名称及图标信息，单击“创建”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_304ce1cd18a290cf2ce11668d86c7deb.png)

3. 复制并保存 Plugin ID 和 Plugin Secret，后续在 DeliveryAI 平台配置企业集成时将会用到。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8824275e664b259ecbb503a9148e8675.png)

4. 在“基本信息”中，配置图标、插件名称、插件短描述、插件分类及插件详情等信息，完成创建操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bc3435d7e01f2a2c596fc5414c89fd82.png)

### 步骤二：添加插件构成

1. （可选）在[飞书项目开放平台](https://project.feishu.cn/openapp/home)，单击进入已创建的插件（本例中名为“DeliveryAI\-plug”），如果您已在插件开发页面，请跳过此步骤。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cde8049e3f71c22fbf910f8195a30bfb.png)

2. 在左侧目录树选择“开发 \> 插件功能”，单击页面右上角的“添加构成”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_55f165381ad64cd9005207758fb8780e.png)

3. 在“添加构成”页面的左侧目录树选择“事件 \> 监听事件”，单击“下一步”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5b16c0da01a4e6febafbf681082e6666.png)

4. 参考以下表格，配置监听事件参数。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c76fe213c6e9fbfd8e17a3cd457bf378.png)

   |**参数** |**说明** |
   |---|---|
   |工作项类型 |选择全部。 |
   |监听事件类型 |在下拉列表中勾选全部选项。 |
   |回调接口 |粘贴从 DeliveryAI 平台复制的回调地址信息。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_73dc29636ede92bb3ea6e4b7d0251ef1.png) |
   |回调 token |飞书平台提供的回调 token，请复制并妥善保存，后续在DeliveryAI平台配置企业集成时将会用到。 |

5. 单击“确认”按钮，完成监听事件的配置操作。

### 步骤三：管理插件权限并发布

1. （可选）在[飞书项目开放平台](https://project.feishu.cn/openapp/home)，单击进入已创建的插件（本例中名为“DeliveryAI\-plug”），如果您已在插件开发页面，请跳过此步骤。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cde8049e3f71c22fbf910f8195a30bfb.png)

2. 在左侧目录树选择“开发 \> 权限管理”。

3. 按照权限最小化原则，选择所需的权限（**用户**、**空间**、**工作项实例**和**配置**中的八项权限）。

   1. 在“用户”页签下，勾选**获取用户信息（跨空间）** 、**更新用户信息**权限。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c644f8552d1f3199caa60b41a825e7cc.png)

   2. 在“空间”页签下，勾选**获取空间信息（跨空间）** 权限。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2e70b79e2d1d77c04fd2bf45ad09db67.png)

   3. 在“工作项实例”页签下，勾选**获取工作项实例信息、更新工作项实例数据、删除工作项实例数据**权限。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_927497671439db2472cdc99e4c4c9a66.png)

   4. 在“配置”页签下，勾选**获取空间下的基础配置、获取空间下的高级配置，** 单击右上角的“批量获取”按钮开通权限 **。**

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b7f1f8adc4fe47992eb2be0cc35614fe.png)

4. 在左侧目录树选择“发布 \> 插件发布”，单击“创建版本”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_fbd5c90fa7d6501501cd46090680f297.png)

5. 配置版本参数后，单击“确定”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_fa95e579fdd77b765e2382c5807a9948.png)

6. 单击目标版本的“申请发布”按钮，完成发布操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_adbfcf2c199ef9ab779b71d46180f4db.png)

7. 单击打开“启用 MCP Server”的开关，复制 MCP Server 地址并妥善保存，后续在DeliveryAI平台配置企业集成时将会用到。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_26e68e474e59c23b59c5c2d2b8e88216.png)

## 配置企业集成

1. 在[AgentKit控制台](https://console.volcengine.com/agentkit)左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“企业集成”页签。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_54e43876ede3c0ecee7bad3dff149cc9.png)

3. 在企业集成页签中单击“飞书项目”卡片右下角的“配置”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_71a33d05403460750c2f9d925c2d422c.png)

4. 参考下表配置参数。

   |**参数** |**说明** |
   |---|---|
   |服务地址 |飞书项目服务地址，用于连接飞书项目服务，默认为`https://project.feishu.cn`。<br><br>> **注意**<br><br><br>> 若企业使用飞书项目的公有云 SaaS 版本，保持默认配置即可；若企业对飞书项目进行了私有化部署或 VPC 部署，请将上述地址替换为对应的私有服务地址。<br> |
   |API Endpoint |飞书项目服务 API 地址。用于 DeliveryAI 调用飞书项目接口，默认为`https://project.feishu.cn`。<br><br>> **注意**<br><br><br>> 若企业使用飞书项目的公有云 SaaS 版本，保持默认配置即可；若企业对飞书项目进行了私有化部署或 VPC 部署，请将上替换为对应的私有服务 API 地址。<br> |
   |Plugin ID |飞书项目中企业插件的 ID，请参见[步骤一：创建飞书项目插件](https://docs.volcengine.com/docs/86681/2628943?lang=zh&TagIDs=2%2C484%2C400#tcZtFRCS)获取，用于标识当前接入插件。 |
   |Plugin Secret |飞书项目中企业插件的密钥，请参见[步骤一：创建飞书项目插件](https://docs.volcengine.com/docs/86681/2628943?lang=zh&TagIDs=2%2C484%2C400#tcZtFRCS)获取，用于服务端鉴权，页面中通常以掩码方式展示。 |
   |MCP URL |飞书项目中 MCP URL，请参见[步骤三：管理插件权限并发布](https://docs.volcengine.com/docs/86681/2628943?lang=zh&TagIDs=2%2C484%2C400#tcZtFRCS)获取，示例：<br><br>`https://project.feishu.cn/mcp_server/v1?mcpKey=m-xxxx-xxxx-xxxx-xxxx&userKey={user_key}`。 |
   |Webhook Token |飞书项目Webhook Token，用于飞书项目事件触发的 Webhook 通知校验。请参见[步骤二：添加插件构成](https://docs.volcengine.com/docs/86681/2628943?lang=zh&TagIDs=2%2C484%2C400#tcZtFRCS)获取。 |

5. 单击“确定”按钮保存配置，单击飞书项目卡片右上角的开关，启用此配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5c94905f4fb0bcef52610e04a022147d.png)

6. 单击飞书项目卡片下方的“测试”按钮进行连通性测试，待页面提示成功后表明连接测试通过。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3a46982483d63c2e69d7a4fc7ec272d0.png)
