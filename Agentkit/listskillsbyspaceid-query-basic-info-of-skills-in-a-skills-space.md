通过Skills空间查询已添加的Skill的基本信息。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSkillsBySpaceId`

要执行的操作，取值：ListSkillsBySpaceId。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SkillSpaceId** string 必选 `示例值：ss-yedd6rcsu8****`

Skills空间的ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Items** object[] `示例值：--`

Skill详情。

**Name** string `示例值：name1`

Skill的名称。

**Description** string `示例值：description`

Skill的描述。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListSkillsBySpaceId&Version=2025-10-30 HTTP/1.1
{
  "SkillSpaceId": "ss-yedd6rcsu8****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "2026010618563002****8",
    "Action": "ListSkillsBySpaceId",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Items": [
      {
        "Name": "name1",
        "Description": "description"
      }
    ]
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
