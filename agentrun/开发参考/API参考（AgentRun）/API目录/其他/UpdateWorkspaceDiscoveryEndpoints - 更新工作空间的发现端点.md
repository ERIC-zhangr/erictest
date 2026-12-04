# UpdateWorkspaceDiscoveryEndpoints - 更新工作空间的发现端点

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateworkspacediscoveryendpoints
- 更新时间：2026-08-22 18:20:25

获取工作空间下的发现端点

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateWorkspaceDiscoveryEndpoints)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/UpdateWorkspaceDiscoveryEndpoints)

## **授权信息**

当前API暂无授权信息透出。

## 请求语法

```
PUT /2025-09-10/workspaces/{workspaceId}/discovery/endpoints HTTP/1.1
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
| body | UpdateDiscoveryEndpointsInput | 否 | 更新发现端点配置 |  |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | GetDiscoveryEndpointsResult | 返回结果 |  |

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

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/UpdateWorkspaceDiscoveryEndpoints#workbench-doc-change-demo)。
