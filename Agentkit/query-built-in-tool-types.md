查询内置工具类型及镜像。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：ListToolTypes`

要执行的操作，取值：ListToolTypes。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**ToolTypes.N** string[] `可选` `示例值：ToolTypes.1=CodeEnv`

工具类型过滤条件。

* 参数 \- N：表示工具类型的序号，取值 1～20。

* 取值：

   * All\-in\-one：一体化工具集，即预置工具 AIO Sandbox。

   * Skill: Skill工具镜像，即预置工具 Skills Sandbox。

   * Private: 自定义工具。

   * CodeEnv：预置工具 Code Sandbox。

> **说明**

> 为空时返回全部内置工具镜像配置。

**NextToken** string `可选` `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

分页查询凭证，用于标记分页的位置，初次调用该接口时无需设置。下次查询时，取值为上一次 API 调用返回的`NextToken`参数值。

**MaxResults** integer `可选` `示例值：100`

分页查询时设置的每页行数。

* 最小值：1。

* 最大值：100。

* 默认值：100。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**NextToken** string `示例值：bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******`

本次调用返回的查询凭证值，返回为空表示该页为末页。

**ToolTypes** object[] `示例值：--`

工具类型列表。

**ImageUrl** string `示例值：enterprise-public-****`

工具完整镜像地址，包含镜像仓库、镜像名和版本。

**ToolType** string `示例值：CodeEnv`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具 AIO Sandbox。

* Skill: Skill 工具镜像，即预置工具 Skills Sandbox。

* VibeSkill：智能工坊自动创建的 VibeSkill。

* Private: 自定义工具。

* CodeEnv：预置工具 Code Sandbox。

**Images** object[] `示例值：--`

镜像列表。

**ImageUrl** string `示例值：enterprise-public-cn-beijing.cr.volces.com/vefaas-public/code-cli:0.0.7`

完整镜像地址，包含镜像仓库、镜像名和版本。

**ToolType** string `示例值：CodeEnv`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具 AIO Sandbox。

* Skill: Skill 工具镜像，即预置工具 Skills Sandbox。

* VibeSkill：智能工坊自动创建的 VibeSkill。

* Private: 自定义工具。

* CodeEnv：预置工具 Code Sandbox。

## 请求示例

```json
POST /?Action=ListToolTypes&Version=2025-10-30&ToolTypes.1=ToolTypes.1%3DCodeEnv HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261130T025650Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261130/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "NextToken": "bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******",
  "MaxResults": 100
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "2026113010565618107006109****",
    "Action": "ListToolTypes",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "NextToken": "bHpwdXJja2RxemU1eG5sb3NzdGcW1-RCEq******",
    "ToolTypes": [],
    "Images": []
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |InvalidParameter.ToolType |The specified ToolType is invalid. |指定的ToolType无效。 |
|500 |InternalError.ImageConfigOperationFailed |Get image config failed. |获取镜像配置失败。 |
