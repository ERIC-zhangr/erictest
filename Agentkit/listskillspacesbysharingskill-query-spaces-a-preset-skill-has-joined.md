通过自定义筛选条件查询预置Skill已加入的Skills空间详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListSkillSpacesBySharingSkill`

要执行的操作，取值：ListSkillSpacesBySharingSkill。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SkillId** string 必选 `示例值：s-yed19lc8ow54****`

Skill ID。

**SkillVersion** string `可选` `示例值：v1`

Skill的版本号。不传则默认获取所有版本。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

**Filter** object `可选` `示例值：--`

Skills空间的过滤条件。不填则默认查询Skill加入的所有Skills空间。

**Status** string[] `可选` `示例值：creating`

Skills空间的状态。取值：

* creating：创建中。

* running：运行中。

**Id** string `可选` `示例值：ss-yed0d8u1ogo2****`

Skills空间的ID。

**Name** string `可选` `示例值：space01`

Skills空间的名称。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Items** object[] `示例值：--`

Skill加入的Skills空间详情。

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

**TotalCount** integer `示例值：1`

符合条件的Skills空间总个数。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListSkillSpacesBySharingSkill&Version=2025-10-30 HTTP/1.1
{
  "SkillId": "s-yed19lc8ow54****",
  "SkillVersion": "v1",
  "PageNumber": 1,
  "PageSize": 10,
  "Filter": {
    "Status": [
      "creating"
    ],
    "Id": "b9dc3cf6-c29e-48e4-82e1-fa2d4****",
    "Name": name1"
  }
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "202601061848461732461600****",
    "Action": "ListSkillSpacesBySharingSkill",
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
