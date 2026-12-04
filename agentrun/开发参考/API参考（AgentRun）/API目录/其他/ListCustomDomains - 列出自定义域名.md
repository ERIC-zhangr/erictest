# ListCustomDomains - 列出自定义域名

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listcustomdomains
- 更新时间：2026-08-22 18:18:38

获取自定义域名信息列表。

## 调试

[您可以在OpenAPI Explorer中直接运行该接口，免去您计算签名的困扰。运行成功后，OpenAPI Explorer可以自动生成SDK代码示例。](https://api.aliyun.com/api/AgentRun/2025-09-10/ListCustomDomains)

[![](https://img.alicdn.com/tfs/TB16JcyXHr1gK0jSZR0XXbP8XXa-24-26.png)

调试](https://api.aliyun.com/api/AgentRun/2025-09-10/ListCustomDomains)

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
| agentrun:ListCustomDomains | list | \*全部资源  `*` | 无 | 无 |

## 请求语法

```
GET /2025-09-10/agents/custom-domains HTTP/1.1
```

## 请求参数

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **名称** | **类型** | **必填** | **描述** | **示例值** |
| pageSize | integer | 否 | 页面大小 | 20 |
| pageNumber | integer | 否 | 页码 | 1 |
| domainName | string | 否 | 自定义域名 | mydomain.com |
| resourceName | string | 否 | 关联自定义域名的资源名称 | agent-1 |
| resourceType | string | 否 | 关联自定义域名的资源类型  **枚举值：**   - runtime : runtime | runtime |
| domainType | string | 否 | 域名类型筛选参数，枚举值为 STANDARD, SANDBOX |  |

## **返回参数**

|  |  |  |  |
| --- | --- | --- | --- |
| **名称** | **类型** | **描述** | **示例值** |
|  | ListCustomDomainsResult | 自定义域名信息 |  |

## 示例

正常返回示例

`JSON`格式

```
{
  "code": "",
  "requestId": "",
  "data": {
    "pageSize": 0,
    "pageNumber": 0,
    "total": 0,
    "items": [
      {
        "domainName": "example.com",
        "description": "",
        "protocol": "HTTP",
        "routeConfig": {
          "routes": [
            {
              "path": "/login",
              "resourceName": "",
              "resourceType": "runtime",
              "agentRuntimeEndpointName": "",
              "methods": [
                ""
              ],
              "removeBasePathOnForward": true
            }
          ]
        },
        "certConfig": {
          "certName": "my-cert",
          "certificate": "-----BEGIN CERTIFICATE-----\\nxxxxx\\n-----END CERTIFICATE-----",
          "privateKey": "-----BEGIN RSA PRIVATE KEY-----\\nxxxxx\\n-----END RSA PRIVATE KEY-----"
        },
        "tlsConfig": {
          "minVersion": "TLSv1.2",
          "cipherSuites": [
            ""
          ],
          "maxVersion": "TLSv1.3"
        },
        "createdAt": "2025-01-10T10:30:00Z",
        "updatedAt": "2025-01-10T11:45:00Z",
        "domainType": ""
      }
    ]
  }
}
```

## 错误码

访问[错误中心](https://api.aliyun.com/document/AgentRun/2025-09-10/errorCode)查看更多错误码。

## **变更历史**

更多信息，参考[变更详情](https://api.aliyun.com/document/AgentRun/2025-09-10/ListCustomDomains#workbench-doc-change-demo)。
