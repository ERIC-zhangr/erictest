创建一个Skill，更多操作说明和注意事项请参见[创建Skill](https://www.volcengine.com/docs/86681/2137204?lang=zh)。

## 使用说明

请确认Skill.md ZIP文件满足如下要求，否则会创建异常：

* 解压后需要有且仅有一个文件夹，且与Skill名称一致。

* {skill_name}文件夹中，SKILL.md在根目录下。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：CreateSkill`

要执行的操作，取值：CreateSkill。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**Name** string `可选` `示例值：name1`

填写TOS Skill.md ZIP文件中的Skill名称。取值：

* 最多64个字符。

* 只能包含小写字母、数字和连字符（\-）。

* 不能包含XML标签。

* 不能包含保留字：agentkit。

> **说明**

> 不传入则默认根据SKILL.md文件解析，传入则根据SKILL.md进行一致性检查。

**Description** string `可选` `示例值：description1`

填写TOS Skill ZIP文件中的Skill描述。取值：

* 最多1024个字符。

* 不能包含XML标签。

> **说明**

> 不传入则默认根据SKILL.md文件解析，传入则根据SKILL.md进行一致性检查。

**TosUrl** string 必选 `示例值：https://agentkit-platform.tos-cn-beijing.volces.com/uploads/***.zip`

Skill.md ZIP文件在TOS中的地址。格式为`https://${桶名}.${TOS 域名}/${object 完整路径}`。

> **说明**

> 允许使用TOS的公网地址或私网地址，即`https://agentkit-platform.tos-cn-beijing.volces.com/****`或`https://agentkit-platform.tos-cn-beijing.ivolces.com/****`。

**SkillSpaces** string[] `可选` `示例值：ss-yedd6rcsu8xj****`

加入的Skill空间。

**ProjectName** string `可选` `示例值：default`

所属项目名称。

**Tags** object[] `可选` `示例值：--`

所属标签。

**Key** string 必选 `示例值：key01`

标签键。

**Value** string 必选 `示例值：value01`

标签值。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**Id** string `示例值：s-yed19lc8ow54****`

Skill ID。

**Tags** object[] `示例值：--`

标签详情。

**Key** string `示例值：key01`

标签键。

**Value** string `示例值：value01`

标签值。

## 请求示例

```json
POST https://agentkit.cn-beijing.volcengineapi.com?Action=CreateSkill&Version=2025-10-30 HTTP/1.1
{
  "Name": "skillname",
  "Description": "description",
  "TosUrl": "https://agentkit-platform.tos-cn-beijing.volces.com/uploads/***/***.zip",
  "SkillSpaces": [
    "ss-yedd6rcsu8xj****"
  ],
  "ProjectName": "default"
  "Tags": [
    {
      "Key": "key01",
      "Value": "value01"
    }
  ]
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "2026012015311212722****",
    "Action": "CreateSkill",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "Id": "s-yed19lc8ow54****",
    "Tags": [
      {
        "Key": "key01",
        "Value": "value01"
      }
    ]
  }
}
```

## 错误码

您可访问[公共错误码](https://www.volcengine.com/docs/86681/1913777)，获取更多错误码信息。
