**AgentKit ** 对接火山引擎 [日志服务TLS](https://www.volcengine.com/docs/6470/73638)，为您提供统一的日志管理能力。启用日志服务后，您可直接在 **AgentKit 控制台**查看各类资源的运行日志，帮助定位调用异常，支撑故障排查与业务运行分析。

## 费用说明

开启日志能力后，平台会自动开通日志服务（TLS）。日志服务将按照 TLS 产品计费规则产生费用，使用前请务必查阅确认计费相关说明，详细计费规则请参见 [日志服务计费概述](https://docs.volcengine.com/docs/6470/1215813?lang=zh)。

## 使用说明

支持使用日志服务的资源：智能体运行时、工具、MCP 服务、网关实例、模型服务。

## 开启日志

### 新建资源时开启日志

创建资源的同时完成日志服务配置，资源上线后即可生成并投递运行日志。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择目标资源/组件，例如“智能体运行时”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_db660658fe37fc212729ce1a64467eaa.png)

3. 进入对应资源的创建页面，按需完成日志（观测服务或日志服务）开启操作。

   |资源项 |开启操作 |相关文档 |
   |---|---|---|
   |智能体运行时 |在创建**智能体运行时**、**沙箱模板**资源时，在其创建页面的**高级配置\-观测服务**区域，勾选“启用”，即可开启相关资源的日志。<br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_489afadf40333c3bd3e7515c4e6b54a3.png)<br><br>> **说明**<br><br><br>> 沙箱模板类型为 **OpenClaw** 时，暂不支持开启观测服务（沙箱模板日志）。<br> |[创建智能体运行时](https://www.volcengine.com/docs/86681/1844831) |
   |沙箱模板 ||[创建沙箱模板](https://www.volcengine.com/docs/86681/1847934) |
   |MCP 服务 |在创建 ** MCP 服务**资源时，在其创建页面的**高级配置\-日志服务**区域，勾选“启用”，即可开启相关资源的日志。<br><br>> **说明**<br><br><br>> MCP 服务仅在创建方式为**部署 MCP 服务**时，支持开启日志服务功能。<br><br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_73e9a12a7c295d7f32b8f9b336fb5fc0.png) |[创建MCP服务](https://www.volcengine.com/docs/86681/1844857) |
   |网关实例 |在创建网关实例资源时，在其创建页面的**观测配置\-日志服务**区域，勾选“启用”，即可开启相关资源的日志。<br><br>> **说明**<br><br><br>> **模型服务**本身不支持直接开启日志，**需通过其所关联的网关实例开启日志服务**，网关开启后即可采集模型服务相关运行日志。<br><br><br>![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4ca6ccb684b23deabe80829ccd032225.png) |[创建网关实例](https://docs.volcengine.com/docs/86681/2650647?lang=zh) |
   |模型服务 |||

### 已有存量资源开启日志（创建时未开启）

对于已创建完成、但创建时**未开启日志服务**或**观测服务**的存量资源，可以在资源详情页中手动开启。

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中选择目标资源/组件，例如“智能体运行时”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_db660658fe37fc212729ce1a64467eaa.png)

3. 在对应资源列表页，单击目标资源名称，进入该资源的详情页面，按需完成日志（观测服务或日志服务）的开启操作。

   |资源项 |开启操作 |
   |---|---|
   |智能体运行时 |1. 在目标**智能体运行时**、**沙箱模板**的配置信息页面，单击**观测服务**区域的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)图标。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c66c02dcde5e9f60f15ba1b38b53205d.png)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6871488365d49f251a7fdace422187d9.png)<br><br>   2. 勾选“启用”，并单击“确定”按钮，即可开启相关资源的日志。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1c6e94b631f3375903300ab792e08239.png)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_5b4d0e6223780f441696bbc9df2651fe.png) |
   |沙箱模板 ||
   |MCP服务 |1. 在目标 ** MCP 服务**的基本信息页面，单击**日志服务**区域的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)图标。<br><br>   > **说明**<br>   <br><br>   > MCP 服务仅在创建方式为**部署 MCP 服务**时，支持开启日志服务功能。<br>   <br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f65425b8d46bde520c6436ffc8d5818c.png)<br><br>   2. 勾选“启用”，并单击“确定”按钮，即可开启相关资源的日志。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_198466f28f97432dbd6605acef4ec376.png) |
   |网关实例 |1. 在目标**网关实例**的配置信息页面，单击**日志服务**区域的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1a5bf12c121e79c81297d621ca1c2dd4.png)图标。<br><br>   > **说明**<br>   <br><br>   > **模型服务**本身不支持直接开启日志，**需通过其所关联的网关实例开启日志服务**，网关开启后即可采集模型服务相关运行日志。<br>   <br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_10143c568ccecb4e04a2ca516a1c984c.png)<br><br>   2. 勾选“启用”，并选择日志待投递的 [日志项目](https://docs.volcengine.com/docs/6470/72005?lang=zh) 后，单击“确定”按钮，即可开启相关资源的日志投递能力。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9449dc5140c3c91db223218cbfbc40f3.png)<br><br>   > **说明**<br>   <br><br>   > 若现有日志项目无法满足业务需求，或是尚未创建日志项目，请单击“创建项目”按钮完成新建，详情请参见 [日志项目](https://docs.volcengine.com/docs/6470/72005?lang=zh)。<br>    |
   |模型服务 ||
