删除知识库。删除只是解除导入，并不会删除对应知识库的资源。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：DeleteKnowledgeBase`

要执行的操作，取值：DeleteKnowledgeBase。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**KnowledgeId** string 必选 `示例值：kb-4yds45****`

知识库ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**KnowledgeId** string `示例值：kb-4yds45****`

知识库ID。

**ProviderKnowledgeId** string `示例值：kb-ye7s2g****`

导入的知识库ID。

**ProviderType** string `示例值：VIKINGDB_KNOWLEDGE`

导入的知识库平台类型。取值：

* VIKINGDB_KNOWLEDGE：Viking知识库。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=DeleteKnowledgeBase&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
  {
    "KnowledgeId": "kb-4yds45***"
  }
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202106111445100102252431000052****",
    "Action": "DeleteKnowledgeBase",
    "Version": "2025-10-10",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "KnowledgeId": "kb-4yds45***",
    "ProviderKnowledgeId": "kb-ye7s2g****",
    "ProviderType": "VIKINGDB_KNOWLEDGE"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.KnowledgeId |The required parameter KnowledgeId is not supplied. |参数KnowledgeId不能为空。 |
