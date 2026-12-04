# DeleteTool - 删除工具

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-deletetool
- 更新时间：2026-10-14 19:29:28

Delete a tool

## 接口说明

删除指定的工具。删除操作不可逆，请谨慎操作。删除工具后，所有引用该工具的 Agent 将无法继续使用该工具。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/DeleteTool)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/DeleteTool)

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
| agentrun:DeleteTool | delete | \*Tool  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}/tools/{#toolName}` | 无 | 无 |

## 请求语法

```
DELETE /2025-09-10/agents/tools/{toolName} HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| toolName | string | 否 | 工具名称 | my-mcp-tool |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |

当前API无需请求参数

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [ToolResult](../../数据结构/ToolResult.md) | 工具返回结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "toolId": "tool-abc123",
    "toolName": "my-mcp-tool",
    "workspaceId": "workspace-xyz789",
    "description": "这是一个用于处理文档的 MCP 工具",
    "toolType": "MCP",
    "createMethod": "MCP_REMOTE",
    "protocolSpec": "{\"openapi\":\"3.0.0\"}",
    "mcpConfig": {
      "sessionAffinity": "MCP_STREAMABLE",
      "sessionAffinityConfig": "{\n  \"sessionAffinity\": \"HeaderFiled\"\n}",
      "proxyEnabled": true,
      "mcpProxyConfiguration": {
        "hooks": [
          {
            "url": "https://examples.com",
            "description": "描述",
            "apiVersion": "2023-03-30",
            "enabled": true,
            "timeout": 3800,
            "event": "PRE_LIST_TOOLS",
            "headers": {
              "key": "X-API_KEY"
            }
          }
        ]
      },
      "boundConfiguration": {
        "boundTools": [
          {
            "toolName": "my-tool",
            "method": "POST",
            "path": "/api/v1/tools",
            "apis": [
              {
                "method": "GET",
                "path": "/v1/invoke"
              }
            ]
          }
        ]
      }
    },
    "status": "Running",
    "statusReason": "test reason",
    "executionRoleArn": "acs:ram::123456789:role/AliyunFCDefaultRole",
    "artifactType": "Code",
    "networkConfiguration": {
      "networkMode": "PRIVATE",
      "vpcId": "vpc-1234567890abcdef0",
      "securityGroupId": "sg-1234567890abcdef0",
      "vswitchIds": [
        "vsw-sg-1234567890abcdef0"
      ]
    },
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
    "logConfiguration": {
      "project": "agent-runtime-logs",
      "logstore": "agent-runtime-logs"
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
    "cpu": 0.5,
    "memory": 512,
    "port": 8080,
    "createdAt": "2025-09-10T10:00:00Z",
    "updatedAt": "2025-09-10T12:00:00Z",
    "credentialName": "my-credential",
    "timeout": 300,
    "environmentVariables": {
      "key": "{'PYTHON_ENVIRONMENT': 'prod'}"
    },
    "agentIdentityEnabled": true,
    "agentIdentityConfig": {
      "authorizationEnabled": true,
      "credentialProviderType": "CUSTOM",
      "credentialProviderArn": "acs:agentrun:cn-hangzhou:1234567890123456:credentialprovider/demo"
    }
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/DeleteTool#workbench-doc-change-demo)。
