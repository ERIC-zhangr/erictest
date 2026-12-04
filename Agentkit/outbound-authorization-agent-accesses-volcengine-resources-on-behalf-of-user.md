如果你的 Agent 需要访问火山引擎的云资源，可以通过智能体身份和权限管理平台为其配置一个专属的 IAM 角色，以实现对相关服务的安全调用授权。

## 前提条件

你已开通智能体身份和权限管理平台服务并完成授权。详情请参见[开通智能体身份和权限管理平台并完成授权](https://docs.volcengine.com/docs/86848/2123358)。

## Agent Identity 配置

你需要在智能体身份和权限管理平台控制台完成用户池、客户端和用户的创建。

### 步骤一 创建用户池

用户池是存放用户账号的容器。你的所有用户数据（用户名、密码、手机号等）都将存储在这里。

1. 登录[火山引擎智能体身份和权限管理平台](https://console.volcengine.com/identity)。

2. 在左侧导航栏，选择**用户池**。

3. 单击右上角的**新建用户池**。

4. 配置用户池参数。

   * **用户池名称**：输入易于识别的名称，例如 `my-web-app-pool`。

   * 其他参数可保持默认。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/b46280bba4214b4a89437169ae385320)

5. 单击**确定**。

### 步骤二 **创建客户端**

为了让你的应用能够“连接”到刚才创建的用户池，你需要注册一个客户端。

1. 在返回的页面单击**新建客户端**。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/042f4f175ea3409386ecba4a5ed8cd2d)

2. 配置客户端基础信息。

   * **客户端名称**：`my-webapp-client`。

   * **客户端类型**：选择 **Web 应用**。

   * **授权回调 URL**：**关键配置**。这是用户登录成功后，Agent Identity 将用户送回你应用的地址。

      * 本地调试示例：`http://localhost:8000/callback`

      * 生产环境示例：`https://agent.com/auth/callback`

   > **注意**

   > 此处配置的 URL 必须与你代码中配置的 Redirect URI 完全一致（包括末尾的斜杠），否则会产生 `redirect_uri_mismatch` 错误。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/16e1cfda8b1343a4bb4c7e24e798dc2f)

### **步骤三 创建用户**

创建一个测试账号，用于登录应用，验证流程。

1. 在返回的页面单击**新建用户**。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/8f92c75b39e34c4db4a4f38f223938a3)

2. 配置用户信息。

   * **用户名**：`testuser`。

   * **手机号**：`+86173********`。

   * **临时密码**：设置一个符合以下要求的密码。

      > **说明**

      * > 密码必须包含数字、特殊字符、大小写字母。

      * > 长度至少为 8 位。

   * **附加属性**：设置一个附加属性（例如姓、名）。

   * 点击 **确定**。

      ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/21360e5097b248e18bd3f900348c466f)

## 访问控制配置

访问控制主要涉及子账号创建和角色创建。

### 步骤一 创建火山引擎子账号并完成授权

1. 登录[火山引擎IAM控制台](https://console.volcengine.com/iam/overview/)。

2. 在页面左侧，选择**身份管理\>用户**。

3. 单击**新建用户**，选择**通过用户名创建**。

   ![图片](https://p9-arcosite.byteimg.com/tos-cn-i-goo7wpa0wc/69dc25f473624f258f0a11f7ca732327~tplv-goo7wpa0wc-image.image)

4. 配置用户基本信息。

   * 在**信息填写**栏填写**用户名**，其他信息为选填。

   * 在**登录设置**栏勾选**编程访问**，并设置**允许用户管理自己的 API 密钥**。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/b26e03e7d5eb4dafad60766fab0e7f18)

5. 单击**下一步**，选择直接添加权限，并勾选`AdministratorAccess`。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/1d45e48ecb9b4db99b69f02464c525b8)

6. 单击**下一步**，确认并保存配置。

7. 在用户列表选择创建的用户，单击**管理**。

8. 选择**密钥**，并开启**Secret Access Key**。

   ![图片](https://p9-arcosite.byteimg.com/tos-cn-i-goo7wpa0wc/73bb8307e6d644f29516696cef184d6a~tplv-goo7wpa0wc-image.image)

9. 单击对应内容即可复制 Access Key ID 和 Secret Access Key。

### 步骤二 配置 IAM 角色

为了让 Agent 能够安全地访问其他云资源，我们需要创建一个 IAM 角色并授予其适当的权限。

1. 登录[火山引擎IAM控制台](https://console.volcengine.com/iam/overview/)。

2. 在页面左侧，选择**角色管理**。

3. 单击**添加角色**，参考以下配置。

   * 选择信任身份：账号。

   * 选择身份：当前账号。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/05ab3f3ab19d4fbb846e6c61c9c2665f)

4. 单击**下一步，设置角色名。**

5. 单击**下一步**，搜索策略`IDReadOnlyAccess`并勾选，作用范围设置为**全局**。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/0c5897d849a047aea36cc4c9a14f3cce)

6. 单击**提交**。

7. 在角色列表单击创建的角色名称，查看详情。

8. 复制角色 TRN 信息。

   ![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/dfb029da4107411198b350902f735814)

## 集成配置

1. 在 Agent Identity 控制台或访问控制控制台获取以下信息，并将它们映射到你的环境配置文件中：

   |环境变量 |说明 |获取方式 |
   |---|---|---|
   |`OAUTH2_AUTHORIZATION_URL` |OAuth 2.0 授权地址，形如<br><br>`https://auth.id.cn-beijing.volces.com/userpool/<user-pool-id>/authorize` |Agent Identity 控制台 \> 用户池详情页<br><br>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/1bc8d7ea63554de0a9c9086f8ba9831f)<br><br> |
   |`OAUTH2_TOKEN_URL` |OAuth 2.0 令牌地址，形如<br><br>`https://auth.id.cn-beijing.volces.com/userpool/<user-pool-id>/oauth/token` ||
   |`OAUTH2_USERINFO_URL` |OAuth 2.0 用户信息地址，形如`https://auth.id.cn-beijing.volces.com/userpool/<user-pool-id>/userinfo` ||
   |`OAUTH2_CLIENT_ID` |客户端 ID |Agent Identity 控制台 \> 用户池 \> 客户端详情页<br><br>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/4dcc807a51c44ef48362dbb138a0e17f) |
   |`OAUTH2_CLIENT_SECRET` |客户端密钥 |Agent Identity 控制台 \> 用户池 \> 客户端详情页<br><br>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/8895ad970afe4847ae7bdc4303640742) |
   |`AGENT_ROLE_TRN` |Agent使用的 IAM 角色 TRN |IAM 控制台 \> 角色详情页<br><br>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/dfb029da4107411198b350902f735814) |
   |`VOLCENGINE_ACCESS_KEY` |火山引擎 Access Key |IAM 控制台 \> 用户详情页<br><br>![图片](https://p9-arcosite.byteimg.com/tos-cn-i-goo7wpa0wc/73bb8307e6d644f29516696cef184d6a~tplv-goo7wpa0wc-image.image) |
   |`VOLCENGINE_SECRET_KEY` |火山引擎 Secret Key ||

2. 应用相关配置并启动你的 Agent。

## 验证配置效果

当 Agent 需要调用火山引擎的 API 时，它向智能体身份和权限管理平台请求一个访问凭据。

* **首次调用**：智能体身份和权限管理平台检测到没有该用户的有效授权，会返回一个重定向 URL。Agent 的前端需将用户重定向到此 URL，用户将在页面上登录并授权。授权成功后，智能体身份和权限管理平台会安全地保存 Refresh Token。

* **后续调用**：Agent 再次请求访问凭据时，智能体身份和权限管理平台会利用已保存的 Refresh Token，在后台静默地为用户获取一个新的 Access Token，并返回给 Agent。Agent 即可用此令牌去调用火山引擎资源。
