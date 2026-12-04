删除记忆库。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：DeleteMemoryCollection`

要执行的操作，取值：DeleteMemoryCollection。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**MemoryId** string 必选 `示例值：mem-17616225****`

记忆库ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**MemoryId** string `示例值：mem-17616225****`

记忆库ID。

**ProviderCollectionId** string `示例值：mem-294775****`

已导入的记忆库ID。

**ProviderType** string `示例值：MEM0`

导入记忆库的类型，取值：

* MEM0：Mem0记忆库。

* VIKINGDB_MEMORY：Viking长期记忆。

**Status** string `示例值：Ready`

记忆库状态，取值：

* Creating：创建中。

* CreateFailed：创建失败。

* Ready：可用。

* Deleting：删除中。

* DeleteFailed：删除失败。

* Deleted：资源失效。

* Error：错误。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=DeleteMemoryCollection&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
  {
    "MemoryId": "mem-1761138****"
  }
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202106111445100102252431000052****",
    "Action": "DeleteMemoryCollection",
    "Version": "2025-10-10",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "MemoryId": "mem-1761138****",
    "ProviderCollectionId": "mem-294775****",
    "ProviderType": "MEM0",
    "Status": "Deleting"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.MemoryId |The required parameter MemoryId is not supplied. |参数MemoryId不能为空。 |
