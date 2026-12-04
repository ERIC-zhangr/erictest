创建一个Skills空间。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：CreateSkillSpace`

要执行的操作，取值：CreateSkillSpace。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Name** string 必选 `示例值：name1`

Skills空间的名称。取值：

* 最多64个字符。

* 只能包含小写字母、数字和连字符。

* 不能包含XML标签。

* 不能包含保留字：agentkit。

**Description** string `可选` `示例值：description`

Skills空间的描述。取值：

* 最多1024个字符。

* 不能包含XML标签。

* 不填则默认为空。

**Skills** object[] `可选` `示例值：--`

添加的Skill。

**SkillId** string 必选 `示例值：s-yed19lc8ow54****`

Skill ID。

**Version** string 必选 `示例值：v1`

Skill的版本号。

**ProjectName** string `可选` `示例值：default`

Skills空间所属项目名称。

**Tags** object[] `可选` `示例值：--`

Skills空间标签。

**Key** string 必选 `示例值：key01`

标签键。

**Value** string 必选 `示例值：value01`

标签值。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Id** string `示例值：ss-yed0d8u1ogo2****`

Skills空间的ID。

**Tags** object[] `示例值：--`

Skills空间所属标签。

**Key** string `示例值：key01`

标签键。

**Value** string `示例值：value01`

标签值。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=CreateSkillSpace&Version=2025-10-30 HTTP/1.1
{
  "Name": "name1",
  "Description": "description",
  "Skills": [
    {
      "SkillId": "s-yed19lc8ow54****",
      "Version": "v1"
    }
  ],
  "ProjectName": "default",
  "Tags": [
    {
      "Key": "key01",
      "Value": "value01"
    }
  ]
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20260106154054174065147****",
    "Action": "CreateSkillSpace",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Tags": [
      {
        "Key": "key01",
        "Value": "value01"
      }
    ],
    "Id": "ss-yed0d8u1ogo2****"
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
