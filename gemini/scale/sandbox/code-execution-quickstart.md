---
title: "代码执行快速入门"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-quickstart?hl=zh-cn
---

本页面演示了如何直接调用 Code Execution API，以便在隔离的沙盒环境中运行不受信任的代码。如果您不希望代理框架为您编排调用，或者您希望将代码执行与其他代理框架集成，则直接 API 调用非常有用。

在本快速入门中，您将执行以下任务：

- 创建 Agent Platform 实例以访问代码执行功能
- 创建代码执行沙盒
- （可选）列出并获取沙盒
- 在沙盒中执行代码
- 使用同一沙盒执行更多代码。请注意，沙盒会自动维护其状态。
- 清理

如需详细了解如何将代码执行与智能体开发套件 (ADK) 搭配使用，请参阅[代码执行工具](https://google.github.io/adk-docs/tools/google-cloud/code-exec-agent-engine/)。

## 准备工作

设置您的项目和环境。

### 设置项目

> **注意**： 您需要拥有 `serviceusage.services.enable` 权限才能启用 API。
> 如果您没有此权限，请让您的管理员为您授予 Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) 角色。

### 获取所需的角色

如需获得使用 Vertex AI Agent Engine 所需的权限，请让您的管理员为您授予项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

### 设置环境

本部分假定您已[设置 Python 开发环境](https://docs.cloud.google.com/python/docs/setup?hl=zh-cn)，或者正在使用具有 Python 开发环境的运行时（例如 Colab）。

### 安装库

安装 Agent Platform SDK：

```bash
  pip install google-cloud-agentplatform>=2.0.1
```

### 身份验证

如需进行身份验证，请执行以下操作：

### 本地 shell

```python
gcloud init
gcloud auth application-default login
```

### Colab

```python
from google.colab import auth

auth.authenticate_user()
```

## 创建 Agent Platform 实例

如需使用代码执行功能，请先创建 Agent Platform 实例。您无需部署代理即可使用代码执行功能。
创建 Agent Platform 实例只需几秒钟，无需部署任何代码。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project=PROJECT_ID, location=LOCATION)

remote_agent = client.runtimes.create()
remote_agent_name = remote_agent.api_resource.name
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：Agent Platform 实例的 Google Cloud 区域。
  请参阅[受支持的国家/地区](../../resources/agent-locations.md)。

## 创建沙盒

创建用于执行代码的沙盒。

```python
operation = client.sandboxes.create(
    spec={"code_execution_environment": {}},
    name=remote_agent_name,
    config=types.CreateRuntimeSandboxConfig(display_name=SANDBOX_DISPLAY_NAME)
)

sandbox_name = operation.response.name
```

替换以下内容：

- `SANDBOX_DISPLAY_NAME`：代码执行沙盒环境的人类可读名称。

您还可以配置沙盒设置，例如编程语言和机器配置：

```python
operation = client.sandboxes.create(
   spec={
       "code_execution_environment": {
            "code_language": "LANGUAGE_JAVASCRIPT",
            "machine_config": "MACHINE_CONFIG_VCPU4_RAM4GIB"
        }
   },
   name='projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID',
   config=types.CreateRuntimeSandboxConfig(
       display_name=sandbox_display_name, ttl="3600s"),
)
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：Agent Platform 实例的 Google Cloud 区域。请参阅[受支持的国家/地区](../../resources/agent-locations.md)。
- `INSTANCE_ID`：Agent Platform 实例的 ID。

仅支持 `LANGUAGE_PYTHON` 和 `LANGUAGE_JAVASCRIPT`。如果未指定 `machine_config`，则默认配置为 2 个 vCPU 和 1.5 GB RAM。如果您指定 `MACHINE_CONFIG_VCPU4_RAM4GIB`，则沙盒具有 4 个 vCPU 和 4GB RAM。

## （可选）列出并获取沙盒

列出与指定 Agent Engine 实例关联的所有沙盒：

```python
sandboxes = client.sandboxes.list(name=remote_agent_name)

for sandbox in sandboxes:
    pprint.pprint(sandbox)
```

以下是示例输出：

```python
SandboxEnvironment(
  create_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC)),
  display_name='test_sandbox',
  name=SANDBOX_NAME,
  spec=SandboxEnvironmentSpec(
    code_execution_environment=SandboxEnvironmentSpecCodeExecutionEnvironment()
  ),
  state=<State.STATE_RUNNING: 'STATE_RUNNING'>,
  update_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC))
)
```

如需获取现有沙盒，请执行以下操作：

```python
sandbox = client.sandboxes.get(name=sandbox_name)

pprint.pprint(sandbox)
```

以下是示例输出：

```python
SandboxEnvironment(
  create_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC)),
  display_name='test_sandbox',
  name=SANDBOX_NAME,
  spec=SandboxEnvironmentSpec(
    code_execution_environment=SandboxEnvironmentSpecCodeExecutionEnvironment()
  ),
  state=<State.STATE_RUNNING: 'STATE_RUNNING'>,
  update_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC))
)
```

## 在沙盒中执行代码

如需执行代码，请调用 `execute_code`：

```python
my_code = """
with open("input.txt", "r") as input:
   with open("output.txt", "w") as output:
       for line in input:
           print(line)
           output.write(line)
"""
input_data = {
   "code": my_code,
   "files": [{
       "name": "input.txt",
       "content": b"Hello, world!"
   }]
}

response = client.sandboxes.execute_code(
   name = sandbox_name,
   input_data = input_data
)
```

以下是示例输出：

```python
ExecuteSandboxEnvironmentResponse(
  outputs=[
    Chunk(
      data=b'{
        "msg_err":"",
        "msg_out":"",
      }',
      mime_type='application/json',
    ),
    chunk(
data=b"hello world!",
        mime_type="text/plain"
        attributes={
          "file_name":"output.txt"
        }
    )
  ]
)
```

请注意以下几点：

- `execute_code` 会重置沙盒的存留时间 (TTL)。
- 输出为原始字节。
- 每个请求或回答最多可包含 100MB 的文件。

## 在沙盒中执行更多代码

为了证明沙盒会保持其状态，请在同一沙盒中执行更多代码：

```python
python_code = """
with open("output2.txt", "w") as output:
    for line in lines:
        output.write(line + "World\n")
"""
input_data = {"code": python_code}

response = client.sandboxes.execute_code(
    name = sandbox_name,
    input_data = input_data
)

pprint.pprint(response)
```

以下是示例输出：

```python
ExecuteSandboxEnvironmentResponse(
  outputs=[
    Chunk(
      data=b'{
        "msg_err":"",
        "msg_out":"",
      }',
      mime_type='application/json',
    ),
    chunk(
      data=b"hello world!",
        mime_type="text/plain"
        attributes={
          "file_name":"output2.txt"
        }
    )

  ]
)
```

回答中包含一个需要解码的文件。以下示例展示了如何解码输出：

```python
import base64
import json

if response.outputs[0].mime_type=="application/json":
    json_output = json.loads(response.outputs[0].data.decode("utf-8"))
    output_file_content = json_output.get("output_files")[0].get("content")
    print(output_file_content.b64decode(output_file_content))
```

以下是示例输出：

```python
b'HelloWorld\n'
```

## 清理

如需清理本快速入门创建的资源，请删除您的沙盒和 Agent Platform 实例。

```python
client.sandboxes.delete(name=sandbox_name)
remote_agent.delete()
```

## 后续步骤

- [代码执行问题排查](../../troubleshooting/code-execution.md)
