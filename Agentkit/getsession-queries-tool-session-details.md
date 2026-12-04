查询工具的会话详情。

## 请求参数

下方仅列出该接口特有的请求参数和部分公共参数。更多信息请见[公共参数](https://www.volcengine.com/docs/6369/67268)。

**Action** string 必选 `示例值：GetSession`

要执行的操作，取值：GetSession。

**Version** string 必选 `示例值：2025-10-30`

API的版本，取值：2025\-10\-30。

**SessionId** string 必选 `示例值：s-3tigy72q3u3vj0x2****`

会话 ID。

**ToolId** string 必选 `示例值：t-3tigy72q3u3vj0x2****`

工具 ID。

## 返回参数

下方仅列出本接口特有的返回参数。更多信息请参见[返回结构](https://www.volcengine.com/docs/6369/80336)。

**CreatedAt** string `示例值：2006-01-02T15:04:05Z07:00`

会话创建时间。

**E2BSandboxId** string `示例值：sb-3tigy72q3u3vj0x2****`

E2B 沙箱实例 ID。

**EfsMountConfigs** object[] `示例值：--`

会话实例 EFS 挂载配置。仅返回`filespace_name`、`local_mount_path`和`read_only`。

**FilespaceId** string `示例值：filespace-3tigy72q3u3vj0x2****`

EFS 文件空间（Filespace） ID。

**FilespaceName** string `示例值：agentkit-session-fs`

EFS 文件空间（Filespace）名称。

**LocalMountPath** string `示例值：/mnt/efs/`

沙箱内本地挂载路径。

**ReadOnly** boolean `示例值：false`

是否只读挂载。取值：

* true：只读权限。

* false：读写权限。

**Endpoint** string `示例值：https://sd391h67itqkq7brr****.apigateway-cn-beijing.volceapi.com`

会话公网访问端点。

**ExpireAt** string `示例值：2006-01-02T15:04:05Z07:00`

会话过期时间。

**InternalEndpoint** string `示例值：https://sd391h67itqkq7brr****.apigateway-cn-beijing-inner.volceapi.com`

会话私网访问端点。

**Metadata** object[] `示例值：--`

会话元数据。

**Key** string `示例值：env`

元数据的标签键。

**Type** string `示例值：String`

元数据的标签类型，用于声明标签值（Value）的数据类型。

**Value** string `示例值：production`

元数据的标签值。

**SessionId** string `示例值：s-3tigy72q3u3vj0x2****`

会话 ID。

**SessionMeta** object `示例值：--`

会话元数据。

**VncUrl** string `示例值：http://sd3s4ng567ui2e1ad****.apigateway-cn-beijing.volceapi.com/terminal?faasInstanceName=vefaas-bf5xfrv4-qa6b0ee7db-d3vh9b033fo44goh****-sandbox`

会话 VNC 访问链接。

**WebshellUrl** string `示例值：http://sd3s4ng567ui2e1ad****.apigateway-cn-beijing.volceapi.com/vnc/index.html?faasInstanceName=vefaas-bf5xfrv4-qa6b0ee7db-d3vh9b033fo44goh****-sandbox`

会话 Webshell 访问链接。

**Status** string `示例值：Ready`

会话状态，取值：

* Starting: 启动中。

* Ready: 运行中。

* Failed: 启动失败。

* Terminating: 终止中。

**ToolType** string `示例值：All-in-one`

工具类型。取值：

* All\-in\-one：一体化工具集，即预置工具AIO Sandbox。

* Skill: Skill工具镜像，即预置工具Skills Sandbox。

* PersonalAssistant：预置工具OpenClaw。

* VibeSkill：智能工坊自动创建的VibeSkill。

* Private: 自定义工具。

**TosMountPoints** object[] `示例值：--`

会话实例 TOS 挂载点信息。

**BucketName** string `示例值：bucket01`

TOS 存储桶名称。

**BucketPath** string `示例值：http://tos-cn-beijing.ivolces.com`

TOS 存储桶路径。

**LocalMountPath** string `示例值：/home/app`

本地挂载路径。

**UserSessionId** string `示例值：session-test`

用户会话信息。

## 请求示例

```text
POST /?Action=GetSession&Version=2025-10-30 HTTP/1.1
Host: https://agentkit.cn-beijing.volcengineapi.com
Content-Type: application/json; charset=UTF-8
X-Date: 20261130T023727Z
X-Content-Sha256: 287e874e******d653b44d21e
Authorization: HMAC-SHA256 Credential=Adfks******wekfwe/20261130/cn-beijing/agentkit/request, SignedHeaders=host;x-content-sha256;x-date, Signature=47a7d934ff7b37c03938******cd7b8278a40a1057690c401e92246a0e41085f

{
  "SessionId": "s-3tigy72q3u3vj0x2****",
  "ToolId": "t-3tigy72q3u3vj0x2****"
}
```

## 返回示例

```json
{
  "ResponseMetadata": {
    "RequestId": "20261130103734183175012****",
    "Action": "GetSession",
    "Version": "2025-10-30",
    "Service": "agentkit",
    "Region": "cn-beijing"
  },
  "Result": {
    "CreatedAt": "2006-01-02T15:04:05Z07:00",
    "E2BSandboxId": "sb-3tigy72q3u3vj0x2****",
    "EfsMountConfigs": [],
    "Endpoint": "https://sd391h67itqkq7brr****.apigateway-cn-beijing.volceapi.com",
    "ExpireAt": "2006-01-02T15:04:05Z07:00",
    "InternalEndpoint": "https://sd391h67itqkq7brr****.apigateway-cn-beijing-inner.volceapi.com",
    "Metadata": [],
    "SessionId": "s-3tigy72q3u3vj0x2****",
    "SessionMeta": {},
    "Status": "Ready",
    "ToolType": "All-in-one",
    "TosMountPoints": [],
    "UserSessionId": "session-test"
  }
}
```

## 错误码

下表为您列举了该接口与业务逻辑相关的错误码。公共错误码请参见[公共错误码](https://www.volcengine.com/docs/86681/1913777)文档。

|状态码 |错误码 |错误信息 |说明 |
|---|---|---|---|
|400 |MissingParameter.SessionId |The required parameter SessionId is not supplied. |session id不能为空。 |
|400 |MissingParameter.ToolId |The required parameter ToolId is not supplied. |tool id不能为空。 |
