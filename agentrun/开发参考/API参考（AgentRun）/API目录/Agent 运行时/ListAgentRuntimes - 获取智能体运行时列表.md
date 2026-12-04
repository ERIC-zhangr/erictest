# ListAgentRuntimes - 获取智能体运行时列表

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listagentruntimes
- 更新时间：2026-10-15 10:44:11

获取智能体运行时列表

## 接口说明

获取当前用户的所有智能体运行时列表，支持按名称、标签等条件过滤，支持分页查询。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListAgentRuntimes)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListAgentRuntimes)

## **授权信息**

下表是API对应的授权信息，可以在RAM权限策略语句的`Action`元素中使用，用来给RAM用户或RAM角色授予调用此API的权限。具体说明如下：

- 操作：是指具体的权限点。
- 访问级别：是指每个操作的访问级别，取值为写入（Write）、读取（Read）或列出（List）。
- 资源类型：是指操作中支持授权的资源类型。具体说明如下：

  - 对于必选的资源类型，用前面加 \* 表示。
  - 对于不支持资源级授权的操作，用`全部资源`表示。
- 条件关键字：是指云产品自身定义的条件关键字。
- 关联操作：是指成功执行操作所需要的其他权限。操作者必须同时具备关联操作的权限，操作才能成功。

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **操作** | **访问级别** | **资源类型** | **条件关键字** | **关联操作** |
| agentrun:ListAgentRuntimes | list | \*Agent  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/runtimes/*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/runtimes HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| agentRuntimeName | string | 否 | 按智能体运行时名称过滤 | my-runtime |
| status | string | 否 | 按状态过滤 | READY,CREATING |
| systemTags | string | 否 | 按系统标签过滤 | acs:ecs:tag1,acs:ecs:tag2 |
| pageNumber | integer | 否 | 页码 | 1 |
| pageSize | integer | 否 | 页面大小 | 10 |
| searchMode | string | 否 | 查询模式 | fuzzy |
| resourceGroupId `deprecated` | string | 否 | 资源所属的资源组 ID。 | rg-acfm2pz25js\*\*\*\* |
| workspaceId | string | 否 | 工作空间 ID | ws-1234567890abcdef |
| discoveryResourceGroupId `deprecated` | string | 否 | 服务发现资源组 ID | rg-123456 |
| workspaceIds | string | 否 | 按多个工作空间 ID 过滤，多个 ID 使用半角逗号（,）分隔。 | ws-1234567890abcdef,ws-abcdef1234567890 |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ListAgentRuntimesResult](../../数据结构/ListAgentRuntimesResult.md) | 返回列表结构体的结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "pageNumber": 1,
    "pageSize": 10,
    "total": 100,
    "items": [
      {
        "agentRuntimeId": "ar-1234567890abcdef",
        "agentRuntimeName": "my-agent-runtime",
        "agentRuntimeArn": "acs:agentrun:cn-hangzhou:1760720386195983:runtimes/7a1b6d39-9f8f-4ce2-b9c9-6db1b0b9e169",
        "createdAt": "2025-01-10T10:30:00Z",
        "status": "READY",
        "statusReason": "Runtime is ready for use",
        "lastUpdatedAt": "2025-01-10T11:45:00Z",
        "description": "AI agent runtime for customer service automation",
        "executionRoleArn": "acs:ram::1760720386195983:role/AgentRunExecutionRole",
        "credentialName": "my-credential",
        "externalAgentEndpointUrl": "https://external-agent.example.com/api",
        "agentRuntimeVersion": "1",
        "artifactType": "Code",
        "codeConfiguration": {
          "zipFile": "UEsDBAoAAAAAANF",
          "ossBucketName": "my-agent-code-bucket",
          "ossObjectName": "agent-code-v1.0.zip",
          "checksum": "1234567890123456789",
          "language": "python3.12",
          "command": [
            "main.py"
          ]
        },
        "containerConfiguration": {
          "image": "registry.cn-hangzhou.aliyuncs.com/my-namespace/agent-runtime:latest",
          "imageRegistryType": "ACR",
          "acrInstanceId": "cri-xxxxx",
          "command": [
            "/usr/local/bin/entrypoint.sh"
          ],
          "registryConfig": {
            "authConfig": {
              "userName": "admin",
              "password": "abc***"
            },
            "certConfig": {
              "insecure": false,
              "rootCaCertBase64": "cm9vdF9jYV9jZXJ0X2Jhc2U2NA=="
            },
            "networkConfig": {
              "vpcId": "vpc-xxxxxxxxxxxxx",
              "vSwitchId": "vsw-xxxxxxxxxxxxx",
              "securityGroupId": "sg-xxxxxxxxxxxxx"
            }
          },
          "port": 5000
        },
        "networkConfiguration": {
          "networkMode": "PRIVATE",
          "vpcId": "vpc-1234567890abcdef0",
          "securityGroupId": "sg-1234567890abcdef0",
          "vswitchIds": [
            "vsw-sg-1234567890abcdef0"
          ]
        },
        "protocolConfiguration": {
          "type": "HTTP",
          "protocolSettings": [
            {
              "type": "HTTP",
              "name": "http",
              "config": "{\"key\":\"value\"}",
              "path": "/invoke",
              "pathPrefix": "/v1",
              "headers": "{\"Authorization\":\"Bearer demo-token\"}",
              "method": "GET",
              "inputBodyJsonSchema": "{\"type\":\"object\"}",
              "outputBodyJsonSchema": "{\"type\":\"object\"}",
              "requestContentType": "application/json",
              "responseContentType": "application/json",
              "A2AAgentCard": "{\"name\":\"demo-agent\"}",
              "a2aAgentCard": "{\"name\":\"demo-agent\"}",
              "a2aAgentCardUrl": "https://example.com/.well-known/agent-card.json"
            }
          ]
        },
        "cpu": 2,
        "memory": 2048,
        "diskSize": 10240,
        "port": 8080,
        "sessionConcurrencyLimitPerInstance": 100,
        "logConfiguration": {
          "project": "agent-runtime-logs",
          "logstore": "agent-runtime-logs"
        },
        "healthCheckConfiguration": {
          "httpGetUrl": "/ready",
          "initialDelaySeconds": 30,
          "periodSeconds": 30,
          "timeoutSeconds": 3,
          "failureThreshold": 3,
          "successThreshold": 1
        },
        "sessionIdleTimeoutSeconds": 3600,
        "enableSessionIsolation": false,
        "disableOndemand": false,
        "disableSessionAffinity": false,
        "sessionAffinityType": "GENERATED_COOKIE",
        "headerFieldName": "x-agentrun-session-id",
        "resourceGroupId": "rg-acfm2pz25js****",
        "workspaceId": "ws-1234567890abcdef",
        "nasConfig": {
          "groupId": 100,
          "mountPoints": [
            {
              "enableTLS": true,
              "mountDir": "/home/test",
              "serverAddr": "***-uni85.cn-hangzhou.nas.com:/"
            }
          ],
          "userId": 100
        },
        "ossMountConfig": {
          "mountPoints": [
            {
              "bucketName": "my-bucket",
              "bucketPath": "/my-dir",
              "endpoint": "http://oss-cn-shanghai.aliyuncs.com",
              "mountDir": "/mnt/dir",
              "readOnly": true
            }
          ]
        },
        "environmentVariables": {
          "key": "ENV_VAR1=value1,ENV_VAR2=value2"
        },
        "systemTags": [
          "system-tag-1,system-tag-2"
        ],
        "agentIdentityEnabled": "true",
        "agentIdentityConfig": {
          "identityProviderName": "default-identity-provider",
          "workloadIdentityName": "default-workload-identity"
        },
        "edition": "standard"
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListAgentRuntimes#workbench-doc-change-demo)。
