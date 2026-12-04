查询已绑定标签的资源。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListTagsForResources`

要执行的操作，取值：ListTagsForResources。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**MaxResults** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 最大值：100。

* 默认值：10。

**NextToken** string `可选` `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

分页查询凭证，用于标记分页的位置，初次调用该接口时无需设置。下次查询时，取值为上一次API调用返回的NextToken参数值。

**ResourceIds.N** string[] 必选 `示例值：ResourceIds.1=i-l8u0p77yseabkpak****&ResourceIds.2=i-l8u0p7xyseabkbak****`

资源ID。

* 参数 \- N：表示资源的序号，取值范围：1～50。

* 多个资源之间用&分隔。

**ResourceType** string 必选 `示例值：runtime`

资源类型，取值：

* runtime：智能体运行时。

* tool：工具集。

* memory: 记忆库。

* mcpservice: MCP服务。

* mcptoolset: MCP工具集。

**TagFilters.N.Key** string[] `可选` `示例值：TagFilters.1.Key=k1`

根据标签查询资源时指定的标签键。

* 参数 \- N：表示标签键的序号，取值范围：1～10。

* 多个标签键之间用&分隔，不允许重复。

> **说明**

* > 不传则表示查询所有标签。

* > 传入空字符串时，则返回错误码InvalidTagFilterKey.Malformed。

**TagFilters.N.Values.N** string[] `可选` `示例值：TagFilters.1.Values.1=v1&TagFilters.1.Values.2=v2`

根据标签查询资源时指定的标签值。

* 第一个N：表示标签键的序号，取值范围：1～10。

* 第二个N：表示标签值的序号，取值范围：1～3。

* 多个标签值之间用&分隔。

> **说明**

* > 如果传入该参数，则必须先传入`TagFilters.N.Key`。

* > 不传则表示查询同一标签键下的所有标签值。

* > 传入空字符串时，表示查询标签值为空的标签。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**NextToken** string `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

本次调用返回的查询凭证值，返回为空表示该页为末页。

**TagResources** object[] `示例值：--`

由资源及其标签组成的集合。

**ResourceId** string `示例值：8u0p77yseabkpak****`

资源ID。

**ResourceType** string `示例值：runtime`

资源类型。

**TagKey** string `示例值：k1`

资源附加标签的标签键。

**TagValue** string `示例值：v1`

资源附加标签的标签值。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListTagsForResources&Version=2025-10-30 HTTP/1.1
Content-Type: application/json; charset=UTF-8
{
  "MaxResults": 100,
  "NextToken": "NgkdBj6",
  "ResourceType": "CYUKDto",
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20251125162616245153035226AB92A8",
    "Action": "ListTagsForResources",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "NextToken": "vUEd",
    "TagResources": [
      {
        "ResourceId": "ZF3X094xW22",
        "ResourceType": "y",
        "TagKey": "UIEcR0OoBAv",
        "TagValue": "FzQ"
      }
    ]
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.ResourceIds |Resource Ids cannot be empty. |参数ResourceIds不能为空。 |
|400 |MissingParameter.ResourceType |The required parameter ResourceType is not supplied. |参数ResourceType不能为空。 |
