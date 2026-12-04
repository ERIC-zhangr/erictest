为一个或多个资源删除用户标签。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：UntagResources`

要执行的操作，取值：UntagResources。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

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

**TagKeys.N** string[] `可选` `示例值：TagKeys.1=k1`

资源要删除的用户标签的标签键。

* 参数 \- N：表示标签键的序号，取值范围：1～20。

* 多个标签键之间用&分隔。

命名规则如下：

* 不能以任何大小写形式的`volc:`或`sys:`开头。

> `volc:`或`sys:`开头为系统预留标签键禁止创建。

* 只能包含语言字符、数字、空格和英文符号“_”、“.”、“:”、“/”、“=”、“+”、“\-”、“@”。

* 长度限制在1～128个字符之间。

## 返回参数

本接口无特有的返回参数。更多信息请见[返回结构](https://www.volcengine.com/docs/6369/80336)。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=UntagResources&Version=2025-10-30 HTTP/1.1
Content-Type: application/json; charset=UTF-8
{
  "ResourceType": "runtime"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20251125162658193149250187EE6098",
    "Action": "UntagResources",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {}
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.ResourceIds |Resource Ids cannot be empty. |参数ResourceIds不能为空。 |
|400 |MissingParameter.ResourceType |The required parameter ResourceType is not supplied. |参数ResourceType不能为空。 |
