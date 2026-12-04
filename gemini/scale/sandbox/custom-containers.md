---
title: "自定义容器沙盒概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers?hl=zh-cn
---

标准沙盒提供了一组预定义的库，这些库可为代码执行和计算机使用等特定任务提供开箱即用的解决方案。对于需要特定依赖项、库、自定义工具或专用数据平面接口的智能体工作负载，您可以提供自己的容器映像（也称为自带容器或 BYOC）。借助此功能，您可以在安全的沙盒环境中运行自定义工作负载。

## 准备工作

设置项目、映像存储库和权限。

### 设置容器映像

1. **构建容器映像**：创建包含自定义环境的 Docker 映像。为确保与 Gemini Enterprise Agent Platform 沙盒的兼容性，您的自定义映像必须满足以下要求：

  - **操作系统**：基于 Linux（例如 Debian 或 Ubuntu）。
  - **Runner**：必须包含兼容的 runner 或入口点，供 Gemini Enterprise Agent Platform 用于执行命令。
  - **安全性**：不得要求 root 权限或访问受限的系统资源，因为映像将在安全、隔离的沙盒中运行。

2. **将映像添加到 Artifact Registry**：将映像添加到 Google CloudArtifact Registry，以便 Agent Platform 可以访问该映像。在预配沙盒时，提供 Artifact Registry 映像 URI。

### 配置权限

如需允许 Agent Sandbox 从 Artifact Registry 拉取自定义容器映像，请向 Agent Sandbox 服务代理授予包含该映像的制品库的 **[Artifact Registry Reader](https://docs.cloud.google.com/artifact-registry/docs/access-control?hl=zh-cn#roles)** (`roles/artifactregistry.reader`) 角色：

- **Agent Sandbox 服务代理**：`service-PROJECT_NUMBER@gcp-sa-vertex-sandbox.iam.gserviceaccount.com`

将 `PROJECT_NUMBER` 替换为您的项目编号。

如需详细了解如何授予角色，请参阅[向服务代理授予权限](https://docs.cloud.google.com/iam/docs/create-service-agents?hl=zh-cn)。

### 创建 Agent Platform 实例

如果您没有 Agent Platform 实例，请创建一个。

```python
import agentplatform
client = agentplatform.Client(
    project='PROJECT_ID',
    location='LOCATION',
    http_options={
        "api_version": "v1beta1",
    }
)
remote_agent = client.runtimes.create()
remote_agent_name = remote_agent.api_resource.name
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `LOCATION`：Agent Platform 实例的 Google Cloud 区域。请参阅[支持的地区](../../resources/agent-locations.md)。

## 创建自定义容器沙盒

如需创建自定义容器沙盒，您首先需要创建沙盒模板 (`SandboxEnvironmentTemplate`)。创建模板后，Agent Platform 会创建与该模板关联的预热池，以提供更快、更可靠的启动时间。

如需创建模板，请定义一个 `SandboxEnvironmentTemplate` 资源，用于指定自定义容器的配置：

- **容器映像**：托管在 Artifact Registry 中的预构建自定义映像的 URI。
- **端口**：要从容器公开的网络端口。

### 创建模板

```python
# Create a custom sandbox template
templates_client = client.sandboxes.templates

operation = templates_client.create(
    name=remote_agent_name,
    display_name="DISPLAY_NAME",
    config={
        "custom_container_environment": {
            "custom_container_spec": {
                "image_uri": "IMAGE_LOCATION"
            },
            "resources": {
                "requests": {
                    "cpu": "1",
                    "memory": "500Mi"
                },
                "limits": {
                    "cpu": "1",
                    "memory": "500Mi"
                }
            },
            "ports": [
                {
                    "port": PORT_NUMBER,
                    "protocol": "TCP"
                }
            ]
        },
        "egress_control_config": {
            "internet_access": True
        }
    }
)
template_name = operation.response.name
print(f"Template created: {template_name}")
```

### 创建沙盒

定义模板后，您可以通过引用模板资源名称来预配新的沙盒环境。

```python
# Provision a sandbox referencing the template
create_operation = client.sandboxes.create(
    name=remote_agent_name,
    config={
        "sandbox_environment_template": template_name,
        "display_name": "DISPLAY_NAME"
    }
)
sandbox = create_operation.response
print(f"Sandbox environment provisioned: {sandbox.name}")
```

## 后续步骤

- 了解如何[管理沙盒](manage-sandboxes.md)。
- 了解如何[管理沙盒模板](manage-templates.md)。
