批量查询预置Skill的版本信息。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSharingSkillVersions`

要执行的操作，取值：ListSharingSkillVersions。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Id** string 必选 `示例值：s-yed19lc8ow54****`

Skill的ID。

**PageNumber** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

**PageSize** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**TotalCount** integer `示例值：1`

符合条件的版本总个数。

**Items** object[] `示例值：--`

版本详情。

**Id** string `示例值：s-yed19lc8ow54****`

Skill的ID。

**Name** string `示例值：test`

Skill的名称。

**Status** string `示例值：running`

Skill版本的状态。取值：

* creating：创建中。

* running：运行中。

* failed：不可用，表示版本创建失败。

**Description** string `示例值：description`

Skill的描述。

**Version** string `示例值：v1`

Skill的版本号。

**CreateTimeStamp** string `示例值：1767595285`

Skill的创建时间（Unix 时间戳格式）。

**UpdateTimeStamp** string `示例值：1767595285`

Skill的更新时间（Unix 时间戳格式）。

**Relations** object[] `示例值：--`

Skill版本关联的Skill和Skills空间详情。

**SkillStatus** string `示例值：running`

Skill的状态。Skill的状态由其版本的状态决定，取值：

* creating：创建中，表示Skill中只有一个版本，且版本正在创建中。

* failed：不可用，表示Skill中所有版本均不可用。

* updating：更新中，表示Skill中不止一个版本，且至少一个版本正在创建中。

* running：运行中，表示Skill中各版本处于上述之外的状态。

**SkillSpaceId** string `示例值：ss-yed0d8u1ogo2****`

Skills空间ID。

**SkillSpaceName** string `示例值：name1`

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

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListSharingSkillVersions&Version=2025-10-30 HTTP/1.1
{
  "Id": "s-yed19lc8ow54****",
  "PageNumber": 1,
  "PageSize": 10,
}
```

## 返回示例

```json
{
    "ResponseMetadata": {
        "RequestId": "20260107164731FCD65E6EC9B****",
        "Action": "ListSharingSkillVersions",
        "Version": "2025-10-30",
        "Service": "agentkit_stg"
    },
    "Result": {
        "Items": [
            {
                "Id": "s-yed19lc8ow54****",
                "Name": "algorithmic-art-4",
                "Status": "running",
                "Description": "description",
                "Version": "v1"
                "CreateTimeStamp": "1767595284",
                "UpdateTimeStamp": "1767595285",
                "Relations": [],
            }
        ],
        "TotalCount": 1
    }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
