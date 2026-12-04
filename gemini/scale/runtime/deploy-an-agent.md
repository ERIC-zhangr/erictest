---
title: "部署代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent?hl=zh-cn
---

在 Agent Runtime 上部署智能体后，该智能体便可远程处理请求。本文档介绍了如何根据开发工作流部署智能体：从执行对象、本地源文件、Dockerfile、Artifact Registry 中托管的容器映像、公共 Git 代码库或直接通过关联的 Git 代码库进行部署。

如需在 Agent Runtime 上部署智能体，请选择以下方法之一：

### Developer Connect

建议用于在 Git 代码库中管理并通过 [Developer Connect](../../index.md#developer-connect-deployment) 关联的项目。此方法可直接从源代码简化智能体部署，并原生支持版本控制、团队协作和 CI/CD 流水线。在使用此方法之前，请按照[设置 Developer Connect Git 代码库链接](../../index.md#developer-connect-setup)中的说明设置 Git 代码库链接。

此部署方法仅适用于 Python。

### 公共 Git 代码库

适用于您可以通过 HTTPS 访问的[公共 Git 代码库](../../index.md#git-repository-deployment)中的项目。通过此方法，您可以直接从代码库网址进行部署，而无需设置 Developer Connect 连接或 Git 代码库链接。此方法仅支持公共代码库；如需从私有代码库进行部署，请使用 [Developer Connect](../../index.md#developer-connect-overview)。

此部署方法仅适用于 Python。

### 源文件

非常适合自动化工作流，例如 CI/CD 流水线和 Terraform 等基础设施即代码工具，可实现完全声明式和自动化部署。它直接从本地源代码部署代理，不需要 Cloud Storage 存储桶。

此部署方法仅适用于 Python。

### Dockerfile

与从源文件部署类似。您可以直接从本地源代码部署代理，而无需使用 Cloud Storage 存储桶。如果您需要定义和控制已部署的 API 服务器，则此方法适用。部署的容器必须遵循[运行时协定](runtime-contract.md)。

您可以将此部署方法与任何语言搭配使用。

### 容器映像

与从 Dockerfile 部署类似。您部署托管在 Artifact Registry 中的容器映像。如果您需要控制容器映像的构建过程并缩短部署延迟时间，请使用此方法。容器映像必须遵循[运行时协定](runtime-contract.md)。

您可以将此部署方法与任何语言搭配使用。

### Agent Platform SDK

非常适合在 Colab 等环境中进行交互式开发，支持部署内存中的 `local_agent` 对象。此方法最适合结构不包含复杂、不可序列化组件的智能体。

如需开始使用，请按以下步骤操作：

1. [完成前提条件](../../index.md#prerequisites)
2. 可选：[配置智能体以进行部署](../../index.md#configure-agent)
3. [创建 Gemini Enterprise Agent Platform 实例](../../index.md#create-agent-platform-instance)
4. 可选：[获取智能体资源 ID](../../index.md#resource-identifier)
5. 可选：[列出支持的操作](../../index.md#supported-operations)
6. 可选：[为所部署的智能体授予权限](../../index.md#agent-permissions)

## 前提条件

在部署智能体之前，请确保您已完成以下任务：

1. [设置环境](../../build/runtime/setup.md)
2. [创建代理](../../build/runtime/create-an-agent.md)

## 可选：配置智能体以进行部署

您可以为智能体进行可选配置。本部分中的示例使用 Python。

#### 定义软件包要求

> **注意：**对于从源文件进行的部署，您无需使用 `requirements` 参数。而是直接在源代码包中添加 `requirements.txt` 文件。您可以在[创建 Agent Platform 实例](../../index.md#create-agent-platform-instance)时，在 `requirements_file` 参数中指定此文件的路径。

提供部署智能体所需的软件包集。软件包集可以是 pip 要安装的项的列表，也可以是遵循[文件格式要求](https://pip.pypa.io/en/stable/reference/requirements-file-format)的文件的路径。请遵循以下最佳实践：

1. 固定软件包版本，以实现版本可重现性。需要跟踪的常见软件包包括：`google-cloud-aiplatform`、`cloudpickle`、`langchain`、`langchain-core`、`langchain-google-vertexai` 和 `pydantic`。
2. 尽可能减少智能体中的依赖项数量。这可以减少更新依赖项和智能体时发生的破坏性更改的数量。

如果智能体没有任何依赖项，则可以将 `requirements` 设置为 `None`：

```python
requirements = None
```

如果智能体使用框架特定模板，应在开发智能体时指定所导入的 SDK 版本（例如 `1.112.0`）。

### ADK

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,adk]",
    # any other dependencies
]
```

### A2A

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

```python
requirements = [
    "google-cloud-aiplatform[agent_engines]",
    "google-adk[a2a]",
    # any other dependencies
]
```

### LangChain

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,langchain]",
    # any other dependencies
]
```

### LangGraph

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,langgraph]",
    # any other dependencies
]
```

### AG2

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,ag2]",
    # any other dependencies
]
```

### LlamaIndex

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

以下说明适用于 LlamaIndex 查询流水线：

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,llama_index]",
    # any other dependencies
]
```

您还可以使用软件包 `requirements` 执行以下操作：

- 为给定软件包（例如 `google-cloud-aiplatform`）设置版本上限或固定版本：

  ```python
    requirements = [
        # See https://pypi.org/project/google-cloud-aiplatform for the latest version.
        "google-cloud-aiplatform[agent_engines,adk]==1.112.0",
    ]

  ```
- 添加其他软件包和限制条件：

  ```python
    requirements = [
        "google-cloud-aiplatform[agent_engines,adk]==1.112.0",
        "cloudpickle==3.0", # new
    ]

  ```
- 指向 GitHub 分支或拉取请求中的软件包版本：

  ```python
  BRANCH_NAME
  ```
- 在文件（例如 `path/to/requirements.txt`）中维护要求列表：

  ```python
    requirements = "path/to/requirements.txt"

  ```

  其中，`path/to/requirements.txt` 是遵循[文件格式要求](https://pip.pypa.io/en/stable/reference/requirements-file-format/#example)的文本文件。例如：

  ```scdoc
    google-cloud-aiplatform[agent_engines,adk]
    cloudpickle==3.0

  ```

#### 定义其他软件包

> **注意：**`extra_packages` 参数仅在从代理对象部署时使用。

您可以添加包含本地所需 Python 源文件的本地文件或目录。与[软件包要求](../../index.md#package-requirements)相比，这让您可以使用自己开发的未在 PyPI 或 GitHub 上提供的私有实用程序。

如果智能体不需要任何额外的软件包，则可以将 `extra_packages` 设置为 `None`：

```python
extra_packages = None
```

您还可以使用 `extra_packages` 执行以下操作：

- 添加单个文件（例如 `agents/agent.py`）：

  ```python
    extra_packages = ["agents/agent.py"]

  ```
- 添加整个目录（例如 `agents/`）中的一组文件：

  ```python
    extra_packages = ["agents"] # directory that includes agents/agent.py

  ```
- 指定 [Python wheel 二进制文件](https://peps.python.org/pep-0427/)（例如 `path/to/python_package.whl`）：

  ```python
    requirements = [
        "google-cloud-aiplatform[agent_engines,adk]",
        "cloudpickle==3.0",
        "path/to/python_package.whl",  # install from the whl file that was uploaded
    ]
    extra_packages = ["path/to/python_package.whl"]  # bundle the whl file for uploading

  ```

#### 定义环境变量

如果您的智能体依赖于某些环境变量，则可以在 `env_vars=` 参数中指定这些变量。如果智能体不依赖于任何环境变量，则可以将其设置为 `None`：

```python
env_vars = None
```

将 Secret Manager 中的 Secret 作为环境变量引用时，代理会在容器启动时（以及在基于服务账号的部署的部署验证期间）使用其配置的运行时身份访问引用的 Secret。按照[管理对 Secret 的访问权限](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets?hl=zh-cn)中的说明，向隔离的[代理身份](agent-identity.md) (`AGENT_IDENTITY`) 或在代理上配置的专用[自定义服务账号](../../build/runtime/setup.md#custom-service-account)授予特定 Secret 的 Secret Manager Secret Accessor 角色 (`roles/secretmanager.secretAccessor`)。

由于[智能体身份](agent-identity.md)主账号是在创建智能体时生成的，因此使用 `AGENT_IDENTITY`（在 Python SDK 中使用 `env_vars` 进行配置，该配置会映射到 API 中的 `secret_env`，以及 `identity_type` 和 `spec.effective_identity`）引用 Secret 需要执行两步工作流：首先创建智能体，并将 `identity_type` 设置为 `AGENT_IDENTITY`（不使用 Secret 环境变量），向其预配的主账号授予对特定 Secret 的 `roles/secretmanager.secretAccessor` 权限（在 IAM 政策绑定中，将 `principal://` 附加到 `spec.effective_identity` 前面，例如 `--member="principal://EFFECTIVE_IDENTITY"`），然后更新智能体以附加 Secret 环境变量。限制代理上的 `aiplatform.reasoningEngines.update` 权限，因为任何有权更新代理的主账号都可以以其身份运行代码。

> **警告：**以下环境变量名称是预留的，如果您设置了这些名称，部署将会失败：`GOOGLE_CLOUD_PROJECT`、`GOOGLE_CLOUD_QUOTA_PROJECT`、`EXTENSION_APP_FILE`、`PORT`、`K_SERVICE`、`K_REVISION`、`K_CONFIGURATION` 和 `GOOGLE_APPLICATION_CREDENTIALS`。
> 前缀 `GOOGLE_CLOUD_AGENT_ENGINE` 和 `X_GOOGLE_` 也已预留，但 `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY` 和 `GOOGLE_CLOUD_AGENT_ENGINE_RUN_SYNC_IN_THREADPOOL` 除外，您可以设置这两个前缀。相同的预留名称和前缀也适用于 Secret 环境变量。
> `GOOGLE_CLOUD_LOCATION` 未预留。默认情况下，Agent Runtime 会将其设置为智能体的部署位置，您可以替换该位置。

如需指定环境变量，您可以使用以下几种不同的方法：

### 字典

```python
env_vars = {
  "VARIABLE_1": "VALUE_1",
  "VARIABLE_2": "VALUE_2",
}
# These environment variables will become available in Agent Platform
# through `os.environ`, e.g.
#
#   import os
#   os.environ["VARIABLE_1"] # will have the value "VALUE_1"
#
# and
#
#   os.environ["VARIABLE_2"] # will have the value "VALUE_2"
#
```

如需引用 Secret Manager 中的某个 Secret 并将其作为环境变量（例如 `CLOUD_SQL_CREDENTIALS_SECRET`）提供，请先按照说明在[您的项目](../../build/runtime/setup.md#project)中为 `CLOUD_SQL_CREDENTIALS_SECRET` [创建 Secret](manage-agent-access.md#create-secret)，然后再将环境变量指定为：

```python
SECRET_ID
```

其中

- `SECRET_VERSION_ID` 是相应 Secret 版本的 ID。
- `SECRET_ID` 是相应 Secret 的 ID。

> **注意**：您只能引用所部署智能体所在项目中管理的 Secret（及其版本）。

在您的[智能体代码](../../build/runtime/create-a-custom-agent.md)中，您可以按如下方式引用 Secret：

```python
secret = os.environ.get("CLOUD_SQL_CREDENTIALS_SECRET")
if secret:
  # Secrets are stored as strings, so use json.loads to parse JSON
  # payloads.
  return json.loads(secret)
```

### 列表

> **注意**：此方法不支持 Secret Manager 集成。如果您需要指定受管理的 Secret，则需要将环境变量指定为字典。

```python
env_vars = ["VARIABLE_1", "VARIABLE_2"]
# This corresponds to the following code snippet:
#
#   import os
#
#   env_vars = {
#     "VARIABLE_1": os.environ["VARIABLE_1"],
#     "VARIABLE_2": os.environ["VARIABLE_2"],
#   }
```

按照[管理对 Secret 的访问权限](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets?hl=zh-cn)中的说明，向代理的[代理身份](agent-identity.md)或专用[自定义服务账号](../../build/runtime/setup.md#custom-service-account)（而非共享的默认服务代理）授予对特定 Secret 的 Secret Manager Secret Accessor 角色 (`roles/secretmanager.secretAccessor`)。

> **注意：**请避免向共享的默认 AI Platform Reasoning Engine Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`) 或 Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) 授予 `roles/secretmanager.secretAccessor`。默认 AI Platform Reasoning Engine Service Agent 会在项目中未配置代理身份或自定义服务账号的所有代理之间共享，因此，有权在项目中部署或更新代理的任何主账号都可以访问授予它的 Secret（即使不使用 `secret_env`，也可以直接从代理代码调用 Secret Manager）。

#### 定义自定义资源控制

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

您可以为代理指定运行时资源控制，例如应用实例数下限和上限、每个容器的资源限制以及每个容器的并发数。如需详细了解部署参数，请参阅 [`ReasoningEngineSpec`](../../reference/rest/v1beta1/ReasoningEngineSpec.md#DeploymentSpec) REST 参考文档。

- `min_instances`：始终保持运行的应用实例数下限，范围为 `[0, 75]`。默认值为 1。

  > **注意：**此功能目前为预览版，即使您配置了较高的实例数下限，也无需为智能体处于空闲状态的时间付费。此结算行为将来可能会发生变化。
- `max_instances`：可以启动来处理增加的流量的应用实例数上限，范围为 `[1, 1000]`。默认值为 100。如果启用了 VPC-SC 或 PSC-I，则每个 Agent Platform 资源的可接受范围为 `[1, 100]`。
- `resource_limits`：每个容器的资源限制。仅支持 `cpu` 和 `memory` 键。默认值为 `{"cpu": "4", "memory": "4Gi"}`。

  - `cpu` 仅支持以下值：`1`、`2`、`4`、`6` 和 `8`。如需了解详情，请参阅[配置 CPU 分配](https://docs.cloud.google.com/run/docs/configuring/cpu?hl=zh-cn)。
  - `memory` 仅支持以下值：`1Gi`、`2Gi`、… `32Gi`。
  - 如需了解不同内存值对应的所需 CPU，请参阅[配置内存限制](https://docs.cloud.google.com/run/docs/configuring/memory-limits?hl=zh-cn)。

- `container_concurrency`：每个容器和智能体服务器的并发数。建议值为 2 * `cpu` + 1。默认值为 `9`。

```python
remote_agent = client.runtimes.create(
    agent=local_agent,
    config={
        "min_instances": 1,
        "max_instances": 10,
        "resource_limits": {"cpu": "4", "memory": "8Gi"},
        "container_concurrency": 9,
        # ... other configs
    }
)
```

如需了解如何优化运行时资源的最佳实践，请参阅[优化和扩缩 Agent Runtime](optimize-and-scale.md)。

#### 配置 keep-alive 探测

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

默认情况下，空闲的 Agent Runtime 实例在 15 分钟（`900` 秒）内没有活跃请求后可以缩容。如果您的代理在返回响应后运行后台任务或保持热内存状态，您可以配置 `keep_alive_probe` ([`KeepAliveProbe`](../../reference/rest/v1beta1/ReasoningEngineSpec.md#KeepAliveProbe)) 来轮询容器上的 HTTP `GET` 端点，并在空闲实例报告忙碌时使其保持活跃状态，最长可持续到最后一个请求完成后的 `max_seconds`（`[900, 3600]` 秒，或最长 1 小时）。

> **注意：**配置 `keep_alive_probe` 会在实例运行期间持续分配 CPU（停用 CPU 节流）。在实例缩容之前，您需要为分配的 CPU 和内存付费。

### 自定义容器或 Dockerfile

从预构建容器映像 (`image_uri`) 或 `Dockerfile` (`image_spec`) 部署时，请将 `http_get` 配置为轮询由容器实现的自定义端点（请参阅运行时协定中的[保持连接探测端点](runtime-contract.md#keep-alive-endpoint)）：

- `http_get.path`：指定 `http_get` 时为必填项（对于预构建容器映像部署，始终为必填项）。必须以 `/` 开头（例如 `"/is_busy"`）。
- `http_get.port`：`[1, 65535]` 中的可选容器端口。默认为容器端口 (`8080`)。不能使用预留端口 `15000`、`15001`、`15006`、`15007`、`15020` 或 `15021`。
- `max_seconds`：可选的最长持续时间（以 `[900, 3600]` 秒为单位），用于在最后一个请求完成后使用探测使空闲实例保持活跃状态。如果指定了 `http_get`，则默认为 `900`。

```python
remote_agent = client.runtimes.create(
    config={
        "source_packages": ["agent.py", "main.py", "requirements.txt", "Dockerfile"],
        "image_spec": {},  # or set "image_uri" when deploying a prebuilt container image
        "keep_alive_probe": {
            "http_get": {
                "path": "/is_busy",
                "port": 8080,
            },
            "max_seconds": 3600,
        },
        # ... other configs
    }
)
```

如果您的 `Dockerfile` (`image_spec`) 部署在端口 `8080` 上运行 ADK `AdkApp` 服务器，您还可以传递空字典 (`"keep_alive_probe": {}`) 以将默认 keep-alive 探测与 `max_seconds=3600` 搭配使用。

### 托管式 ADK 代理

从智能体对象、本地源文件、Developer Connect 或公共 Git 代码库部署托管式 ADK 智能体（`AdkApp`，其中 `agent_framework` 为 `"google-adk"`）时，请传递一个空字典 (`"keep_alive_probe": {}`) 以选择启用托管式默认探测：

```python
remote_agent = client.runtimes.create(
    agent=local_agent,
    config={
        "requirements": ["google-cloud-aiplatform[agent_engines,adk]"],
        "keep_alive_probe": {},
        # ... other configs
    }
)
```

传递 `"keep_alive_probe": {}` 会启用默认的 keep-alive 探测，其 `max_seconds=3600` 为 1 小时。在非容器部署中，自定义 `http_get` 或 `max_seconds` 字段会被拒绝，并显示 `400 FAILED_PRECONDITION`。

> **注意：**在代管式 Python 部署中，只有 `AdkApp` (`agent_framework="google-adk"`) 支持默认的保持连接探测，该探测会在每次查询、流式查询或双向流式请求后报告忙碌状态，最长持续 1 小时。其他代管式代理框架不支持默认的保持连接探测；如需将保持连接探测与其他框架搭配使用，请使用[自定义容器或 Dockerfile](../../index.md#keep-alive-custom-container) 进行部署，并实现自定义探测端点。

#### 定义版本选项

您可以为智能体指定版本选项，例如在构建智能体的容器映像时要运行的安装脚本。这对于安装系统依赖项（例如 `gcloud cli`、`npx`）或进行其他自定义设置非常有用。脚本以 root 权限运行。

如需使用安装脚本，请创建一个名为 `installation_scripts` 的目录，并将 Shell 脚本放置在该目录中：

```
.
├── ...
└── installation_scripts/
    └── install.sh
```

接下来，在 `extra_packages` 中指定 `installation_scripts` 目录，并在 `build_options` 中指定脚本路径：

```bash
extra_packages = [..., "installation_scripts/install.sh"]
build_options = {"installation_scripts": ["installation_scripts/install.sh"]}
```

您可以使用以下常用安装脚本之一：

### install_npx.sh

```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

echo "--- Installing System-Wide Node.js v20.x ---"

# 1. Install prerequisites
apt-get update
apt-get install -y ca-certificates curl gnupg

# 2. Add the NodeSource repository GPG key
mkdir -p /etc/apt/keyrings
curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | gpg --dearmor -o /etc/apt/keyrings/nodesource.gpg

# 3. Add the NodeSource repository for Node.js v20
NODE_MAJOR=20
echo "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_$NODE_MAJOR.x nodistro main" | tee /etc/apt/sources.list.d/nodesource.list

# 4. Update package lists again and install Node.js
apt-get update
apt-get install nodejs -y

echo "--- System-wide Node.js installation complete ---"
echo "Verifying versions:"

# These commands will now work for ANY user because node and npx
# are installed in /usr/bin/ which is in everyone's default PATH.
node -v
npm -v
npx -v
```

### install_uvx.sh

```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

echo "Starting setup..."

# Install uv
apt-get update
apt-get install -y curl
curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="/usr/local/bin" sh

# These commands will now work for ANY user because uv and uvx
# are installed in /usr/local/bin/ which is in everyone's default PATH.
uv --version
uvx --version
```

### install_gcloud_cli.sh

```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

apt-get install -y curl gpg
curl https://packages.cloud.google.com/apt/doc/apt-key.gpg | gpg --dearmor -o /usr/share/keyrings/cloud.google.gpg
echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" | tee -a /etc/apt/sources.list.d/google-cloud-sdk.list
apt-get update -y && apt-get install google-cloud-cli -y

gcloud --version
```

#### 定义智能体框架

您可以指定代理使用的代理框架：

```python
agent_framework = "google-adk"
```

支持的值如下：

- [`google-adk`](../../build/runtime/create-an-adk-agent.md)
- [`langchain`](../../build/runtime/create-a-langchain-agent.md)
- [`langgraph`](../../build/runtime/create-a-langgraph-agent.md)
- [`ag2`](../../build/runtime/create-an-ag2-agent.md)
- [`llama-index`](../../build/runtime/create-a-llamaindex-agent.md)
- [`custom`](../../build/runtime/create-a-custom-agent.md)

如果未指定 `agent_framework`，则在[从代理对象部署](../../index.md#create-agent-platform-instance)时，系统会自动检测该值。如果您[从源文件进行部署](../../index.md#create-agent-platform-instance)，则 `agent_framework` 默认为“custom”。

#### 定义 Cloud Storage 文件夹

> **注意：**`gcs_dir_name` 参数仅在从智能体对象部署时使用。

如果暂存制品与 Cloud Storage 存储桶中的现有[文件夹](https://docs.cloud.google.com/storage/docs/folder-types?hl=zh-cn)相对应，则会被覆盖。
如有必要，您可以为暂存制品指定 Cloud Storage 文件夹。如果您不介意可能会覆盖默认文件夹中的文件，则可以将 `gcs_dir_name` 设置为 `None`：

```python
gcs_dir_name = None
```

为避免覆盖文件（例如针对开发、暂存和生产等不同环境），您可以设置相应的文件夹，指定用于暂存制品的文件夹：

```python
gcs_dir_name = "dev" # or "staging" or "prod"
```

如果您想要或需要避免冲突，可以生成随机 `uuid`：

```python
import uuid
gcs_dir_name = str(uuid.uuid4())
```

#### 定义显示名称

您可以为 [`ReasoningEngine`](../../reference/rest/v1/projects.locations.reasoningEngines.md) 资源设置显示名称：

```python
display_name = "Currency Exchange Rate Agent (Staging)"
```

#### 定义说明

您可以设置 [`ReasoningEngine`](../../reference/rest/v1/projects.locations.reasoningEngines.md) 资源的说明：

```python
description = """
An agent that has access to tools for looking up the exchange rate.

If you run into any issues, please contact the dev team.
"""
```

#### 定义标签

您可以将 [`ReasoningEngine`](../../reference/rest/v1/projects.locations.reasoningEngines.md) 资源的标签设置为键值字符串对的字典。下面给出了一个示例：

```python
labels = {"author": "username", "version": "latest"}
```

#### 配置默认代理身份

您可以在创建代理时，为部署到 Agent Platform 的代理预配唯一身份。该身份与 Agent Platform 的智能体资源 ID 相关联，并且与您用于开发智能体的智能体框架无关：

```python
identity_type=AGENT_IDENTITY
```

如需了解详情，请参阅[创建具有代理身份的代理](agent-identity.md#create-agent-identity)。

#### 配置自定义服务账号

您可以将自定义服务账号配置为所部署的智能体的身份，而不是[智能体身份或默认身份](../../build/runtime/setup.md#identity-and-permissions)。

为此，请在创建或更新 Agent Platform 实例时，将自定义服务账号的邮箱指定为 `service_account`，例如：

```python
# Create a new instance
client.runtimes.create(
    agent=local_agent,
    config={
        "service_account": "my-custom-service-account@my-project.iam.gserviceaccount.com",
        # ...
    },
)

# Update an existing instance
resource_name = "projects/{project_id}/locations/{location}/reasoningEngines/{reasoning_engine_id}"
client.runtimes.update(
    name=resource_name,
    agent=local_agent,
    config={
        "service_account": "my-new-custom-service-account@my-project.iam.gserviceaccount.com",
        # ...
    },
)
```

> **注意**：请仅指定服务账号邮箱，而不是完整的资源 URI，例如 `projects/{project_id}/serviceAccounts/{service_account_email}`。

#### 配置 Private Service Connect 接口

如果您设置了 [Private Service Connect 接口和专用 DNS 区域](private-service-connect-interface.md)，则可以在部署代理时指定网络连接并创建专用 DNS 对等互连：

```python
remote_agent = client.runtimes.create(
    agent=local_agent,
    config={
        "psc_interface_config": {
            "network_attachment": "NETWORK_ATTACHMENT",
            "dns_peering_configs": [
                {
                    "domain": "DOMAIN_SUFFIX",
                    "target_project": "TARGET_PROJECT",
                    "target_network": "TARGET_NETWORK",
                },
            ],
        },
    },
)
```

其中

- `NETWORK_ATTACHMENT` 是网络连接的名称或完整路径。如果网络连接时所在的项目（例如共享 VPC 宿主项目）不同于您使用 Agent Platform 时所在的项目，您需要传递网络连接的完整路径。
- `DOMAIN_SUFFIX` 是专用 Cloud DNS 区域的 DNS 名称。
- `TARGET_PROJECT` 是托管 VPC 网络的项目。它可以与网络连接项目不同。
- `TARGET_NETWORK` 是 `TARGET_PROJECT` 中建立 DNS 对等互连的 VPC 网络名称。

您可以配置多个智能体，以使用单个共享网络连接或唯一的专用网络连接。如需使用共享网络连接，请在 `psc_interface_config` 中为您创建的每个智能体提供相同的网络连接。

#### 配置客户管理的加密密钥

您可以使用自定义密钥来加密智能体的静态数据。如需了解详情，请参阅 Agent Engine [客户管理的加密密钥 (CMEK)](manage-agent-access.md#cmek)。

如需为智能体配置自定义密钥 (CMEK)，您需要在创建 Agent Platform 实例时向 `encryption_spec` 参数提供密钥资源名称。

```python
PROJECT_ID
```

#### 设置 Developer Connect Git 代码库链接

如需使用 Developer Connect 从 Git 代码库进行部署，请按照 [Developer Connect 文档](https://docs.cloud.google.com/developer-connect/docs/connect-repo?hl=zh-cn)中的说明创建连接并关联到特定代码库。链接的资源名称在[部署](../../index.md#developer-connect-deployment)期间用作 `git_repository_link`，并采用以下格式：`projects/PROJECT_ID/locations/LOCATION/connections/CONNECTION_ID/gitRepositoryLinks/REPO_ID`。

## 创建 Agent Platform 实例

本部分介绍如何创建用于部署代理的代理平台实例。您可以从以下方法中进行选择：

### Developer Connect

如需从 Agent Platform 上的 Developer Connect 进行部署，请使用 `client.runtimes.create`，在配置字典中提供 `developer_connect_source`、`entrypoint_module` 和 `entrypoint_object`，以及其他[可选配置](../../index.md#configure-agent)。此方法可让您直接从关联的 Git 代码库部署代码。

此部署方法仅适用于 Python。

```python
remote_agent = client.runtimes.create(
    config={
        "developer_connect_source": {                   # Required.
            "git_repository_link": "projects/PROJECT_ID/locations/LOCATION/connections/CONNECTION_ID/gitRepositoryLinks/REPO_ID",
            "revision": "main",
            "dir": "path/to/dir",
        },
        "entrypoint_module": "agent",                   # Required.
        "entrypoint_object": "root_agent",              # Required.
        "requirements_file": "requirements.txt",        # Optional.
        # Other optional configs:
        # "env_vars": {...},
        # "service_account": "...",
    },
)
```

Developer Connect 部署的参数如下：

- `developer_connect_source` (`dict`)：用于提取源代码的配置。如需了解详情，请参阅[设置 Developer Connect Git 代码库链接](../../index.md#developer-connect-setup)。

  - `git_repository_link` (`str`)：Developer Connect Git 代码库链接资源名称。
  - `revision` (`str`)：要提取的修订版本（分支、标记或提交 SHA）。
  - `dir` (`str`)：代码库中代理代码的根目录。

- `entrypoint_module` (`str`)：包含智能体入口点的 Python 模块名称，相对于 `developer_connect_source.dir` 中指定的目录。
- `entrypoint_object` (`str`)：`entrypoint_module` 中表示代理应用的可调用对象的名称（例如 `root_agent`）。
- `requirements_file` (`str`)：可选：相对于源代码根目录的 pip requirements 文件路径。默认值为 `requirements.txt`。

部署需要几分钟时间完成，在此期间，系统会在后台执行以下步骤：

1. Agent Runtime 服务会从指定的 Git 代码库修订版本中提取源代码。
2. 该服务会从 `requirements_file`（如果提供）安装依赖项。
3. 该服务会使用指定的 `entrypoint_module` 和 `entrypoint_object` 启动代理应用。

部署延迟时间取决于安装所需软件包花费的总时间。部署后，`remote_agent` 对应于在 Agent Platform 上运行的 `local_agent` 的实例，您可以查询或删除该实例。

`remote_agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含已部署智能体相关信息的 [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。
            您还可以调用 `remote_agent.operation_schemas()` 来返回 `remote_agent` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)。
- 允许异步服务交互的 [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)。

### 公共 Git 代码库

如需从 Agent Platform 上的公共 Git 代码库进行部署，请使用 `client.runtimes.create`，并在配置字典中提供 `git_source`、`entrypoint_module`、`entrypoint_object` 和 `class_methods`，以及其他[可选配置](../../index.md#configure-agent)。如需从私有仓库进行部署，请使用 [Developer Connect](../../index.md#developer-connect-deployment)。

此部署方法仅适用于 Python。

```python
remote_agent = client.runtimes.create(
    config={
        "git_source": {                                 # Required.
            "url": "https://github.com/OWNER/REPO.git", # Required.
            "revision": "main",                         # Required.
            "dir": "path/to/dir",                       # Optional.
        },
        "entrypoint_module": "agent",                   # Required.
        "entrypoint_object": "root_agent",              # Required.
        "class_methods": class_methods,                 # Required.
        "requirements_file": "requirements.txt",        # Optional.
        # Other optional configs:
        # "env_vars": {...},
        # "service_account": "...",
    },
)
```

公共 Git 代码库部署的参数如下：

- `git_source` (`dict`)：用于从公共 Git 代码库提取源代码的配置。

  - `url` (`str`)：公共 Git 代码库的 HTTPS 网址（例如 `https://github.com/OWNER/REPO.git`）。该网址不能包含凭据，例如 `user:password@`。
  - `revision` (`str`)：要提取的分支、标记或完整提交 SHA。不支持缩写的提交 SHA。
  - `dir` (`str`)：可选：构建运行所在的目录（相对于代码库根目录）。系统只会部署此目录的内容。如果未设置，则使用代码库根目录。路径不能以 `/` 开头，也不能包含 `..` 段。

- `entrypoint_module` (`str`)：包含智能体入口点的 Python 模块名称，相对于 `git_source.dir` 中指定的目录。
- `entrypoint_object` (`str`)：`entrypoint_module` 中表示代理应用的可调用对象的名称（例如 `root_agent`）。
- `class_methods` (`list[dict]`)：定义智能体公开方法的字典列表。每个字典都包含 `name`、`api_mode` 和可选的 `parameters` 字段。如需详细了解自定义代理的方法，请参阅[列出支持的操作](use-a-custom-agent.md#supported-operations)。
- `requirements_file` (`str`)：可选：相对于 `git_source.dir`（如果未设置 `dir`，则为代码库根目录）的 pip requirements 文件路径。默认值为 `requirements.txt`。

部署需要几分钟时间完成，在此期间，系统会在后台执行以下步骤：

1. Agent Runtime 服务会克隆指定修订版本的代码库。
2. 该服务会从 `requirements_file`（如果该文件存在）安装依赖项。
3. 该服务会使用指定的 `entrypoint_module` 和 `entrypoint_object` 启动代理应用。

部署延迟时间取决于安装所需软件包花费的总时间。部署后，`remote_agent` 对应于在 Agent Platform 上运行的代理，您可以查询或删除该代理。

`remote_agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含已部署智能体相关信息的 [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。
            您还可以调用 `remote_agent.operation_schemas()` 来返回 `remote_agent` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)。
- 允许异步服务交互的 [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)。

### 源文件

如需在 Agent Platform 上通过源文件进行部署，请使用 `client.runtimes.create`，并在配置字典中提供 `source_packages`、`entrypoint_module`、`entrypoint_object` 和 `class_methods`，以及其他[可选配置](../../index.md#configure-agent)。使用此方法时，您无需传递代理对象或 Cloud Storage 存储桶。

此部署方法仅适用于 Python。

```python
# Example file structure:
# /agent_directory
#     ├── agent.py
#     ├── requirements.txt

# Example agent_directory/agent.py:
# class MyAgent:
#     def ask(self, question: str) -> str:
#         return f"Answer to {question}"
# root_agent = MyAgent()

remote_agent = client.runtimes.create(
    config={
        "source_packages": source_packages,             # Required.
        "entrypoint_module": entrypoint_module,         # Required.
        "entrypoint_object": entrypoint_object,         # Required.
        "class_methods": class_methods,                 # Required.
        "requirements_file": requirements_file,         # Optional.
        "display_name": display_name,                   # Optional.
        "description": description,                     # Optional.
        "labels": labels,                               # Optional.
        "env_vars": env_vars,                           # Optional.
        "build_options": build_options,                 # Optional.
        "identity_type": identity_type,                 # Optional.
        "service_account": service_account,             # Optional.
        "min_instances": min_instances,                 # Optional.
        "max_instances": max_instances,                 # Optional.
        "resource_limits": resource_limits,             # Optional.
        "container_concurrency": container_concurrency, # Optional
        "encryption_spec": encryption_spec,             # Optional.
        "agent_framework": agent_framework,             # Optional.
    },
)
```

内嵌源代码部署的参数如下：

- `source_packages` (`list[str]`)：要包含在部署中的本地文件或目录路径的列表。`source_packages` 中的文件和目录的总大小不应超过 8MB。
- `entrypoint_module` (`str`)：包含智能体入口点的完全限定 Python 模块名称（例如 `agent_dir.agent`）。
- `entrypoint_object` (`str`)：`entrypoint_module` 中表示代理应用的可调用对象的名称（例如 `root_agent`）。
- `class_methods` (`list[dict]`)：定义智能体公开方法的字典列表。每个字典都包含 `name`、`api_mode` 和可选的 `parameters` 字段。如需详细了解自定义代理的方法，请参阅[列出支持的操作](use-a-custom-agent.md#supported-operations)。

  例如：

  ```python
  class_methods = [
      {
          "name": "method_name",
          "api_mode": "",  # Options: "", "async", "async_stream", "stream", "bidi_stream"
          "parameters": {
              "type": "object",
              "properties": {
                  "param1": {"type": "string", "description": "Description of param1"},
                  "param2": {"type": "integer"}
              },
              "required": ["param1"]
          }
      }
  ]
  ```
- `requirements_file` (`str`)：可选：`source_packages` 中指定的路径内的 pip requirements 文件的路径。默认值为打包源代码根目录下的 `requirements.txt`。

部署需要几分钟时间完成，在此期间，系统会在后台执行以下步骤：

1. Agent Platform SDK 会为 `source_packages` 中指定的路径创建 `tar.gz` 归档。
2. 此归档会经过编码，并直接发送到 Agent Platform API。
3. Agent Runtime 服务接收归档文件，将其解压缩，从 `requirements_file`（如果提供）安装依赖项，并使用指定的 `entrypoint_module` 和 `entrypoint_object` 启动智能体应用。

部署延迟时间取决于安装所需软件包花费的总时间。部署后，`remote_agent` 对应于在 Agent Platform 上运行的 `local_agent` 的实例，您可以查询或删除该实例。

`remote_agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含已部署智能体相关信息的 [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。
            您还可以调用 `remote_agent.operation_schemas()` 来返回 `remote_agent` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)。
- 允许异步服务交互的 [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)。

### Dockerfile

在智能体平台上从 Dockerfile 部署与从源文件部署类似，不同之处在于您需要在源文件中包含 `Dockerfile`，并在配置中指定 `image_spec`，而不是 `entrypoint_module`、`entrypoint_object` 和 `requirements_file`。通过 Dockerfile 构建的容器必须在端口 `8080` 上的 `0.0.0.0` 上监听 HTTP 请求，并遵循[运行时合同](runtime-contract.md)。

您可以将此部署方法与任何语言搭配使用。

首先，在项目目录的根目录下创建一个 `Dockerfile`，用于安装依赖项并在 `0.0.0.0:8080` 上启动 HTTP 服务器：

#### Python

```docker
FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

# Start an ADK API server or custom FastAPI server on 0.0.0.0:8080:
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

#### Go

```docker
FROM golang:1.24 AS builder
WORKDIR /app

COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -o /app/server .

FROM gcr.io/distroless/static-debian12
WORKDIR /app
COPY --from=builder /app/server /app/server

EXPOSE 8080

# For an ADK Go agent using the built-in launcher:
# CMD ["/app/server", "web", "-host", "0.0.0.0", "-port", "8080", "agentengine"]
# For a custom Go HTTP server listening on 0.0.0.0:8080:
CMD ["/app/server"]
```

#### TypeScript

```docker
FROM node:22-slim
WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

EXPOSE 8080

# For an ADK TypeScript agent (with @google/adk-devtools in package.json):
# CMD ["npx", "adk", "api_server", "/app/agents/my_agent", "--host=0.0.0.0", "--port=8080"]
# For a custom Node.js HTTP server listening on 0.0.0.0:8080:
CMD ["node", "dist/index.js"]
```

#### Java

```docker
FROM maven:3.9-eclipse-temurin-17
WORKDIR /app

COPY pom.xml .
COPY src ./src
RUN mvn package -DskipTests

EXPOSE 8080

# For an ADK Java agent using AdkWebServer (set --server.address=0.0.0.0):
# CMD ["sh", "-c", "mvn exec:java -Dexec.mainClass=com.google.adk.web.AdkWebServer -Dexec.args='--server.address=0.0.0.0 --server.port=${PORT:-8080} --adk.agents.source-dir=.'"]
# For a packaged Java HTTP server JAR listening on 0.0.0.0:8080:
CMD ["java", "-jar", "target/app.jar"]
```

如果您的容器实现了[运行时协定](runtime-contract.md)路由端点（`/api/reasoning_engine` 和 `/api/stream_reasoning_engine`，ADK Go `agentengine` 启动器也会公开这些端点），请在 [`class_methods`](runtime-contract.md#class-methods)（或 REST 中的 `spec.classMethods`）中声明支持的操作，以便您可以通过标准 `query` 和 `streamQuery` 请求调用代理。如果您的容器运行 ADK API 服务器（例如 TypeScript 的 `npx adk api_server` 或 Java 的 `AdkWebServer`），请通过[底层 API 代理](use-an-agent.md#use_deployed_agents_through_their_underlying_api)（`/api/run` 和 `/api/run_sse`）调用其 `/run` 和 `/run_sse` 端点。

接下来，使用 Agent Platform SDK、REST API 或 [Terraform](use-terraform.md#deploy-dockerfile)，从本地源文件和 `Dockerfile` 部署智能体：

#### Agent Platform SDK

```python
# Example file structure:
# /current_directory
#     ├── agent.py
#     ├── main.py
#     ├── requirements.txt
#     ├── Dockerfile
#
# For other languages, pass your project's source files and Dockerfile in source_packages:
#   Go:         ["main.go", "go.mod", "go.sum", "Dockerfile"]
#   TypeScript: ["src", "package.json", "package-lock.json", "tsconfig.json", "Dockerfile"]
#   Java:       ["src", "pom.xml", "Dockerfile"]

remote_agent = client.runtimes.create(
    config={
        "source_packages": [
            "agent.py",
            "main.py",
            "requirements.txt",
            "Dockerfile",
        ],
        "image_spec": {},  # tells Agent Runtime to use the Dockerfile
        # Optional: declare class_methods if your container implements /api/reasoning_engine or /api/stream_reasoning_engine
        # "class_methods": class_methods,
        # Other optional configs
        "display_name": "Dockerfile agent",
    }
)
```

部署延迟时间取决于构建容器映像和安装所需软件包花费的总时间。部署后，`remote_agent` 对应于在 Agent Platform 上运行的代理，您可以查询或删除该代理。

`remote_agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含已部署智能体相关信息的 [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。
                  您还可以调用 `remote_agent.operation_schemas()` 来返回 `remote_agent` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)。
- 允许异步服务交互的 [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)。

#### REST

将 `Dockerfile` 和应用源文件打包到 `.tar.gz` 归档（最大 8 MB）的根级，对归档进行 base64 编码，然后向 [`reasoningEngines.create`](../../reference/rest/v1/projects.locations.reasoningEngines/create.md) 方法发送 `POST` 请求：

```bash
# Package your Dockerfile and source files at the root of a tar.gz archive
# (replace main.py and requirements.txt with your project's source files):
tar -czf /tmp/source.tar.gz Dockerfile main.py requirements.txt

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines" \
  -d "{
    \"displayName\": \"Dockerfile agent\",
    \"spec\": {
      \"sourceCodeSpec\": {
        \"inlineSource\": {
          \"sourceArchive\": \"$(base64 < /tmp/source.tar.gz | tr -d '\n')\"
        },
        \"imageSpec\": {}
      }
    }
  }"
```

该请求会返回一个[长时间运行的 `Operation`](../../reference/rest/v1/projects.locations.operations.md)，在容器构建和部署完成后，该操作会解析为已部署的 [`ReasoningEngine`](../../reference/rest/v1/projects.locations.reasoningEngines.md#ReasoningEngine) 资源。

### 容器映像

如需从容器映像进行部署，请先按照[自带容器](../../build/runtime/setup.md#byoc)的设置说明构建映像并将其推送到 Artifact Registry。如果您使用 Agent Platform SDK 创建 Agent Platform 实例，请务必安装满足 `>=1.144` 要求的 `google-cloud-aiplatform` 版本。容器映像必须在端口 `8080` 上的 `0.0.0.0` 上监听 HTTP 请求，并遵循[运行时合同](runtime-contract.md)。

您可以将此部署方法与任何语言搭配使用。

以下示例展示了用于构建监听 `0.0.0.0:8080` 的容器映像的 `Dockerfile`：

#### Python

```docker
FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

# Start an ADK API server or custom FastAPI server on 0.0.0.0:8080:
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

#### Go

```docker
FROM golang:1.24 AS builder
WORKDIR /app

COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -o /app/server .

FROM gcr.io/distroless/static-debian12
WORKDIR /app
COPY --from=builder /app/server /app/server

EXPOSE 8080

# For an ADK Go agent using the built-in launcher:
# CMD ["/app/server", "web", "-host", "0.0.0.0", "-port", "8080", "agentengine"]
# For a custom Go HTTP server listening on 0.0.0.0:8080:
CMD ["/app/server"]
```

#### TypeScript

```docker
FROM node:22-slim
WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

EXPOSE 8080

# For an ADK TypeScript agent (with @google/adk-devtools in package.json):
# CMD ["npx", "adk", "api_server", "/app/agents/my_agent", "--host=0.0.0.0", "--port=8080"]
# For a custom Node.js HTTP server listening on 0.0.0.0:8080:
CMD ["node", "dist/index.js"]
```

#### Java

```docker
FROM maven:3.9-eclipse-temurin-17
WORKDIR /app

COPY pom.xml .
COPY src ./src
RUN mvn package -DskipTests

EXPOSE 8080

# For an ADK Java agent using AdkWebServer (set --server.address=0.0.0.0):
# CMD ["sh", "-c", "mvn exec:java -Dexec.mainClass=com.google.adk.web.AdkWebServer -Dexec.args='--server.address=0.0.0.0 --server.port=${PORT:-8080} --adk.agents.source-dir=.'"]
# For a packaged Java HTTP server JAR listening on 0.0.0.0:8080:
CMD ["java", "-jar", "target/app.jar"]
```

如果您的容器实现了[运行时协定](runtime-contract.md)路由端点（`/api/reasoning_engine` 和 `/api/stream_reasoning_engine`，ADK Go `agentengine` 启动器也会公开这些端点），请在 [`class_methods`](runtime-contract.md#class-methods)（或 REST 中的 `spec.classMethods`）中声明支持的操作，以便您可以通过标准 `query` 和 `streamQuery` 请求调用代理。如果您的容器运行 ADK API 服务器（例如 TypeScript 的 `npx adk api_server` 或 Java 的 `AdkWebServer`），请通过[底层 API 代理](use-an-agent.md#use_deployed_agents_through_their_underlying_api)（`/api/run` 和 `/api/run_sse`）调用其 `/run` 和 `/run_sse` 端点。

构建容器映像并将其推送到 Artifact Registry 后，使用 Agent Platform SDK、REST API 或 [Terraform](use-terraform.md#deploy-byoc-agent) 部署智能体：

#### Agent Platform SDK

```python
remote_agent = client.runtimes.create(
    config={
        "container_spec": {
            "image_uri": "CONTAINER_IMAGE_URI",
        },
        # Optional: declare class_methods if your container implements /api/reasoning_engine or /api/stream_reasoning_engine
        # "class_methods": class_methods,
        # Other optional configs
        "display_name": "Container image agent",
    },
)
```

其中，`CONTAINER_IMAGE_URI` 对应于 Artifact Registry 中容器映像的 URI（例如 `us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag`）。

部署后，`remote_agent` 对应于在 Agent Platform 上运行的代理，您可以查询或删除该代理。

`remote_agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含已部署智能体相关信息的 [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。
                  您还可以调用 `remote_agent.operation_schemas()` 来返回 `remote_agent` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)。
- 允许异步服务交互的 [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)。

#### REST

向 [`reasoningEngines.create`](../../reference/rest/v1/projects.locations.reasoningEngines/create.md) 方法发送 `POST` 请求：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines" \
  -d '{
    "displayName": "Container image agent",
    "spec": {
      "containerSpec": {
        "imageUri": "CONTAINER_IMAGE_URI"
      }
    }
  }'
```

其中，`CONTAINER_IMAGE_URI` 对应于 Artifact Registry 中容器映像的 URI（例如 `us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag`）。该请求会返回一个[长时间运行的 `Operation`](../../reference/rest/v1/projects.locations.operations.md)，在部署完成后，该操作会解析为已部署的 [`ReasoningEngine`](../../reference/rest/v1/projects.locations.reasoningEngines.md#ReasoningEngine) 资源。

### Agent Platform SDK

如需在 Agent Platform 上部署智能体，请使用 `client.runtimes.create` 传入 `local_agent` 对象以及任何[可选配置](../../index.md#configure-agent)：

```python
remote_agent = client.runtimes.create(
    agent=local_agent,                                  # Optional.
    config={
        "requirements": requirements,                   # Optional.
        "extra_packages": extra_packages,               # Optional.
        "gcs_dir_name": gcs_dir_name,                   # Optional.
        "display_name": display_name,                   # Optional.
        "description": description,                     # Optional.
        "labels": labels,                               # Optional.
        "env_vars": env_vars,                           # Optional.
        "build_options": build_options,                 # Optional.
        "identity_type": identity_type,                 # Optional.
        "service_account": service_account,             # Optional.
        "min_instances": min_instances,                 # Optional.
        "max_instances": max_instances,                 # Optional.
        "resource_limits": resource_limits,             # Optional.
        "container_concurrency": container_concurrency, # Optional
        "encryption_spec": encryption_spec,             # Optional.
        "agent_framework": agent_framework,             # Optional.
    },
)
```

部署需要几分钟时间完成，在此期间，系统会在后台执行以下步骤：

1. 系统会在本地生成以下制品的软件包：

  - `*.pkl`：与 local_agent 对应的 pickle 文件。
  - `requirements.txt`：包含[软件包要求](../../index.md#package-requirements)的文本文件。
  - `dependencies.tar.gz`：包含任何[额外软件包](../../index.md#extra-packages)的 tar 文件。

2. 该软件包会上传到 Cloud Storage（位于相应的[文件夹](../../index.md#gcs-directory)下），用来暂存制品。
3. [PackageSpec](../../reference/rest/v1/projects.locations.reasoningEngines.md#PackageSpec) 中指定了相应制品的 Cloud Storage URI。
4. Agent Runtime 服务会接收请求，并在后端构建容器并启动 HTTP 服务器。

部署延迟时间取决于安装所需软件包花费的总时间。部署后，`remote_agent` 对应于在 Agent Platform 上运行的 `local_agent` 的实例，您可以查询或删除该实例。

`remote_agent` 对象对应于包含以下内容的 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn) 类：

- 包含已部署智能体相关信息的 [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine?hl=zh-cn)。
            您还可以调用 `remote_agent.operation_schemas()` 来返回 `remote_agent` 所支持操作的列表。如需了解详情，请参阅[支持的操作](../../index.md#supported-operations)。
- 允许同步服务交互的 [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes?hl=zh-cn)。
- 允许异步服务交互的 [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes?hl=zh-cn)。

## 可选：获取智能体资源 ID

每个已部署的智能体都有一个唯一标识符。您可以运行以下命令来获取所部署智能体的资源名称：

```python
remote_agent.api_resource.name
```

响应应如以下字符串所示：

```python
"projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/RESOURCE_ID"
```

其中

- `PROJECT_ID` 是所部署智能体运行的 Google Cloud [项目 ID](../../build/runtime/setup.md#project)。
- `LOCATION` 是所部署智能体运行所在的[区域](../../resources/agent-locations.md#supported-regions-agent-engine)。
- `RESOURCE_ID` 是所部署智能体的 ID，以 [`reasoningEngine` 资源](../../reference/rest/v1/projects.locations.reasoningEngines.md)的形式表示。

## 可选：列出支持的操作

每个已部署的智能体都有一份支持的操作列表。您可以使用 [`AgentRuntime.operation_schemas`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime?hl=zh-cn#agentplatform__types_AgentRuntime_operation_schemas) 获取已部署的智能体支持的操作列表：

```python
remote_agent.operation_schemas()
```

每个操作的架构都是一个字典，用于记录您可以调用的代理方法的相关信息。支持的操作集取决于您用于开发智能体的框架：

- [智能体开发套件 (ADK)](use-an-adk-agent.md#supported-operations)
- [Agent2Agent](use-an-a2a-agent.md#supported-operations)
- [LangChain](use-a-langchain-agent.md#supported-operations)
- [LangGraph](use-a-langgraph-agent.md#supported-operations)
- [AG2](use-an-ag2-agent.md#supported-operations)
- [LlamaIndex](use-a-llamaindex-agent.md#supported-operations)
- [自定义](use-a-custom-agent.md#query-operations)

## 可选：为所部署的智能体授予权限

如果需要向所部署的智能体授予任何其他权限，请按照[为智能体设置身份和权限](../../build/runtime/setup.md#identity-and-permissions)中的说明操作。

## 可选：使用企业基础架构部署智能体

如需在包含安全和治理层的完整环境中部署智能体，请复制并自定义以下 Application Design Center 模板：

- [Simple Agent Platform](https://docs.cloud.google.com/application-design-center/docs/simple-agent-platform?hl=zh-cn)。
- [具有治理功能的 Agent Platform](https://docs.cloud.google.com/application-design-center/docs/agent-platform-with-governance?hl=zh-cn)。

## 后续步骤

        指南

### [管理已部署的代理](manage-deployed-agents.md)

了解如何管理已部署到 Agent Platform 托管式运行时的智能体。

        指南

### [使用智能体](use-an-agent.md)

将智能体与 Agent Platform Runtime 搭配使用。
