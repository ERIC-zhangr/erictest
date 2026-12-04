&nbsp;


本指南介绍如何配置身份凭据托管，使你的 Agent 能够代表当前登录用户，安全地访问支持 OAuth 2.0 的第三方服务（如查询 Google 天气、读取飞书文档、操作 GitHub 仓库）。本文以访问飞书开放平台为例，介绍如何配置 OAuth Client。

<span id="dvnDxqhl"></span>
## 前提条件


* 你已开通智能体身份和权限管理平台服务并完成授权。详情请参见[开通智能体身份和权限管理平台并完成授权](https://www.volcengine.com/docs/86848/2123358)。

* 你已在第三方开发者平台注册了应用，并获取了 `App ID` (Client ID) 和 `App Secret` (Client Secret)。


<span id="sJtnfdQu"></span>
## 步骤一 创建用户池

用户池是存放用户账号的容器。你的所有用户数据（用户名、密码、手机号等）都将存储在这里。


1. 登录[火山引擎智能体身份和权限管理平台](https://console.volcengine.com/identity)。

2. 在左侧导航栏，选择**用户池**。

3. 单击右上角的**新建用户池**。

4. 配置用户池参数。

   * **用户池名称**：输入易于识别的名称，例如 `my-web-app-pool`。

   * 其他参数可保持默认。

   <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/b46280bba4214b4a89437169ae385320) </span>

5. 单击**确定**。


<span id="HyGiXtpc"></span>
## 步骤二 **创建客户端**

为了让你的应用能够“连接”到刚才创建的用户池，你需要注册一个客户端。


1. 在返回的页面单击**新建客户端**。

   <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/042f4f175ea3409386ecba4a5ed8cd2d) </span>

2. 配置客户端基础信息。

   * **客户端名称**：`my-webapp-client`。

   * **客户端类型**：选择 **Web 应用**。

   * **授权回调 URL**：**关键配置**。这是用户登录成功后，Agent Identity 将用户送回你应用的地址。

      * 本地调试示例：`http://localhost:8000/callback`

      * 生产环境示例：`https://agent.com/auth/callback`

   <div data-tips="true" data-tips-type="warning" data-tips-is-title="true" data-wrapper-indent="1">注意   </div>
   

   <div data-tips="true" data-tips-type="warning" data-wrapper-indent="1">此处配置的 URL 必须与你代码中配置的 Redirect URI 完全一致（包括末尾的斜杠），否则会产生 <code>redirect_uri_mismatch</code> 错误。   </div>
   

   <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/16e1cfda8b1343a4bb4c7e24e798dc2f) </span>


<span id="Mza3iEUO"></span>
## **步骤三 创建用户**

创建一个测试账号，用于登录应用，验证流程。


1. 在返回的页面单击**新建用户**。

   <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/8f92c75b39e34c4db4a4f38f223938a3) </span>

2. 配置用户信息。

   * **用户名**：`testuser`。

   * **手机号**：`+86173********`。

   * **临时密码**：设置一个符合以下要求的密码。

      <div data-tips="true" data-tips-type="default" data-tips-is-title="true" data-wrapper-indent="2">说明      </div>
      

      * <div data-tips="true" data-tips-type="default" data-wrapper-indent="2">密码必须包含数字、特殊字符、大小写字母。      </div>
      

      * <div data-tips="true" data-tips-type="default" data-wrapper-indent="2">长度至少为 8 位。      </div>
      

   * **附加属性**：设置一个附加属性（例如姓、名）。

   * 点击 **确定**。

      <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/21360e5097b248e18bd3f900348c466f) </span>


<span id="QcJZjPi7"></span>
## 步骤四 配置 OAuth Client


1. 登录 [火山引擎智能体身份和权限管理平台](https://console.volcengine.com/identity)。

2. 在左侧导航栏，选择**身份凭据托管**。

3. 单击**新建**并选择**新建 OAuth Client**。

   <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/7cc43f18189648ae9e5c40fe9fd32009) </span>

4. 配置相关参数。

   * **提供商名称**：自定义一个易于识别的 ID，例如 `downstream-feishu-service`。

   * **提供商类型**：选择 **飞书**。

   * **Client ID / Client Secret**：填入你在飞书开放平台获取的应用凭证。

   * **权限范围**：填入你需要请求的权限列表（例如 `contact:user.base:readonly`），多个权限使用回车分隔。

   * **回调 URL**：**关键配置**。这是用户在完成提供商授权后，Agent Identity 将用户送回你应用的地址。

      * 本地调试示例：`http://localhost:8000/callback`

      * 生产环境示例：`https://agent.com/auth/callback`

5. 单击**确定**。


<span id="Xnm4GzvC"></span>
## 步骤五 回填回调地址

需要告诉第三方服务（飞书），允许它们将 Token 发送给 Agent Identity。


1. 在用户池列表，找到创建好的用户池。

2. 单击用户池名称，查看用户池详情。

3. 找到系统生成的 OIDC 登录回调地址。

   <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/dcad4f5e17034beaaf6dafb1b6324a8c) </span>

4. 复制这个地址。

5. 登录飞书开放平台，选择进入需要配置重定向 URL 的应用详情页。

6. 找到**开发配置 \> 安全设置**，将刚才复制的地址填入重定向 URL 中。

   <span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/10131b28333844d88af9f042ca126ad8) </span>


<span id="REUOIHhs"></span>
## 验证配置效果

当 Agent 需要调用飞书开放平台的 API 时，它向智能体身份和权限管理平台请求一个访问凭据。


* **首次调用**：智能体身份和权限管理平台检测到没有该用户的有效授权，会返回一个重定向 URL。智能体的前端需将用户重定向到此 URL，用户将在页面上登录并授权。授权成功后，智能体身份和权限管理平台会安全地保存 Refresh Token。

* **后续调用**：智能体再次请求访问凭据时，智能体身份和权限管理平台会利用已保存的 Refresh Token，在后台静默地为用户获取一个新的 Access Token，并返回给智能体。智能体即可用此令牌去调用飞书，整个过程对用户透明。


<span id="Btu0ipsU"></span>
## **查看与撤销授权**


* 你可以查看托管的凭据，但无法直接看到用户的 Refresh Token。

* 如果需要撤销用户对该智能体的授权，你可以删除对应的出站凭据托管配置，或在下游服务中撤销授权。




