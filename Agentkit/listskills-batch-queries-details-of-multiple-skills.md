通过自定义筛选条件批量查询Skill详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSkills`

要执行的操作，取值：ListSkills。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

**Filter** object `可选` `示例值：--`

Skill的过滤条件。不填则默认返回所有符合条件的Skill。

**Status** string[] `可选` `示例值：creating`

Skill的状态。Skill的状态由其版本的状态决定，取值：

* creating：创建中，表示Skill中只有一个版本，且版本正在创建中。

* failed：不可用，表示Skill中所有版本均不可用。

* updating：更新中，表示Skill中不止一个版本，且至少一个版本正在创建中。

* running：运行中，表示Skill中各版本处于上述之外的状态。

**Name** string `可选` `示例值：algorithmic-art`

Skill的名称。

**Id** string `可选` `示例值：s-yed19lc8ow54****`

Skill的ID。

**TagFilters** object[] `可选` `示例值：--`

所属标签。

**Key** string 必选 `示例值：key01`

标签键。

**Values** string[] 必选 `示例值：value01`

标签值。传入多个值时使用“,”间隔，过滤时按照“或”的关系。

**ProjectName** string `可选` `示例值：default`

所属项目名称。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**TotalCount** integer `示例值：1`

符合条件的Skill总个数。

**Items** object[] `示例值：--`

Skill详情。

**Id** string `示例值：s-yed19lc8ow54****`

Skill的ID。

**Name** string `示例值：name1`

Skill的名称。

**Status** string `示例值：creating`

Skill的状态。

**Description** string `示例值：description1`

Skill的描述。

**CreateTimeStamp** string `示例值：1767528835`

Skill的创建时间（Unix 时间戳格式）。

**UpdateTimeStamp** string `示例值：1767528835`

Skill的更新时间（Unix 时间戳格式）。

**Versions** string[] `示例值：v1`

Skill的版本号。

**ProjectName** string `示例值：default`

Skill所属项目名称。

**Tags** object[] `示例值：--`

Skill所属标签。

**Key** string `示例值：key01`

标签键。

**Value** string `示例值：value01`

标签值。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListSkills&Version=2025-10-30 HTTP/1.1
{
  "PageNumber": 1,
  "PageSize": 10,
  "Filter": {
    "Status": [
      "creating"
    ],
    "Name": "algorithmic-art",
    "Id": "s-yed19lc8ow54****"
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
    "RequestId": "2026012015343322510****",
    "Action": "ListSkills",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "TotalCount": 1,
    "Items": [
      {
        "Id": "s-yed19lc8ow54****",
        "Name": "name1",
        "Status": "creating",
        "Description": "description1",
        "CreateTimeStamp": "1767528835",
        "UpdateTimeStamp": "1767528835",
        "Versions": [
          "v1"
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
