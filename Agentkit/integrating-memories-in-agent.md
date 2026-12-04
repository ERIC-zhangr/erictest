本文介绍如何将记忆库集成到 Agent。

## 前提条件

* 已使用 [VeADK](https://docs.veadk.xyz/productions/veadk/preview/zh) 或 LangChain 开发框架构建 Agent 代码。

* 已 [创建记忆库](https://www.volcengine.com/docs/86681/1844843) 或 [导入已有记忆库](https://www.volcengine.com/docs/86681/2205109)。

## 步骤一：配置环境变量

将记忆库集成至 Agent 中时，您可参照以下两种方式为其配置记忆库环境变量信息。

* 方式一：在智能体运行时中关联该记忆库。请参见 [更新关联记忆库](https://www.volcengine.com/docs/86681/1844839)。

* 方式二：获取环境变量后，在代码中配置。

   1. 获取配置环境。

      > 您也可以通过调用 [GetMemoryConnectionInfo](https://www.volcengine.com/docs/86681/1913827) 接口获取。

      1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

      2. 在左侧导航树中，选择“记忆库”，进入 Memory 页面。

      3. 单击目标记忆库 ID，进入“基本信息”页签。

      4. 单击“集成代码”页签，然后根据开发框架获取 Memory 环境变量信息。

         ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_3058823923bc98704d876d0060c8f3f6.png)

   2. 配置环境变量。

      **mem0 记忆库**

```Bash
      export DATABASE_MEM0_BASE_URL=<MEM0_BASE_URL>
      export DATABASE_MEM0_API_KEY=<MEM0_API_KEY>
      
      # 若在智能体运行时环境中配置运行记忆库 +VeADK，无需配置 AK/SK；采用其他使用方式时，均需配置 AK/SK。
      export VOLCENGINE_ACCESS_KEY=<your_access_key>
      export VOLCENGINE_SECRET_KEY=<your_secret_key>
      ```

      **Viking 记忆库**

```Bash
      export DATABASE_VIKINGMEM_COLLECTION=my_memory
      export DATABASE_VIKINGMEM_MEMORY_TYPE=profile_v1,event_v1
      # 若在智能体运行时环境中配置运行记忆库 +VeADK，无需配置 AK/SK；采用其他使用方式时，均需配置 AK/SK。
      export VOLCENGINE_ACCESS_KEY=<your_access_key>
      export VOLCENGINE_SECRET_KEY=<your_secret_key>
      ```

## 步骤二：代码集成

###  VeADK 代码集成示例

#### mem0 记忆库

1. 安装 VeADK 和 mem0ai 包。

   > 若已在本地虚拟环境中安装所需的 Python 依赖，请跳过本步骤，直接执行下一步。

   ```Python
   pip install veadk-python mem0ai==0.1.118
   ```

2. 在 Agent 中集成 mem0 记忆库。

   ```Python
   # 参考如下memory示例集成代码，修改agent代码
   import asyncio
   import os
   
   from veadk import Agent, Runner
   from veadk.memory.long_term_memory import LongTermMemory
   from dotenv import load_dotenv
   
   load_dotenv()
   
   if os.getenv("DATABASE_MEM0_API_KEY") is None:
       raise ValueError("MEM0_API_KEY is not set")
   if os.getenv("DATABASE_MEM0_BASE_URL") is None:
       raise ValueError("DATABASE_MEM0_BASE_URL is not set")
   
   # Replace the following from your own user & session management system
   app_name = "ltm_demo"
   user_id = "temp_user"
   teaching_session_id = "teaching_session"
   student_session_id = "student_session"
   
   long_term_memory = LongTermMemory(backend="mem0", app_name=app_name)
   
   agent = Agent(long_term_memory=long_term_memory)
   
   runner = Runner(
       agent=agent,
       app_name=app_name,
       user_id=user_id,
   )
   
   teaching_prompt = "My secret is 0xabcd"
   asyncio.run(runner.run(messages=teaching_prompt, session_id=teaching_session_id))
   
   # save the teaching prompt and answer in long term memory
   asyncio.run(runner.save_session_to_long_term_memory(session_id=teaching_session_id,user_id=user_id))
   
   # now, let's validate this in a new session, with the same user_id configured in the Runner
   student_prompt = "What is my secret?"
   response = asyncio.run(
       runner.run(messages=student_prompt, session_id=student_session_id)
   )
   print(response)
   ```

#### Viking 记忆库

1. 安装 veadk、volcengine\-python\-sdk 和 volcengine。

   > 若已在本地虚拟环境中安装所需的 Python 依赖，请跳过本步骤，直接执行下一步。

   ```JSON
   pip install veadk-python volcengine-python-sdk volcengine
   ```

2. 在 Agent 中集成 Viking 记忆库。

   ```Python
   # 参考如下 memory 示例集成代码，修改 agent 代码
   import asyncio
   import os
   
   from veadk import Agent, Runner
   from veadk.memory.long_term_memory import LongTermMemory
   from dotenv import load_dotenv
   
   load_dotenv()
   
   collection_name = os.getenv("DATABASE_VIKINGMEM_COLLECTION")
   if not collection_name:
       raise ValueError("DATABASE_VIKINGMEM_COLLECTION environment variable is not set")
   
   long_term_memory = LongTermMemory(backend="viking_mem", index=collection_name)
   
   # Replace the following from your own user & session management system
   app_name = "ltm_demo"
   user_id = "temp_user"
   
   teaching_session_id = "teaching_session"
   student_session_id = "student_session"
   
   agent = Agent(long_term_memory=long_term_memory)
   
   runner = Runner(
       agent=agent,
       app_name=app_name,
       user_id=user_id,
   )
   
   teaching_prompt = "My secret is 0xabcd"
   asyncio.run(runner.run(messages=teaching_prompt, session_id=teaching_session_id))
   
   # save the teaching prompt and answer in long term memory
   asyncio.run(runner.save_session_to_long_term_memory(session_id=teaching_session_id,user_id=user_id))
   
   # now, let's validate this in a new session, with the same user_id configured in the Runner
   student_prompt = "What is my secret?"
   response = asyncio.run(
       runner.run(messages=student_prompt, session_id=student_session_id)
   )
   print(response)
   ```

### LangChain 集成示例

当前已经完成 AgentKit 后端多 Memory 的集成，请参考 [mem0](https://www.volcengine.com/docs/86681/1883791?lang=zh#VpYzyi5a) 或者 [Viking 独立文档](https://www.volcengine.com/docs/84313/1946660?lang=zh)使用。如果您有其他需求，请单击右下角“文档反馈”。

## 步骤三：部署到云上生产环境

完成本地开发和测试后，您可以将集成会话资源的 Agent 部署到智能体运行时。

1. 打包代码：确保所有依赖都已正确配置在`requirements.txt`中。

2. 将 Agent 部署到智能体运行时，部署时，系统会自动注入必要的环境信息，无需手动配置会话资源环境变量。当前支持以下两种部署方式：

   * [创建运行时（CLI 工具）](https://www.volcengine.com/docs/86681/1844871)

   * [创建运行时（控制台）](https://www.volcengine.com/docs/86681/1844831)
