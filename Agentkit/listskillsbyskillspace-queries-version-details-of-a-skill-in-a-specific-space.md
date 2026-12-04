通过自定义筛选条件查询Skills空间已添加的Skill版本详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSkillsBySkillSpace`

要执行的操作，取值：ListSkillsBySkillSpace。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

**Filter** object `可选` `示例值：--`

Skill的过滤条件。不填则默认查询Skills空间中的所有Skill。

**Status** string[] `可选` `示例值：creating`

Skill版本的状态。取值：

* creating：创建中。

* running：运行中。

* failed：不可用，表示版本创建失败。

**Id** string `可选` `示例值：s-yed19lc8ow54****`

Skill的ID。

**Name** string `可选` `示例值：name1`

Skill的名称。

**SkillSpaceId** string 必选 `示例值：ss-yed0d8u1ogo2****`

Skills空间的ID。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Items** object[] `示例值：--`

Skills空间已添加的Skill详情。

**SkillStatus** string `示例值：running`

Skill版本的状态。

**SkillSpaceId** string `示例值：ss-yed0d8u1ogo2****`

Skills空间的ID。

**SkillSpaceName** string `示例值：space01`

Skills空间的名称。

**SkillSpaceDescription** string `示例值：description`

Skills空间的描述。

**SkillSpaceStatus** string `示例值：creating`

Skills空间的状态。取值：

* creating：创建中。

* running：运行中。

**SkillId** string `示例值：s-yed19lc8ow54****`

Skill的ID。

**SkillName** string `示例值：name1`

Skill的名称。

**Version** string `示例值：v1`

Skill的版本号。

**SkillDescription** string `示例值：description`

Skill的描述。

**TotalCount** integer `示例值：1`

符合条件的Skill总个数。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListSkillsBySkillSpace&Version=2025-10-30 HTTP/1.1
{
  "SkillSpaceId": "ss-yed0d8u1ogo2****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202601061821220510072490****",
    "Action": "ListSkillsBySkillSpace",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Items": [
      {
        "SkillStatus": "running",
        "SkillSpaceId": "ss-yed0d8u1ogo2****",
        "SkillSpaceName": "name1",
        "SkillSpaceDescription": "description",
        "SkillSpaceStatus": "creating",
        "SkillId": "s-yed19lc8ow54****",
        "SkillName": "name1",
        "Version": "v1",
        "SkillDescription": "description"
      }
    ],
    "TotalCount": 1
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
