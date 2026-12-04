发布Skill到Skills空间。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：PublishSkillToSkillSpace`

要执行的操作，取值：PublishSkillToSkillSpace。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SkillSpaces** string[] 必选 `示例值：ss-yed0d8u1ogo2****`

Skills空间ID，支持输入多个。

**Skills** object[] 必选 `示例值：--`

Skill信息，支持输入多个。

**SkillId** string 必选 `示例值：s-yed19lc8ow54****`

Skill ID。

**Version** string 必选 `示例值：v1`

Skill版本号。

## 返回参数

本接口无特有的返回参数。更多信息请见[返回结构](https://www.volcengine.com/docs/6369/80336)。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=PublishSkillToSkillSpace&Version=2025-10-30 HTTP/1.1
{
  "SkillSpaces": [
    "ss-yed0d8u1ogo2****"
  ],
  "Skills": [
    {
      "SkillId": "s-yed19lc8ow54****",
      "Version": "v1"
    }
  ]
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20260106152534102041225212B7F238",
    "Action": "PublishSkillToSkillSpace",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {}
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
