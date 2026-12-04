# ActivateTemplateMCP - 启用 TemplateMCP 服务

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-activatetemplatemcp
- 更新时间：2026-08-22 18:05:07

启用 沙箱 MCP 服务，用于客户端通过MCP协议进行访问沙箱。

## 接口说明

启动后，会自动部署沙箱模板对应的 MCP 服务函数，MCP 服务保证 mcp-session-id 和 SandboxID 的唯一映射。MCP client 执行工具调用时，MCP 服务会自动创建 Sandbox

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ActivateTemplateMCP)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ActivateTemplateMCP)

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
| agentrun:ActivateTemplateMCP | update | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
PATCH /2025-09-10/templates/{templateName}/mcp/activate HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| templateName | string | 否 | 模板名称 | demo-template |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| body | object | 否 | 请求 Body。 |  |
| enabledTools | array | 否 | 启用的工具列表 |  |
|  | string | 否 | enabledTools | ["health","run\_code","list\_contexts","create\_context","get\_context","delete\_context","read\_file","write\_file","file\_system\_list","file\_system\_stat","file\_system\_download","file\_system\_mkdir","file\_system\_move","file\_system\_remove","file\_system\_upload","process\_exec\_cmd","process\_tty","process\_list","process\_stat","process\_kill"] |
| transport | string | 否 | 传输协议 | streamable-http |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | [TemplateResult](../../../数据结构/TemplateResult.md) | 沙箱模板详情 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "SUCCESS",
  "requestId": "F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E",
  "data": {
    "templateId": "996ffd5e-003f-4700-9f24-9e2a1c19019b.schema",
    "templateName": "browser-1767874121726",
    "templateVersion": "预留",
    "cpu": 4,
    "memory": 4096,
    "templateArn": "acs:agentrun:cn-hangzhou:12345678:templates/efb6de2f-1814-42a2-b7f3-474a0e0b3a48",
    "createdAt": "2026-01-15T17:12:59.375168+08:00",
    "lastUpdatedAt": "2026-01-15T17:12:59.375168+08:00",
    "status": "READY",
    "statusReason": "SDK Error",
    "executionRoleArn": "acs:agentrun:cn-hangzhou:12345678:templates/efb6de2f-1814-42a2-b7f3-474a0e0b3a48",
    "templateType": "Browser",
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
    "credentialConfiguration": {
      "credentialName": "deepagent-key"
    },
    "logConfiguration": {
      "project": "agent-runtime-logs",
      "logstore": "agent-runtime-logs"
    },
    "sandboxIdleTimeoutInSeconds": "1800",
    "sandboxTTLInSeconds": "已弃用",
    "resourceName": "agentrun-f2570dd4-c8a2-452c-8bd5-4ef74b0a69b5",
    "mcpOptions": {
      "transport": "streamable-http",
      "enabledTools": [
        "execute_code"
      ]
    },
    "mcpState": {
      "status": "CREATING",
      "statusReason": "SDK Error",
      "accessEndpoint": "/mcp"
    },
    "diskSize": 10240,
    "description": "template描述",
    "allowAnonymousManage": true,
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
    "enableAgent": true,
    "workspaceId": "1e546db8-xxxx-xxxx-9be1-5a1351cdac95",
    "scalingStatus": {
      "minInstances": 1,
      "targetInstances": 2,
      "currentInstances": 2,
      "currentError": "error",
      "scheduledPolicies": [
        {
          "name": "scale-up-morning",
          "startTime": "2024-01-01T08:00:00",
          "endTime": "2024-01-01T08:00:00",
          "scheduleExpression": "cron(0 8 * * ? *)",
          "timeZone": "Asia/Shanghai",
          "target": 20
        }
      ]
    },
    "enablePreStop": true,
    "preStopTimeoutInSeconds": 5,
    "disablePublicNetworkAccess": true,
    "environmentVariables": {
      "key": "{'FCTEST_IDE_ENV': 'IDE'}"
    },
    "templateConfiguration": {
      "key": "{\"example\":\"test\"}"
    },
    "ossConfiguration": [
      {
        "bucketName": "a-test-oss",
        "prefix": "/",
        "mountPoint": "/mnt/oss1",
        "permission": "READ_WRITE",
        "region": "ch-hangzhou",
        "endpoint": "http://oss-cn-hangzhou.aliyuncs.com"
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ActivateTemplateMCP#workbench-doc-change-demo)。
