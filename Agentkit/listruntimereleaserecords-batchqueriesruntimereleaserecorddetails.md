通过自定义筛选条件批量查询运行时发布记录详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListRuntimeReleaseRecords`

要执行的操作，取值：ListRuntimeReleaseRecords。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Filters.N.Name** string[] `可选` `示例值：Id`

精确过滤的字段名。

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用&分隔，为“或”的关系。

* 取值：

   * Id：发布单ID。

   * Status：发布单状态。

   * SourceVersionNumber：源版本号。

   * TargetVersionNumber：目标版本号。

**Filters.N.NameContains** string[] `可选` `示例值：q`

默认参数描述

**Filters.N.Values.N** string[] `可选` `示例值：n6tfbaejc25r****`

过滤字段的值。

* 参数 \- N：表示过滤条件的序号，取值范围：1～10。

* 多个字段名之间用&分隔。

**OrderBy.Key** string 必选 `示例值：CreationTime`

用于排序的键名：

* CreationTime：创建时间。

* FinishTime：完成时间。

**OrderBy.Ascend** boolean `可选` `示例值：false`

排序结果是否按升序排序。

* true：升序。

* false（默认）：降序。

**PageNumber** integer `可选` `示例值：1`

当前页码。

* 起始值：1。

* 默认值：1。

**PageSize** integer `可选` `示例值：10`

分页查询时设置的每页行数。

* 取值范围：1~100。

* 默认值：10。

**RuntimeId** string 必选 `示例值：r-yefj305tds75z4k3****`

运行时ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Items** object[] `示例值：--`

发布记录列表。

**CreationTime** string `示例值：2026-02-11 14:05:48.796 +0000 UTC`

创建时间。

**Description** string `示例值：Release Description`

发布信息描述。

**Id** string `示例值：n6tfbaejc25r****`

发布记录ID。

**LastUpdateTime** string `示例值：2026-02-11 14:06:07.339 +0000 UTC`

更新时间。

**NewVersionNumber** integer `示例值：4`

发布的目标版本号。

**OldVersionNumber** integer `示例值：3`

发布的历史版本号。

**RuntimeId** string `示例值：r-yefj305tds75z4k3****`

运行时ID。

**Status** string `示例值：finished`

发布状态：

* rolling：发布中。

* finished：已完成。

* rollbacking：回滚中。

* rollbacked：已回滚。

* failed：已失败。

**Total** integer `示例值：1`

符合筛选条件的总数。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=ListRuntimeReleaseRecords&Version=2025-10-30 HTTP/1.1
Content-Type: application/json
{
  "RuntimeId": "r-yefj305tds75z4k3****",
  "PageNumber": 1,
  "PageSize": 10,
  "Filters": [
    {
      "Name": "Id",
      "Values": [
        "n6tfbaejc25r****"
      ]
    }
  ],
  "OrderBy": {
    "Key": "CreationTime",
    "Ascend": false
  }
}
```

## 返回示例

```json
{
    "ResponseMetadata": {
        "RequestId": "2026021216481852AA621C43DFC278****",
        "Action": "ListRuntimeReleaseRecords",
        "Version": "2025-10-30",
        "Service": "agentkit",
        "Region": "cn-beijing"
    },
    "Result": {
        "Total": 1,
        "Items": [
            {
                "RuntimeId": "r-yefj305tds75z4k3****",
                "Status": "finished",
                "NewVersionNumber": 4,
                "OldVersionNumber": 3,
                "CreationTime": "2026-02-11 14:05:48.796 +0000 UTC",
                "LastUpdateTime": "2026-02-11 14:06:07.339 +0000 UTC",
                "Id": "n6tfbaejc25r****",
                "Description": ""
            }
        ]
    }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.Key |The required parameter Key is not supplied. |参数Key不能为空。 |
|400 |MissingParameter.RuntimeId |The required parameter RuntimeId is not supplied. |runtime id不能为空。 |
