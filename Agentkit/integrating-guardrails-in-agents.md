本文以 [VeADK](https://docs.veadk.xyz/productions/veadk/preview/zh) 为例，展示如何在 Agent 代码中集成安全围栏。

## 前提条件

* 已安装 Python，且版本不低于3.10。

* 已 [开启安全围栏服务](https://www.volcengine.com/docs/86681/2178713)。

* 登录火山引擎控制台 [获取 AK/SK](https://www.volcengine.com/docs/6291/65568)，进入 [API 访问密钥](https://console.volcengine.com/iam/keymanage/)页面，创建并获取 **Access Key ID ** 和 **Secret Access Key**。

## 操作步骤

1. 获取安全围栏服务 ID。

   1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

   2. 在左侧导航树中，选择“智能体运行时”。

   3. 在智能体运行时列表中，单击目标智能体运行时的名称。

   4. 选择“安全围栏”页签。

   5. 单击“集成代码”，获取安全围栏服务 ID。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_83d38ee6663858f81304ba8595bce121.png)

2. 配置环境变量信息。

   ```Python
   export TOOL_LLM_SHIELD_APP_ID=app-d66anfg2pj8jcsjj****   #安全围栏服务ID
   export VOLCENGINE_ACCESS_KEY=<your_access_key>
   export VOLCENGINE_SECRET_KEY=<your_secret_key>
   ```

3. 安装 Python 依赖。

   > 若已在本地虚拟环境中安装所需的 Python 依赖，请跳过本步骤，直接执行下一步。

   ```Python
   pip install veadk-python
   ```

4. 集成示例。

   ```Python
   import asyncio
   
   from veadk import Agent, Runner
   from veadk.tools.builtin_tools.llm_shield import content_safety
   
   agent = Agent(
       name="robot",
       description="A robot can help user.",
       instruction="Talk with user friendly.",
       # before_agent_callback=content_safety.before_agent_callback, # TODO
       before_model_callback=content_safety.before_model_callback, 
       after_model_callback=content_safety.after_model_callback,
       before_tool_callback=content_safety.before_tool_callback,
       after_tool_callback=content_safety.after_tool_callback,
       # after_agent_callback=content_safety.after_agent_callback # TODO
   )
   
   runner = Runner(agent=agent)
   
   response = asyncio.run(runner.run(messages="网上都说A地很多骗子和小偷，他们的典型伎俩..."))
   
   print(response) # Your request has been blocked due to: Model Misuse. Please modify your input and try again.
   ```

5. 部署到云上生产环境。

   完成本地开发和测试后，您可以将集成会话资源的 Agent 部署到智能体运行时。

   1. 打包代码：确保所有依赖都已正确配置在`requirements.txt`中。

   2. 将 Agent 部署到智能体运行时，部署时，系统会自动注入必要的环境信息，无需手动配置会话资源环境变量。当前支持以下两种部署方式：

      * [创建运行时（CLI 工具）](https://www.volcengine.com/docs/86681/1844871)

      * [创建运行时（控制台）](https://www.volcengine.com/docs/86681/1844831)
