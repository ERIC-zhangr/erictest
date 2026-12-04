通过自定义筛选条件批量查询Skills空间详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSkillSpaces`

要执行的操作，取值：ListSkillSpaces。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**PageNumber** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

**PageSize** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**Filter** object `可选` `示例值：--`

Skills空间的过滤条件。不填则默认返回所有符合条件的Skills空间。

**Status** string[] `可选` `示例值：creating`

Skills空间状态。取值：

* creating：创建中。

* running：运行中。

**Name** string `可选` `示例值：name1`

Skills空间的名称。

**Id** string `可选` `示例值：ss-yed0d8u1ogo2****`

Skills空间ID。

**ProjectName** string `可选` `示例值：default`

Skills空间所属项目名称。

**TagFilters** object[] `可选` `示例值：--`

Skills空间所属标签。

**Key** string 必选 `示例值：key01`

标签键。

**Values** string[] 必选 `示例值：value01`

标签值。传入多个值时使用“,”间隔，过滤时按照“或”的关系。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**TotalCount** integer `示例值：1`

符合条件的Skills空间总个数。

**Items** object[] `示例值：--`

Skills空间详情。

**Id** string `示例值：ss-yed0d8u1ogo2****`

Skills空间ID。

**Name** string `示例值：name1`

Skills空间的名称。

**Status** string `示例值：creating`

Skills空间的状态。

**Description** string `示例值：description`

Skills空间的描述。

**CreateTimeStamp** string `示例值：1767528835`

Skills空间的创建时间（Unix 时间戳格式）。

**UpdateTimeStamp** string `示例值：1767528835`

Skills空间的更新时间（Unix 时间戳格式）。

**Relations** object[] `示例值：--`

Skills空间已添加的Skill详情。

**SkillSpaceId** string `示例值：ss-yed0d8u1ogo2****`

Skill已加入的Skills空间ID。

**SkillId** string `示例值：s-yed19lc8ow54****`

Skill的ID。

**SkillName** string `示例值：name1`

Skill的名称。

**SkillDescription** string `示例值：description`

Skill的描述。

**SkillStatus** string `示例值：running`

Skill版本的状态。取值：

* creating：创建中。

* running：运行中。

* failed：不可用，表示版本创建失败。

**Version** string `示例值：v1`

Skill的版本号。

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
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListSkillSpaces&Version=2025-10-30 HTTP/1.1
{
  "PageNumber": 10,
  "PageSize": 1,
  "Filter": {
    "Status": [
      "creating"
    ],
    "Name": "name1",
    "Id": "ss-yed0d8u1ogo2****"
  },
 "TagFilters": [
    {
      "Key": "key01",
      "Values": "value01"
    }
  ],
  "ProjectName": "default"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20260106185205099181230****",
    "Action": "ListSkillSpaces",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "TotalCount": 1,
    "Items": [
      {
        "Id": "ss-yed0d8u1ogo2****",
        "Name": "name1",
        "Status": "creating",
        "Description": "description",
        "CreateTimeStamp": "1767528835",
        "UpdateTimeStamp": "1767528835",
        "Relations": [
          {
            "SkillDescription": "description"
            "SkillId": "s-yed19lc8ow54****",
            "SkillName": "name1",
            "SkillSpaceId": "ss-yed0d8u1ogo2****",
            "SkillStatus": "running",
            "Version": "v1",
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
    ]
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
