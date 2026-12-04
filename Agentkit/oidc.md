本文以**火山引擎 Agent Identity** 与**阿里云 IDaaS** 为示例，指导**企业管理员**在 DeliveryAI 控制台完成两项关键的初始化配置——配置 OIDC 作为员工登录认证方式、配置回调信息，使企业员工能够登录 DeliveryAI 用户端。

## 前提条件

已开通 DeliveryAI 服务并具备企业管理员权限。

## 火山引擎 Agent Identity

### 步骤一：创建用户池

1. 登录[火山引擎智能体身份和权限管理平台](https://console.volcengine.com/identity)。

2. 在左侧导航栏，单击“用户身份管理”按钮。

3. 单击右下角的“新建用户池”按钮，配置用户池参数。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8a94085cab164c0c7a5c31b588daeb1c.png)

|配置项 |说明 |
|---|---|
|**用户池名称** |为您的用户池设置一个唯一的名称，例如 `my-app-users`。 |
|**描述** |简要描述该用户池的用途，例如“用于XX应用的内外部用户管理”。 |
|**用户池登录属性** |选择用户登录时可以使用的身份标识。<br><br><br>* 可选值：**用户名**、**手机号**、**邮箱**<br><br>* 默认值：**用户名、手机号**<br><br><br>> **注意**<br><br><br>> 此配置创建后不可修改。<br> |
|**用户池注册属性** |选择用户注册时必须提供的身份标识。<br><br><br>* 可选值：**用户名**、**手机号、邮箱、姓名、名、姓、中间名等**<br><br>* 默认值：**用户名、手机号** |
|**所属项目** |* 选择用户池所属的项目，用于资源隔离和管理。<br><br>* 可以从下拉列表中选择已有项目，或单击 **新建项目** 创建一个新项目。 |
|**标签** |* 为用户池添加标签，用于资源的分类和筛选。<br><br>* 单击**添加标签**可以新增一个键值对。<br><br>* 最多可添加 20 个标签。 |

4. 单击**确定**。

   系统将自动为您创建一个新的用户池，并生成专属的**用户池 ID**、**TRN ** 和 **OIDC 发现端点**。

### 步骤二：创建客户端

要让应用通过刚创建的用户池完成登录认证，您需要在该用户池下注册一个客户端。

1. 在返回的页面单击“新建客户端”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1b4d1c4cb69389dad147215a933d81bf.png)

2. 配置客户端基础信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_95cb8da332d4be22a0ed5678a0a9f1a5.png)

   |配置项 |说明 |
   |---|---|
   |**客户端名称** |为您的应用客户端设置一个描述性名称，如 `my-webapp-client`。 |
   |**客户端类型** |根据您的应用类型选择：<br><br>> **说明**<br><br><br>> 本场景（对接 DeliveryAI）下请选择 **Web 应用。**其他选项适用于不同的应用类型，不在本文档范围内。<br><br><br><br>* **Web 应用**：传统的服务端网站应用（如 Java、PHP）。<br><br>* **单页应用程序 (SPA)** ：前后端分离的应用（如 React、Vue）。<br><br>* **移动应用**：安装在手机或平板设备的原生应用（如 iOS、Android App）。<br><br>* **M2M (Machine\-to\-Machine)** ：没有用户交互的后台服务间调用（如定时任务、微服务）。 |
   |**允许回调 URIs** |* 用户成功登录并授权后，系统会将用户重定向到此地址。支持批量输入，每行一个，必须以 `http://` 或 `https://` 开头。<br><br>* 本步骤先留空，待完成步骤五后，将 DeliveryAI 提供的“登录 Callback 地址”回填至此处。 |
   |**启用开发模式** |是否开启开发模式，默认关闭。开启后，支持将用户重定向到 `https:// `以外的协议（如本地开发环境）。关闭时，仅允许 `https://`协议的重定向地址。 |

3. 单击“确定”按钮。

   系统将为您生成客户端 ID（Client ID）和客户端密钥（Client Secret）。您需要在 DeliveryAI 平台配置这两个参数作为客户端的身份标识和密钥。

   * 客户端 ID **：** 客户端身份的唯一标识符，用于在身份验证请求中标识客户端应用。

   * 客户端密钥：客户端身份的密钥，用于在身份验证请求中验证客户端身份。

### 步骤三：获取企业认证信息

1. 登录[火山引擎智能体身份和权限管理平台](https://console.volcengine.com/identity)。

2. 在左侧导航栏用户池切换下拉框中，选择步骤一创建的用户池（如：my\-app\-users）。

3. 单击“用户池信息”按钮，查看用户池信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8b2b0a1cdce839955d51582c21587cc5.png)

4. 复制“OIDC 发现端点 Discovery URL”，然后使用浏览器打开。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2b0bceb2f528edb8df1e54b9b8fc4f20.png)

5. 启用美观输出，获取 Issuer 信息，用于后续配置协议认证参数，以实现访问管理授权。

   > **说明**

   > **scopes_supported** 可用于配置授权范围。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_65cecb8e1140f9c48a9a00e4f2953d61.png)

### 步骤四：DeliveryAI 服务配置

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

3. 单击切换至“登录配置”页签。

4. 在“基础配置信息”区域右上角，单击“编辑”按钮。

5. 在“员工认证方式”页面，参考下表配置相关信息。

   |配置项 |说明 |
   |---|---|
   |选择协议 |配置企业员工访问控制信息，此处选择 **OIDC。**  |
   |OIDC 连接授权 |* Client ID：在身份提供商侧创建应用后自动生成的客户端唯一标识，用于标识当前应用。<br><br>* Client Secret：在身份提供商侧创建应用后生成的密钥，用于与身份提供商进行安全通信，需妥善保管，避免泄露。<br><br>* Issuer 地址：OIDC 身份提供商的唯一标识地址，系统将基于该地址自动发现授权端点、令牌端点及用户信息端点信息。<br><br>   > **说明**<br>   <br><br>   > 在身份提供商侧创建应用后，复制“ OIDC 发现端点 Discovery URL ”并在浏览器中打开，启用美观输出获取 Issuer 地址。<br>    |
   |授权范围 |* 登录授权过程中请求的用户信息范围，例如仅获取基础的身份信息，还是同时获取个人信息（如头像、昵称）、邮箱、电话号码等，**支持直接勾选或手动填写**。<br><br>* 通常包括以下取值：<br><br>   * openid：用户的唯一标识，用于确认当前用户是谁。<br><br>   * profile：用户的个人信息，例如头像、昵称、姓名等。<br><br>   * email：用户邮箱信息。<br><br>   * phone：用户电话号码。<br><br><br>> **注意**<br><br><br>> 该范围需与身份提供商支持的授权范围一致，具体请参考对应身份提供商的官方文档说明。<br><br><br><br>* 以下是一个配置效果示例：<br><br>   * 管理侧设置授权范围为`openid`、`profile`、`email`、`phone`：<br><br><br><br>![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_85adf592ef92f5579107dce6cfd55950.png)<br><br><br><br>   * 用户首次登录时，界面会提示以下权限请求信息：<br><br><br><br>![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_43c4f813886b87c85c2112bc2fae940f.png)<br><br><br> |
   |启用 PKCE |为授权码流程增加一层额外的安全保护。开启后，客户端（如移动应用）通过 PKCE 防止授权码被拦截，增强安全性。 |
   |唯一标识符策略 |根据企业主要使用的身份信息选择，导入员工信息时，系统将自动合并手机号或邮箱相同的账号。 |

6. 配置完成后单击“立即开通”按钮，完成员工认证方式配置操作。

### 步骤五：配置回调信息

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

   2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

   3. 单击切换至“登录配置”页签。

   4. 单击“登录 Callback 地址”后面的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_853b8594d5dded0729fe89fbec66a9dc.png)图标复制地址信息。

   5. 登录[火山引擎智能体身份和权限管理平台](https://console.volcengine.com/identity)，在左侧导航栏，选择“身份管理 \> 用户池”。

   6. 单击步骤一创建的用户池名称`my-app-users`，切换至客户端页签。

   7. 编辑步骤二创建的客户端信息，将复制的免登授权码跳转地址粘贴至“允许回调 URIs”，单击“确定”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7ef5b3626326e6b4ab5fba65ee323e86.png)

8. 返回 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

9. 选择“服务总览”，获取员工登录链接信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_40b8de2f1e817afdb6a5e249b571805d.png)

### 步骤六：（可选）导入用户信息

> **说明**

* > 导入用户信息不是必选步骤。您可以按实际管理需要选择是否导入员工信息，用于集中管理员工账号状态与权限。

* > 无论是否导入用户信息，员工需要至少完成一次登录，系统才会在“员工列表”中显示该员工的账号记录（即首次登录后才会出现新用户）。

   1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

   2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

   3. 单击切换至“员工列表”页签。

4. 单击“添加员工”按钮。

5. 在添加员工页面，导入用户信息。

      1. 在“唯一标识符策略”区域，选择匹配方式：邮箱匹配、手机号匹配或用户名匹配。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2a5e2a96887c6fe297bae70d0645c550.png)

   2. 单击“下载 CSV 模板”或“下载 XLSX 模板”，获取标准文件。

   3. 按照模板要求填写员工信息，然后将文件上传至窗口。

   4. 单击“下一步”按钮。

   5. 按页面提示核对预览数据，如有异常记录，根据页面提示修正或处理后，单击“下一步”。

   6. 查看导入结果，单击“完成”按钮，完成员工信息上传操作。

      > **说明**

      > 若存在导入失败的用户信息，请根据界面提示排查问题后重新导入。

6. 导入用户信息后请在用户管理页签下启用目标用户，待用户状态从“待激活”变为“正常”后，用户可正常使用 DeliveryAI。

   > **说明**

   > 若需要让用户成为空间管理员，请启用目标用户的“允许创建空间”开关。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_88a2e533c9ac6cc753a194c32d19ad92.png)

### 步骤七：发放员工登录地址

通过企业任意一种消息传递方式（飞书、邮件等），把“服务总览”中的员工登录链接发放给需要使用 DeliveryAI 的员工，企业员工可登录并使用 DeliveryAI。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_40b8de2f1e817afdb6a5e249b571805d.png)

## **阿里云 IDaaS 服务**

### 步骤一：创建 OIDC 应用

1. 登录[阿里云 IDaaS 控制台](https://yundun.console.aliyun.com/?p=idaas)，选择对应的 IDaaS 实例，单击操作列的访问控制台。

2. 在左侧导航树，选择“应用管理”，然后单击“添加应用”按钮。

3. 在标准协议页签下，添加 OIDC 应用 。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f1291d6458642570374d94e466e5e33e.png)

### 步骤二：获取企业认证信息

获取应用的凭证信息，用于启用 DeliveryAI 服务时配置相关协议认证方式。

* 在 OIDC 应用详情页的**通用配置**页签，获取客户端 ID**`client_id`**和客户端密钥**`client_secret`**。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d42f1cf9797488738cf8bb2c896791b7.png)

* 在 OIDC 应用详情页的**登录访问**页签，获取 Issuer 信息：

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8a0c21510da0f3d2f6d9b08e088ed429.png)

### 步骤三：DeliveryAI 服务配置

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

3. 单击切换至“登录配置”页签。

4. 在“基础配置信息”区域右上角，单击“编辑”按钮。

5. 在“员工认证方式”页面，参考下表配置相关信息。

   |配置项 |说明 |
   |---|---|
   |选择协议 |配置企业员工访问控制信息，此处选择 **OIDC。**  |
   |OIDC 连接授权 |配置企业系统权限所在的企业飞书应用信息，用于后续企业其他员工基于他们自己的飞书租户 SSO，登录并使用 DeliveryAI。<br><br><br>* Client ID：在身份提供商侧创建应用后自动生成的客户端唯一标识，用于标识当前应用。<br><br>* Client Secret：在身份提供商侧创建应用后生成的密钥，用于与身份提供商进行安全通信，需妥善保管，避免泄露。<br><br>* Issuer 地址：OIDC 身份提供商的唯一标识地址，系统将基于该地址自动发现授权端点、令牌端点及用户信息端点信息。 |
   |授权范围 |* 登录授权过程中请求的用户信息范围，例如仅获取基础的身份信息，还是同时获取个人信息（如头像、昵称）、邮箱、电话号码等，**支持直接勾选或手动填写**。<br><br>* 通常包括以下取值：<br><br>   * openid：用户的唯一标识，用于确认当前用户是谁。<br><br>   * profile：用户的个人信息，例如头像、昵称、姓名等。<br><br>   * email：用户邮箱信息。<br><br>   * phone：用户电话号码。<br><br><br>> **注意**<br><br><br>> 该范围需与身份提供商支持的授权范围一致，具体请参考对应身份提供商的官方文档说明。<br><br><br><br>* 以下是一个配置效果示例：<br><br>   * 管理侧设置授权范围为`openid`、`profile`、`email`、`phone`：<br><br><br><br>![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_85adf592ef92f5579107dce6cfd55950.png)<br><br><br><br>   * 用户首次登录时，界面会提示以下权限请求信息：<br><br><br><br>![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_43c4f813886b87c85c2112bc2fae940f.png)<br> |
   |启用 PKCE |为授权码流程增加一层额外的安全保护。开启后，客户端（如移动应用）通过 PKCE 防止授权码被拦截，增强安全性。 |
   |唯一标识符策略 |根据企业主要使用的身份信息选择，导入员工信息时，系统将自动合并手机号或邮箱相同的账号。 |

6. 配置完成后单击“立即开通”按钮，完成员工认证方式配置操作。

### 步骤四：配置回调信息

1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

   2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

   3. 单击切换至“登录配置”页签。

   4. 单击“登录 Callback 地址”后面的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_853b8594d5dded0729fe89fbec66a9dc.png)图标复制地址信息。

   5. 登录 [阿里云 IDaaS 控制台](https://yundun.console.aliyun.com/?p=idaas)，选择对应的 IDaaS 实例，单击操作列的“访问控制台”。

   6. 在左侧导航树，选择“应用管理”，然后单击目标应用名称。

   7. 在“登录访问 \> 单点登录”页签的应用配置信息处，修改登录 Redirect URI，填写复制的免登授权码跳转地址，单击“保存”按钮。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f9ba83d9608cf271d4db5776cc33f6f8.png)

8. 返回 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

9. 选择“服务总览”，获取员工登录链接信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_40b8de2f1e817afdb6a5e249b571805d.png)

### 步骤五：（可选）导入用户信息

> **说明**

* > 导入用户信息不是必选步骤。您可以按实际管理需要选择是否导入员工信息，用于集中管理员工账号状态与权限。

* > 无论是否导入用户信息，员工需要至少完成一次登录，系统才会在“员工列表”中显示该员工的账号记录（即首次登录后才会出现新用户）。

   1. 在 [AgentKit 控制台](https://console.volcengine.com/agentkit) 左侧导航树中，选择“DeliveryAI”。

   2. 在“DeliveryAI”页面，单击切换至“用户管理”页签。

   3. 单击切换至“员工列表”页签。

4. 单击“添加员工”按钮。

5. 在添加员工页面，导入用户信息。

      1. 在“唯一标识符策略”区域，选择匹配方式：邮箱匹配、手机号匹配或用户名匹配。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2a5e2a96887c6fe297bae70d0645c550.png)

   2. 单击“下载 CSV 模板”或“下载 XLSX 模板”，获取标准文件。

   3. 按照模板要求填写员工信息，然后将文件上传至窗口。

   4. 单击“下一步”按钮。

   5. 按页面提示核对预览数据，如有异常记录，根据页面提示修正或处理后，单击“下一步”。

   6. 查看导入结果，单击“完成”按钮，完成员工信息上传操作。

      > **说明**

      > 若存在导入失败的用户信息，请根据界面提示排查问题后重新导入。

6. 导入用户信息后请在用户管理页签下启用目标用户，待用户状态从“待激活”变为“正常”后，用户可正常使用 DeliveryAI。

   > **说明**

   > 若需要让用户成为空间管理员，请启用目标用户的“允许创建空间”开关。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_88a2e533c9ac6cc753a194c32d19ad92.png)

### 步骤六：发放员工登录地址

通过企业任意一种消息传递方式（飞书、邮件等），把“服务总览”中的员工登录链接发放给需要使用 DeliveryAI 的员工，企业员工可登录并使用 DeliveryAI。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_19627914ddf18ec0751a925e97b5d198.png)

###
