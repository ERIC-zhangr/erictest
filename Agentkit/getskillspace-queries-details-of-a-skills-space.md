查询Skills空间详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetSkillSpace`

要执行的操作，取值：GetSkillSpace。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Id** string 必选 `示例值：ss-yed0d8u1ogo2****`

Skills空间ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Id** string `示例值：ss-yed0d8u1ogo2****`

Skills空间ID。

**Name** string `示例值：name1`

Skills空间的名称。

**Status** string `示例值：creating`

Skills空间的状态。取值：

* creating：创建中。

* running：运行中。

**Description** string `示例值：description`

Skills空间的描述。

**CreateTimeStamp** string `示例值：1767528835`

Skills空间的创建时间（Unix 时间戳格式）。

**UpdateTimeStamp** string `示例值：1767528835`

Skills空间的更新时间（Unix 时间戳格式）。

**ProjectName** string `示例值：default`

Skills空间所属项目名称。

**Tags** object[] `示例值：--`

Skills空间所属标签。

**Key** string `示例值：key01`

标签键。

**Value** string `示例值：value01`

标签值。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=GetSkillSpace&Version=2025-10-30 HTTP/1.1
{
  "Id": "ss-yed0d8u1ogo2****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202601061854012171602180****",
    "Action": "GetSkillSpace",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Id": "ss-yed0d8u1ogo2****",
    "Name": "name1",
    "Status": "creating",
    "Description": "description",
    "CreateTimeStamp": "1767528835",
    "UpdateTimeStamp": "1767528835",
    "ProjectName": "default",
    "Tags": [
      {
        "Key": "key01",
        "Value": "value01"
      }
    ]
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
