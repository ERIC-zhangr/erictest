查询预置Skill版本详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetSharingSkillVersion`

要执行的操作，取值：GetSharingSkillVersion。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Id** string 必选 `示例值：s-yed19lc8ow54****`

Skill ID。

**SkillVersion** string `可选` `示例值：v1`

Skill的版本号，不传则默认获取最新版本。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Id** string `示例值：s-yed19lc8ow54****`

Skill ID。

**Name** string `示例值：name1`

Skill的名称。

**Status** string `示例值：creating`

Skill版本的状态。取值：

* creating：创建中。

* running：运行中。

* failed：不可用，表示版本创建失败。

**Description** string `示例值：description1`

Skill的描述。

**Version** string `示例值：v1`

Skill的版本号。

**CreateTimeStamp** string `示例值：1767528835`

Skill的创建时间（Unix 时间戳格式）。

**UpdateTimeStamp** string `示例值：1767528835`

Skill的更新时间（Unix 时间戳格式）。

**SkillMd** string `示例值：--`

Skill的markdown文件详情。

**TosPath** string `示例值：https://agentkit-platform.tos-cn-beijing.volces.com/uploads/***/***.zip`

Skill.md ZIP文件在TOS中的地址。

**BucketName** string `示例值：agentkit-platform-534***`

Skill.md ZIP文件在TOS桶（Bucket）的名称。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=GetSharingSkillVersion&Version=2025-10-30 HTTP/1.1
{
  "Id": "s-yed19lc8ow54****",
  "SkillVersion": "v1"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202601061745471311871****",
    "Action": "GetSharingSkillVersion",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Id": "s-yed19lc8ow54****",
    "Name": "name1",
    "Status": "creating",
    "Description": "description1",
    "Version": "v1",
    "CreateTimeStamp": "1767528835",
    "UpdateTimeStamp": "1767528835",
    "SkillMd": "# PDF Processing\n\n## Quick start\n\nExtract text with pdfplumber:\n[code example]\n\n## Advanced features\n\n- **Form filling**: See [FORMS.md](FORMS.md) for complete guide\n- **API reference**: See [REFERENCE.md](REFERENCE.md) for all methods\n- **Examples**: See [EXAMPLES.md](EXAMPLES.md) for common patterns",
    "TosPath": "https://agentkit-platform.tos-cn-beijing.volces.com/uploads/test/test.zip",
    "BucketName": "agentkit-platform-534***"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidParameter |The specified parameter %s is invalid. |请求参数值不合法。请检查参数值的正确性后重试。 |
|404 |ResourceNotFound |The specified resource cannot be found. |找不到对应资源。 |
|500 |InternalError |The request has failed due to an unknown error. |内部错误。 |
