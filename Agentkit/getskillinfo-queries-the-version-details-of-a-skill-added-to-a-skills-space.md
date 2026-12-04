查询Skill加入某个Skills空间的版本详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetSkillInfo`

要执行的操作，取值：GetSkillInfo。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SkillName** string 必选 `示例值：name1`

Skill的名称。

**SkillSpaceId** string 必选 `示例值：ss-yedd6r***`

Skill空间的ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**BucketName** string `示例值：agentkit-platform-cn-beijing-2100136406-skill`

Skill.md ZIP文件在TOS桶（Bucket）的名称。

**SkillName** string `示例值：name1`

Skill的名称。

**Description** string `示例值：description`

Skill的描述。

**SkillMd** string `示例值：--`

Skill的markdown文件详情。

**TosPath** string `示例值：skills/s-yedf09cutcy6pmyadwtc/v1/algorithmic-art.zip`

Skill.md ZIP文件在TOS中的地址。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=GetSkillInfo&Version=2025-10-30 HTTP/1.1
{
  "SkillName": "name1",
  "SkillSpaceId": "ss-yedd6r***"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202601061857461902120992****",
    "Action": "GetSkillInfo",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "SkillName": "name1",
    "Description": "description",
    "SkillMd": "# PDF Processing\n\n## Quick start\n\nExtract text with pdfplumber:\n[code example]\n\n## Advanced features\n\n- **Form filling**: See [FORMS.md](FORMS.md) for complete guide\n- **API reference**: See [REFERENCE.md](REFERENCE.md) for all methods\n- **Examples**: See [EXAMPLES.md](EXAMPLES.md) for common patterns",
    "TosPath": "skills/test.zip",
    "BucketName": "agentkit-platform-1234"
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
