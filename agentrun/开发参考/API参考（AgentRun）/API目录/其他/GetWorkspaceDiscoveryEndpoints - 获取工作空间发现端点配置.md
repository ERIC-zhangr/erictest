# GetWorkspaceDiscoveryEndpoints - 获取工作空间发现端点配置

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-getworkspacediscoveryendpoints
- 更新时间：2026-08-22 18:20:04

获取工作空间下的发现端点

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/GetWorkspaceDiscoveryEndpoints)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/GetWorkspaceDiscoveryEndpoints)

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
| agentrun:GetWorkspaceDiscoveryEndpoints | get | \*Workspace  `acs:agentrun:{#regionId}:{#accountId}:workspaces/{#workspaceName}` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/workspaces/{workspaceId}/discovery/endpoints HTTP/1.1
```

## 路径参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| workspaceId | string | 否 | 工作空间 ID | ws-1234567890abcdef |

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |

当前API无需请求参数

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | GetDiscoveryEndpointsResult | 发现端点配置结果 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "",
  "requestId": "",
  "data": {
    "credentialName": "",
    "discoveryEndpoints": [
      {
        "name": "",
        "agentEndpointConfigs": [
          {
            "agentName": "",
            "endpointName": "",
            "endpointUrl": "",
            "customDomainUrl": ""
          }
        ],
        "credentialName": "",
        "returnAgentCredentialContent": true
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/GetWorkspaceDiscoveryEndpoints#workbench-doc-change-demo)。
