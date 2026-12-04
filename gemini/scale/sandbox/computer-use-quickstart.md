---
title: "计算机使用快速入门"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use-quickstart?hl=zh-cn
---

本页面演示了如何通过直接 API 调用来创建和使用 Agent Platform Computer Use 沙盒环境。
在本快速入门中，您将执行以下任务：

- 创建 Agent Platform 实例以访问沙盒。
- 创建计算机使用沙盒。
- 为沙盒生成访问令牌。
- 发送请求以检查状态。
- 清理资源。

## 准备工作

设置您的项目和环境。

### 设置项目

### 获取所需的角色

如需使用沙盒并生成令牌，您需要拥有以下角色：

- 项目的 Agent Platform User (`roles/aiplatform.user`)。
- 用于生成令牌的服务账号的 Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`)。
- 用于生成令牌的服务账号还必须拥有项目的 Agent Platform User (`roles/aiplatform.user`) 角色。

### 安装库

安装 Agent Platform SDK：

```bash
pip install google-cloud-agentplatform>=2.0.1
```

## 创建 Agent Platform 实例

如需使用沙盒，请先创建 Agent Platform 实例。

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
- `LOCATION`：实例所在的区域（例如 `us-central1`）。

如需使用客户管理的加密密钥 (CMEK) 加密沙盒数据，您必须在创建 Agent Platform 实例时配置 CMEK。如需了解详情，请参阅[配置客户管理的加密密钥 (CMEK)](configure-cmek.md)。

## 为计算机使用功能创建模板

创建一个沙盒模板，以便在创建 Computer Use 沙盒时使用。

```python
# Create a default Computer Use sandbox template
templates_client = client.sandboxes.templates
tmplt_operation = templates_client.create(
    name=remote_agent_name,
    display_name='DISPLAY_NAME',
    config={
        "default_container_environment": {
            "default_container_category": "DEFAULT_CONTAINER_CATEGORY_COMPUTER_USE",
        },
        "egress_control_config": {
            "internet_access": True,
        },
    },
)
template_name = tmplt_operation.response.name
print(f"Created template: {template_name}")
```

## 创建 Computer Use 沙盒

基于模板创建沙盒环境。

> **注意** ：默认情况下，沙盒会在 2 小时后过期。您可以在创建沙盒时设置 `ttl` 字段，从而自定义沙盒生命周期。

```python
# Create a sandbox environment referencing the template.
# To customize the lifetime, set `ttl` to a duration string in seconds (for example, "3600s" for 1 hour).
create_operation = client.sandboxes.create(
    name=remote_agent_name,
    config={
        "sandbox_environment_template": template_name,
        "display_name": 'DISPLAY_NAME',
        "ttl": "3600s",  # Optional. Overrides the default 2-hour sandbox lifetime.
    }
)
sandbox = create_operation.response
print(f"Created sandbox environment: {sandbox.name}")
print(f"Sandbox will expire at: {sandbox.expire_time}")
```

## 生成一个访问令牌

如需与沙盒交互，请使用服务账号生成 JSON Web 令牌 (JWT) 访问令牌。

```python
service_account_email = "SERVICE_ACCOUNT_EMAIL"
access_token = client.sandboxes.generate_access_token(
    service_account_email=service_account_email,
)
```

将 `SERVICE_ACCOUNT_EMAIL` 替换为具有 Service Account Token Creator 角色的服务账号的电子邮件地址。

## 向沙盒发送请求

向沙盒 API 服务器发送 HTTP GET 请求，以检查其状态。

```python
response = client.sandboxes.send_command(
    http_method="GET",
    access_token=access_token,
    sandbox_environment=sandbox
)
print(f"Sandbox response: {response.body}")
```

发送 HTTP POST 请求以导航到特定页面。

```python
data = {"command": "Page.navigate", "params": {"url": "https://example.com"}}

response = client.sandboxes.send_command(
    http_method="POST",
    path="cdp",
    access_token=access_token,
    request_dict=data,
    sandbox_environment=sandbox
)
```

下表列出了您可以发送到沙盒的其他方法和路径：

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | / | 获取沙盒健康检查 |
| POST | /tabs | 创建新标签页并返回其详细信息。 |
| GET | /tabs | 列出所有已打开标签页的详细信息。 |
| POST | /tabs/{tab_id}/activate | 将某个标签页设为活动状态，并将其置于前台。 |
| 删除 | /tabs/{tab_id} | 关闭特定标签页。 |
| GET | /cdp_ws_endpoint | 返回 CDP WebSocket 端点路径。 |
| POST | /cdp | 在活动标签页上运行 CDP 命令。 |
| POST | /cdps | 在活动标签页上运行多个 CDP 命令。 |

如需详细了解支持的 CDP 命令和格式，请参阅 [CDP 网站](https://chromedevtools.github.io/devtools-protocol/)。

## 清理

为避免产生费用，请删除在本快速入门中创建的资源。

```python
client.sandboxes.delete(name=sandbox.name)
remote_agent.delete()
```

## 后续步骤

- [Computer Use 沙盒概览](computer-use.md)
- [配置 VPC Service Controls](configure-vpc-sc.md)
- [配置客户管理的加密密钥 (CMEK)](configure-cmek.md)
