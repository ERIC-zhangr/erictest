更新一个Skills空间。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：UpdateSkillSpace`

要执行的操作，取值：UpdateSkillSpace。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Id** string 必选 `示例值：ss-yed0d8u1ogo2****`

Skills空间的ID。

**Name** string `可选` `示例值：name1`

Skills空间的名称。取值：

* 最多64个字符。

* 只能包含小写字母、数字和连字符。

* 不能包含XML标签。

* 不能包含保留字：agentkit。

**Description** string `可选` `示例值：description`

Skills空间的描述。取值：

* 最多1024个字符。

* 不能包含XML标签。

## 返回参数

本接口无特有的返回参数。更多信息请见[返回结构](https://www.volcengine.com/docs/6369/80336)。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=UpdateSkillSpace&Version=2025-10-30 HTTP/1.1
{
  "Id": "ss-yed0d8u1ogo2****",
  "Name": "name1",
  "Description": "description"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "2026010617484717606112408****",
    "Action": "UpdateSkillSpace",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {}
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
