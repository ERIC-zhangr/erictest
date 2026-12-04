&nbsp;


本文档将指导你如何通过智能体身份和权限管理平台快速为你的 Agent 集成标准的安全登录功能。

<span id="xuyvxaIB"></span>
## **场景说明**

假设你开发了一个 Agent，你希望用户不必单独注册账号，而是使用智能体身份和权限管理平台托管的账号体系进行登录。配置完成后，你的 Agent 将获得“验证用户身份（Authentication）”的能力。

<span id="ohztLIb9"></span>
## 前提条件


* 你已开通 Agent Identity 服务并完成授权。详情请参见[开通智能体身份和权限管理平台并完成授权](https://www.volcengine.com/docs/86848/2123358)。

* 你拥有一个正在开发的 Agent 服务。


<span id="fqderzSy"></span>
## 流程说明

<img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHhtbG5zOnhsaW5rPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hsaW5rIiB2ZXJzaW9uPSIxLjEiIHdpZHRoPSI3MjVweCIgaGVpZ2h0PSI2NXB4IiB2aWV3Qm94PSItMC41IC0wLjUgNzI1IDY1Ij48ZGVmcy8+PGc+PHBhdGggZD0iTSAxMjIgMzIgTCAxOTUuNjMgMzIiIGZpbGw9Im5vbmUiIHN0cm9rZT0iIzAwN2ZmZiIgc3Ryb2tlLW1pdGVybGltaXQ9IjEwIiBwb2ludGVyLWV2ZW50cz0ic3Ryb2tlIi8+PHBhdGggZD0iTSAyMDAuODggMzIgTCAxOTMuODggMzUuNSBMIDE5NS42MyAzMiBMIDE5My44OCAyOC41IFoiIGZpbGw9IiMwMDdmZmYiIHN0cm9rZT0iIzAwN2ZmZiIgc3Ryb2tlLW1pdGVybGltaXQ9IjEwIiBwb2ludGVyLWV2ZW50cz0iYWxsIi8+PHJlY3QgeD0iMiIgeT0iMiIgd2lkdGg9IjEyMCIgaGVpZ2h0PSI2MCIgcng9IjkiIHJ5PSI5IiBmaWxsPSIjMDA3ZmZmIiBzdHJva2U9Im5vbmUiIHBvaW50ZXItZXZlbnRzPSJhbGwiLz48ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMC41IC0wLjUpIj48Zm9yZWlnbk9iamVjdCBzdHlsZT0ib3ZlcmZsb3c6IHZpc2libGU7IHRleHQtYWxpZ246IGxlZnQ7IiBwb2ludGVyLWV2ZW50cz0ibm9uZSIgd2lkdGg9IjEwMCUiIGhlaWdodD0iMTAwJSI+PGRpdiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IGZsZXg7IGFsaWduLWl0ZW1zOiB1bnNhZmUgY2VudGVyOyBqdXN0aWZ5LWNvbnRlbnQ6IHVuc2FmZSBjZW50ZXI7IHdpZHRoOiAxMThweDsgaGVpZ2h0OiAxcHg7IHBhZGRpbmctdG9wOiAzMnB4OyBtYXJnaW4tbGVmdDogM3B4OyI+PGRpdiBzdHlsZT0iYm94LXNpemluZzogYm9yZGVyLWJveDsgZm9udC1zaXplOiAwOyB0ZXh0LWFsaWduOiBjZW50ZXI7ICI+PGRpdiBzdHlsZT0iZGlzcGxheTogaW5saW5lLWJsb2NrOyBmb250LXNpemU6IDEycHg7IGZvbnQtZmFtaWx5OiBIZWx2ZXRpY2E7IGNvbG9yOiAjMDAwMDAwOyBsaW5lLWhlaWdodDogMS4yOyBwb2ludGVyLWV2ZW50czogYWxsOyB3aGl0ZS1zcGFjZTogbm9ybWFsOyB3b3JkLXdyYXA6IG5vcm1hbDsgIj48Zm9udCBjb2xvcj0iI2ZmZmZmZiIgc3R5bGU9ImZvbnQtc2l6ZToxNnB4Ij7liJvlu7rnlKjmiLfmsaA8L2ZvbnQ+PC9kaXY+PC9kaXY+PC9kaXY+PC9mb3JlaWduT2JqZWN0PjwvZz48cGF0aCBkPSJNIDMyMiAzMiBMIDM5NS42MyAzMiIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjMDA3ZmZmIiBzdHJva2UtbWl0ZXJsaW1pdD0iMTAiIHBvaW50ZXItZXZlbnRzPSJzdHJva2UiLz48cGF0aCBkPSJNIDQwMC44OCAzMiBMIDM5My44OCAzNS41IEwgMzk1LjYzIDMyIEwgMzkzLjg4IDI4LjUgWiIgZmlsbD0iIzAwN2ZmZiIgc3Ryb2tlPSIjMDA3ZmZmIiBzdHJva2UtbWl0ZXJsaW1pdD0iMTAiIHBvaW50ZXItZXZlbnRzPSJhbGwiLz48cmVjdCB4PSIyMDIiIHk9IjIiIHdpZHRoPSIxMjAiIGhlaWdodD0iNjAiIHJ4PSI5IiByeT0iOSIgZmlsbD0iIzAwN2ZmZiIgc3Ryb2tlPSJub25lIiBwb2ludGVyLWV2ZW50cz0iYWxsIi8+PGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTAuNSAtMC41KSI+PGZvcmVpZ25PYmplY3Qgc3R5bGU9Im92ZXJmbG93OiB2aXNpYmxlOyB0ZXh0LWFsaWduOiBsZWZ0OyIgcG9pbnRlci1ldmVudHM9Im5vbmUiIHdpZHRoPSIxMDAlIiBoZWlnaHQ9IjEwMCUiPjxkaXYgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzE5OTkveGh0bWwiIHN0eWxlPSJkaXNwbGF5OiBmbGV4OyBhbGlnbi1pdGVtczogdW5zYWZlIGNlbnRlcjsganVzdGlmeS1jb250ZW50OiB1bnNhZmUgY2VudGVyOyB3aWR0aDogMTE4cHg7IGhlaWdodDogMXB4OyBwYWRkaW5nLXRvcDogMzJweDsgbWFyZ2luLWxlZnQ6IDIwM3B4OyI+PGRpdiBzdHlsZT0iYm94LXNpemluZzogYm9yZGVyLWJveDsgZm9udC1zaXplOiAwOyB0ZXh0LWFsaWduOiBjZW50ZXI7ICI+PGRpdiBzdHlsZT0iZGlzcGxheTogaW5saW5lLWJsb2NrOyBmb250LXNpemU6IDEycHg7IGZvbnQtZmFtaWx5OiBIZWx2ZXRpY2E7IGNvbG9yOiAjMDAwMDAwOyBsaW5lLWhlaWdodDogMS4yOyBwb2ludGVyLWV2ZW50czogYWxsOyB3aGl0ZS1zcGFjZTogbm9ybWFsOyB3b3JkLXdyYXA6IG5vcm1hbDsgIj48Zm9udCBjb2xvcj0iI2ZmZmZmZiI+PHNwYW4gc3R5bGU9ImZvbnQtc2l6ZToxNnB4Ij7liJvlu7rlrqLmiLfnq688L3NwYW4+PC9mb250PjwvZGl2PjwvZGl2PjwvZGl2PjwvZm9yZWlnbk9iamVjdD48L2c+PHBhdGggZD0iTSA1MjIgMzIgTCA1OTUuNjMgMzIiIGZpbGw9Im5vbmUiIHN0cm9rZT0iIzAwN2ZmZiIgc3Ryb2tlLW1pdGVybGltaXQ9IjEwIiBwb2ludGVyLWV2ZW50cz0ic3Ryb2tlIi8+PHBhdGggZD0iTSA2MDAuODggMzIgTCA1OTMuODggMzUuNSBMIDU5NS42MyAzMiBMIDU5My44OCAyOC41IFoiIGZpbGw9IiMwMDdmZmYiIHN0cm9rZT0iIzAwN2ZmZiIgc3Ryb2tlLW1pdGVybGltaXQ9IjEwIiBwb2ludGVyLWV2ZW50cz0iYWxsIi8+PHJlY3QgeD0iNDAyIiB5PSIyIiB3aWR0aD0iMTIwIiBoZWlnaHQ9IjYwIiByeD0iOSIgcnk9IjkiIGZpbGw9IiMwMDdmZmYiIHN0cm9rZT0ibm9uZSIgcG9pbnRlci1ldmVudHM9ImFsbCIvPjxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKC0wLjUgLTAuNSkiPjxmb3JlaWduT2JqZWN0IHN0eWxlPSJvdmVyZmxvdzogdmlzaWJsZTsgdGV4dC1hbGlnbjogbGVmdDsiIHBvaW50ZXItZXZlbnRzPSJub25lIiB3aWR0aD0iMTAwJSIgaGVpZ2h0PSIxMDAlIj48ZGl2IHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8xOTk5L3hodG1sIiBzdHlsZT0iZGlzcGxheTogZmxleDsgYWxpZ24taXRlbXM6IHVuc2FmZSBjZW50ZXI7IGp1c3RpZnktY29udGVudDogdW5zYWZlIGNlbnRlcjsgd2lkdGg6IDExOHB4OyBoZWlnaHQ6IDFweDsgcGFkZGluZy10b3A6IDMycHg7IG1hcmdpbi1sZWZ0OiA0MDNweDsiPjxkaXYgc3R5bGU9ImJveC1zaXppbmc6IGJvcmRlci1ib3g7IGZvbnQtc2l6ZTogMDsgdGV4dC1hbGlnbjogY2VudGVyOyAiPjxkaXYgc3R5bGU9ImRpc3BsYXk6IGlubGluZS1ibG9jazsgZm9udC1zaXplOiAxMnB4OyBmb250LWZhbWlseTogSGVsdmV0aWNhOyBjb2xvcjogIzAwMDAwMDsgbGluZS1oZWlnaHQ6IDEuMjsgcG9pbnRlci1ldmVudHM6IGFsbDsgd2hpdGUtc3BhY2U6IG5vcm1hbDsgd29yZC13cmFwOiBub3JtYWw7ICI+PGZvbnQgY29sb3I9IiNmZmZmZmYiPjxzcGFuIHN0eWxlPSJmb250LXNpemU6MTZweCI+5Yib5bu655So5oi3PC9zcGFuPjwvZm9udD48L2Rpdj48L2Rpdj48L2Rpdj48L2ZvcmVpZ25PYmplY3Q+PC9nPjxyZWN0IHg9IjYwMiIgeT0iMiIgd2lkdGg9IjEyMCIgaGVpZ2h0PSI2MCIgcng9IjkiIHJ5PSI5IiBmaWxsPSIjMDA3ZmZmIiBzdHJva2U9Im5vbmUiIHBvaW50ZXItZXZlbnRzPSJhbGwiLz48ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMC41IC0wLjUpIj48Zm9yZWlnbk9iamVjdCBzdHlsZT0ib3ZlcmZsb3c6IHZpc2libGU7IHRleHQtYWxpZ246IGxlZnQ7IiBwb2ludGVyLWV2ZW50cz0ibm9uZSIgd2lkdGg9IjEwMCUiIGhlaWdodD0iMTAwJSI+PGRpdiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMTk5OS94aHRtbCIgc3R5bGU9ImRpc3BsYXk6IGZsZXg7IGFsaWduLWl0ZW1zOiB1bnNhZmUgY2VudGVyOyBqdXN0aWZ5LWNvbnRlbnQ6IHVuc2FmZSBjZW50ZXI7IHdpZHRoOiAxMThweDsgaGVpZ2h0OiAxcHg7IHBhZGRpbmctdG9wOiAzMnB4OyBtYXJnaW4tbGVmdDogNjAzcHg7Ij48ZGl2IHN0eWxlPSJib3gtc2l6aW5nOiBib3JkZXItYm94OyBmb250LXNpemU6IDA7IHRleHQtYWxpZ246IGNlbnRlcjsgIj48ZGl2IHN0eWxlPSJkaXNwbGF5OiBpbmxpbmUtYmxvY2s7IGZvbnQtc2l6ZTogMTJweDsgZm9udC1mYW1pbHk6IEhlbHZldGljYTsgY29sb3I6ICMwMDAwMDA7IGxpbmUtaGVpZ2h0OiAxLjI7IHBvaW50ZXItZXZlbnRzOiBhbGw7IHdoaXRlLXNwYWNlOiBub3JtYWw7IHdvcmQtd3JhcDogbm9ybWFsOyAiPjxmb250IGNvbG9yPSIjZmZmZmZmIj48c3BhbiBzdHlsZT0iZm9udC1zaXplOjE2cHgiPumbhuaIkOmFjee9rjwvc3Bhbj48L2ZvbnQ+PC9kaXY+PC9kaXY+PC9kaXY+PC9mb3JlaWduT2JqZWN0PjwvZz48L2c+PC9zdmc+" />

<span id="MO8rwEIJ"></span>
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


<span id="V691dGUp"></span>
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

3. 单击**确定**。


<span id="cOF9BwOe"></span>
## **步骤三 创建用户**

在集成代码之前，创建一个测试账号以验证流程。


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


<span id="abAoQzzS"></span>
## **步骤四 在应用中集成配置**

回到你的 Agent 代码中。Agent Identity 兼容标准的 **OIDC** 协议，你可以使用任何语言的 OIDC 客户端库（如 Python 的 `authlib`，Node.js 的 `openid-client`）进行集成。

<span id="uHItrIaY"></span>
### 获取参数配置

在 Agent Identity 用户池详情页或客户端详情页获取以下信息，并将它们映射到你的 OIDC 配置文件中：


|控制台字段 |代码配置参数 |说明 |
|---|---|---|
|**OIDC 发现端点**<br><br><span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/373ac580ba4a411f809de5637ded2d8e) </span> |`ISSUER_URL` / `AUTHORITY` |身份服务的根地址 (Base URL) |
|**客户端 ID**<br><br><span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/4dcc807a51c44ef48362dbb138a0e17f) </span> |`CLIENT_ID` |应用的公开唯一标识 |
|**客户端密钥**<br><br><span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/8895ad970afe4847ae7bdc4303640742) </span> |`CLIENT_SECRET` |**安全敏感**。请仅在后端使用，勿暴露在前端 |
|**授权回调 URL**<br><br><span>![图片](https://p9-arcosite.byteimg.com/obj/tos-cn-i-goo7wpa0wc/eba9f02eb4a34da1b762f3741b3ec084) </span> |`REDIRECT_URI` |必须与步骤二中填写的地址一致。 |


<span id="gRkUwDaQ"></span>
### 示例代码

```JSON
{
  "oidc_issuer": "https://identity.volcengine.com/oidc/...",  // 从发现端点获取
  "client_id": "cli_xxxxxxxxxxxx",                            // 客户端ID
  "client_secret": "secret_xxxxxxxxxxxx",                     // 客户端密钥
  "redirect_uri": "http://localhost:8000/callback",           // 授权回调 URL
  "scopes": ["openid"]                                       // 建议申请的权限范围
}
```


<span id="TAggGfcJ"></span>
## 验证配置效果


1. 启动你的 Agent 服务。

2. 单击登录，应用应将浏览器重定向到智能体身份和权限管理平台的统一登录页。

3. 输入**步骤三**中创建的 `testuser` 账号和密码。

4. 登录成功后，页面将自动跳转回你的 `Redirect URI`，并携带授权码。

5. 你的后端服务将自动交换 Code 获取 Token，并完成用户登录。




