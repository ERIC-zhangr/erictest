AgentKit 沙箱实例是带生命周期的隔离运行环境，实例释放后，实例内部目录（如 `/tmp/`、工作目录）中的文件会一并销毁。为满足代码、任务产物的长期保存与跨实例共享需求，AgentKit 支持为沙箱实例挂载  [弹性文件存储（EFS）](https://docs.volcengine.com/docs/elastic-file-storage/what-is-elastic-file-storage-efs?lang=zh) 。挂载后，文件保存在独立于沙箱实例的 EFS 文件空间中；只要文件空间保留，新实例重新挂载同一文件空间即可继续读取原有文件。

本文介绍如何通过 AgentKit 控制台或 OpenAPI 为沙箱实例配置 EFS 挂载，并验证文件读写与跨实例持久化，适用于需要保存代码与任务产物、在多个沙箱实例间共享文件，或为不同用户、任务划分独立存储空间的开发者。

> **说明**

> 沙箱 EFS 挂载功能目前处于邀测阶段，仅开通后可见、可使用。如需试用，请联系销售或技术支持，或提交工单申请。

## 适用场景

EFS 挂载通过“文件空间（FilespaceName）+ 沙箱内挂载路径（LocalMountPath）”的方式工作，可覆盖以下场景：

|场景 |配置方式 |
|---|---|
|跨实例复用与共享 |* 多个沙箱实例使用相同的文件空间名称挂载同一文件空间，实例释放后，新实例重新挂载即可继续读取原有文件，实现跨实例持久化。<br><br>* 多个同时运行的实例也可并发读写同一份数据，支撑多任务共享。 |
|用户或任务级隔离 |为不同用户或任务分配不同的文件空间名称，使各存储空间互不可见，避免数据串用。 |
|单实例挂载多个空间 |为每个文件空间配置独立的挂载路径，路径之间不能重复或嵌套。 |

## 核心概念与工作原理

EFS 文件空间独立于沙箱实例存在，沙箱实例通过挂载点访问文件空间，二者的关系如下：

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2dea673aaf6259135e5a432fded29823.png)

如上图所示，实例 A 与实例 B 挂载同一文件空间 `user001`，共享其中的文件；实例 C 挂载独立的文件空间 `user002`，与前两个实例的数据相互隔离。配置挂载时涉及的两个核心参数如下：

|参数 |含义 |示例 |
|---|---|---|
|FilespaceName（文件空间名称） |实际保存数据的 EFS 文件空间标识。数据是否共享或隔离，由该参数决定，与挂载路径无关。 |`user001` |
|LocalMountPath（本地挂载路径） |文件空间在沙箱内部呈现的目录，是沙箱内的绝对路径，不是调用方电脑上的路径。 |`/mnt/efs/` |

> **注意**

> 本地挂载路径只决定文件在沙箱内的访问位置，不具备隔离能力。业务侧应自行管理用户、任务与文件空间名称的对应关系，避免将其他用户的文件空间挂载到当前实例。

## 使用限制

当前功能支持的地域为 **华北 2（北京）**  和 **华东 2（上海）** ，具体可用区及网络资源请在开通时与技术支持确认。

## 配置说明

|参数 |说明 |
|---|---|
|配置方式 |* **通过控制台挂载 EFS**：支持在创建沙箱实例时配置 EFS 挂载，即在控制台的“创建实例”对话框中添加 EFS 挂载点。<br><br>* **通过 OpenAPI 挂载 EFS**：在 CreateSession 请求的 `EfsMountConfigs` 字段中传入。 |
|持久化与共享 |支持文件读写；同一文件空间可被不同实例复用，删除沙箱实例不会删除文件空间。 |
|挂载点数量 |单个沙箱实例最多配置 10 个 EFS 挂载点。 |
|挂载路径 |必须使用沙箱内的绝对路径，建议以 `/` 结尾，例如 `/mnt/efs/`。不能使用 `/tmp/` 等系统保留目录，也不能与其他存储的挂载路径重复或嵌套。 |

## 前提条件

开始操作前，请完成以下准备：

1. 登录火山引擎控制台，进入 [弹性文件存储（EFS）控制台](https://console.volcengine.com/efs)，根据提示完成跨服务授权，如果已授权则无需再次授权。

2. 请确保当前账号已开通沙箱 EFS 挂载功能（如未开通，请先联系客户经理开通），所需地域、可用区及 VPC 子网已准备就绪（详细操作请参见 [创建私有网络](https://www.volcengine.com/docs/virtual-private-cloud/creating-a-virtual-private-cloud) 和 [创建子网](https://www.volcengine.com/docs/virtual-private-cloud/creating-asubnet)），且沙箱模板的网络方式**必须包含私网访问**（详细操作请参见 [创建沙箱模板](https://docs.volcengine.com/docs/agentkit/creating-tools)）。

3. 已规划本次使用的文件空间名称。首次使用某个文件空间时，请提前与客户经理确认相关资源已就绪。

4. 通过 OpenAPI 创建实例时，还需准备沙箱工具 ID（ToolId），以及有权调用相关接口的火山引擎访问密钥（AK/SK），获取方式参见 [访问密钥管理](https://www.volcengine.com/docs/api-secret-access-key/access-key-management)。使用临时凭证时，还需同时准备 Session Token。

> **注意**

> 本文中的资源名称、ToolId 等均为示例，实际操作时请替换为您账号下的真实配置，请勿直接复制使用。

## 方式一：通过控制台挂载 EFS

### 步骤一：创建沙箱模板

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)，在左侧导航树中选择“沙箱模板”。

2. 单击“创建沙箱模板”按钮，在创建页面参照下表完成必要参数配置，其他参数按需配置，参见 [创建沙箱模板](https://docs.volcengine.com/docs/agentkit/creating-tools)。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6d1ca70f34017ab1fdb83f5b45e0f8b1.png)

   |**配置项** |说明 |
   |---|---|
   |**网络配置** ||
   |网络访问 |网络访问方式**必须包含私网访问**。 |
   |私有网络 |在下拉列表中选择目标私有网络。创建私有网络的详细操作请参见 [创建私有网络](https://www.volcengine.com/docs/virtual-private-cloud/creating-a-virtual-private-cloud)。 |
   |子网 |在下拉列表中选择目标子网。创建子网的详细操作请参见 [创建子网](https://www.volcengine.com/docs/virtual-private-cloud/creating-asubnet)。 |

   > **说明**

   > 图中的资源名称为示例，请选择实际已准备好的 VPC 和子网。网络配置保存后，后续基于该模板创建的实例均可访问同一私网中的 EFS 资源。

### 步骤二：创建沙箱实例并添加 EFS 挂载点

1. 在沙箱模板列表，单击目标模板名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_0d9fbfb36d43a70e873a6efaa0134015.png)

2. 在“概览 \> AgentKit 实例”区域，单击“创建实例”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_74573546d104e1fc987e35122c8b7608.png)

3. 在弹出的“创建实例”对话框中，设置执行时长和会话信息，通用参数说明参见 [手动创建沙箱实例](https://docs.volcengine.com/docs/agentkit/creating-tool-instances)。

4. 在“EFS 挂载”区域，单击“添加 EFS 挂载点”按钮，参考下表填写挂载参数。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7683cd5b72b84a3374ef84b7422f5db2.png)

   |配置项 |填写说明 |示例 |
   |---|---|---|
   |文件空间名称 |填写本次使用的 FilespaceName。建议使用有业务含义、便于辨认的名称。复用已有数据时，必须填写原文件空间名称，填写新名称将创建并挂载独立的文件空间。 |`user001` |
   |本地挂载路径 |填写文件空间在沙箱内的绝对挂载路径，控制台默认值为 `/mnt/efs/`。路径不能使用 `/tmp/` 等保留目录，多个挂载点之间路径不能重复或嵌套。 |`/mnt/efs/` |

4. （可选）需要挂载多个文件空间时，继续单击“添加 EFS 挂载点”，为每个文件空间配置独立的挂载路径，最多添加 10 个。

5. 确认配置后，单击“确定”按钮创建实例。

6. 实例创建成功后，在实例管理页签单击“Terminal”按钮进入 Web Terminal，参考 [验证文件读写与持久化](https://docs.volcengine.com/docs/agentkit/mount-efs-sandbox-instance#verify) 检查挂载结果。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9cdf5d2b5645e36c2ce900de445c969b.png)

## 方式二：通过 OpenAPI 挂载 EFS

调用 CreateSession 接口创建沙箱实例时，在请求体中传入 `EfsMountConfigs` 数组即可为实例配置 EFS 挂载，数组中的每一项对应一个挂载点，单次请求可传入 1～10 项。接口的完整说明参见 [CreateSession - 创建工具会话实例](https://docs.volcengine.com/docs/agentkit/createsession-creates-tool-session-instance)。

### 请求示例

* 请求方式：POST

* 请求地址：`https://open.volcengineapi.com/`

* 查询参数：`Action=CreateSession`、`Version=2025-10-30`

* 请求需要按火山引擎 OpenAPI 规则完成签名认证。

```JSON
{
  "ToolId": "t-your-sandbox-tool-id",
  "Ttl": 3600,
  "TtlUnit": "second",
  "UserSessionId": "efs-example-001",
  "EfsMountConfigs": [
    {
      "FilespaceName": "user001",
      "LocalMountPath": "/mnt/efs/"
    }
  ]
}
```

参数说明如下：

|参数 |说明 |
|---|---|
|ToolId |本次使用的沙箱工具 ID，即沙箱模板对应的工具标识。 |
|Ttl / TtlUnit |本次会话的生命周期时长及单位，示例配置为 3600 秒。 |
|UserSessionId |业务侧会话标识。该字段不用于选择 EFS 文件空间，不能代替 `FilespaceName`。 |
|EfsMountConfigs |本次实例的完整 EFS 挂载配置，配置挂载时传入 1～10 项。该字段为实例级配置，不会从沙箱模板继承。 |
|EfsMountConfigs[].FilespaceName |本次挂载的文件空间名称，复用数据时填写原名称。 |
|EfsMountConfigs[].LocalMountPath |文件空间在沙箱内的绝对挂载路径，必须以 `/` 开头，建议以 `/` 结尾。 |

> **注意**

> 多个挂载点的路径之间不能重复或嵌套。例如可以分别配置 `/mnt/efs/user/` 和 `/mnt/efs/shared/`，但不能同时配置 `/mnt/efs/` 和 `/mnt/efs/user/`，两者属于嵌套路径，会导致创建实例失败。

### Python 调用示例

以下示例使用 Python 标准库完成签名并调用 CreateSession，不依赖 AgentKit SDK 或第三方 HTTP 库。

> **注意**

> 配套脚本仅负责创建会话，不负责连接沙箱、读写文件或释放实例。响应中可能包含实例访问地址及鉴权信息，请勿公开或分享给无关人员。

查看完整 Python 示例脚本

```Python
#!/usr/bin/env python3
"""Create an AgentKit sandbox session with EFS mounts via signed HTTP.

This example is intentionally self-contained: it uses only Python standard
library modules and calls only the CreateSession OpenAPI action.
"""

from __future__ import annotations

import argparse
import datetime as _datetime
import hashlib
import hmac
import json
import os
import re
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
from uuid import uuid4


API_VERSION = "2025-10-30"
DEFAULT_REGION = "cn-beijing"
DEFAULT_HOST = "open.volcengineapi.com"
DEFAULT_SERVICE = "agentkit"
DEFAULT_SCHEME = "https"
DEFAULT_TIMEOUT_SECONDS = 30
DEFAULT_TTL_SECONDS = 8 * 60 * 60
MAX_EFS_MOUNT_CONFIGS = 10
AUTHORIZATION_QUERY_RE = re.compile(r"(?i)(Authorization=)[^&\s]+")


def env(*names: str) -> str:
    for name in names:
        value = os.getenv(name, "").strip()
        if value:
            return value
    return ""


def parse_positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if number <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return number


def parse_efs_mount_configs(value: str) -> list[dict[str, str]]:
    """Parse EfsMountConfigs from a JSON array or @file.json."""
    raw = value.strip()
    try:
        source = (
            Path(raw[1:]).expanduser().read_text(encoding="utf-8")
            if raw.startswith("@")
            else raw
        )
        parsed = json.loads(source)
    except (OSError, ValueError) as exc:
        raise argparse.ArgumentTypeError(
            "must be a JSON array or @path/to/file.json"
        ) from exc

    if not isinstance(parsed, list):
        raise argparse.ArgumentTypeError("must be a JSON array")
    if not parsed:
        raise argparse.ArgumentTypeError("must contain at least 1 item")
    if len(parsed) > MAX_EFS_MOUNT_CONFIGS:
        raise argparse.ArgumentTypeError(
            f"must contain at most {MAX_EFS_MOUNT_CONFIGS} items"
        )

    result: list[dict[str, str]] = []
    expected_keys = {"FilespaceName", "LocalMountPath"}
    for index, item in enumerate(parsed):
        if not isinstance(item, dict):
            raise argparse.ArgumentTypeError(f"item {index} must be a JSON object")
        unknown_keys = set(item) - expected_keys
        if unknown_keys:
            names = ", ".join(sorted(unknown_keys))
            raise argparse.ArgumentTypeError(
                f"item {index} has unsupported keys: {names}"
            )
        filespace_name = item.get("FilespaceName")
        local_mount_path = item.get("LocalMountPath")
        if not isinstance(filespace_name, str) or not filespace_name.strip():
            raise argparse.ArgumentTypeError(
                f"item {index}.FilespaceName must be a non-empty string"
            )
        if not isinstance(local_mount_path, str) or not local_mount_path.strip():
            raise argparse.ArgumentTypeError(
                f"item {index}.LocalMountPath must be a non-empty string"
            )
        if not local_mount_path.startswith("/"):
            raise argparse.ArgumentTypeError(
                f"item {index}.LocalMountPath must be an absolute sandbox path"
            )
        result.append(
            {
                "FilespaceName": filespace_name.strip(),
                "LocalMountPath": local_mount_path.strip(),
            }
        )
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Call AgentKit CreateSession with EfsMountConfigs."
    )
    parser.add_argument(
        "--tool-id",
        default=env("AGENTKIT_TOOL_ID", "AGENTKIT_SANDBOX_TOOL_ID"),
        help="AgentKit ToolId. Defaults to AGENTKIT_TOOL_ID.",
    )
    parser.add_argument(
        "--efs-mount-configs",
        required=True,
        type=parse_efs_mount_configs,
        help=(
            "EfsMountConfigs JSON array or @file.json. Each item must contain "
            "FilespaceName and LocalMountPath; 1 to 10 items."
        ),
    )
    parser.add_argument(
        "--user-session-id",
        default=env("AGENTKIT_USER_SESSION_ID"),
        help="Optional UserSessionId. Defaults to efs-demo-<random>.",
    )
    parser.add_argument(
        "--ttl",
        type=parse_positive_int,
        default=parse_positive_int(env("AGENTKIT_SESSION_TTL_SECONDS") or "28800"),
        help=f"Session TTL in seconds. Default: {DEFAULT_TTL_SECONDS}.",
    )
    parser.add_argument(
        "--access-key",
        default=env(
            "VOLCENGINE_AGENTKIT_ACCESS_KEY",
            "VOLC_AGENTKIT_ACCESSKEY",
            "VOLCENGINE_ACCESS_KEY",
            "VOLC_ACCESSKEY",
        ),
        help="Volcengine access key. Defaults to VOLCENGINE_ACCESS_KEY.",
    )
    parser.add_argument(
        "--secret-key",
        default=env(
            "VOLCENGINE_AGENTKIT_SECRET_KEY",
            "VOLC_AGENTKIT_SECRETKEY",
            "VOLCENGINE_SECRET_KEY",
            "VOLC_SECRETKEY",
        ),
        help="Volcengine secret key. Defaults to VOLCENGINE_SECRET_KEY.",
    )
    parser.add_argument(
        "--session-token",
        default=env(
            "VOLCENGINE_AGENTKIT_SESSION_TOKEN",
            "VOLC_AGENTKIT_SESSIONTOKEN",
            "VOLCENGINE_SESSION_TOKEN",
            "VOLC_SESSIONTOKEN",
        ),
        help="Optional STS session token.",
    )
    parser.add_argument(
        "--region",
        default=env(
            "VOLCENGINE_AGENTKIT_REGION",
            "AGENTKIT_REGION",
            "VOLCENGINE_REGION",
            "VOLC_REGION",
            "REGION",
        )
        or DEFAULT_REGION,
        help=f"OpenAPI signing region. Default: {DEFAULT_REGION}.",
    )
    parser.add_argument(
        "--host",
        default=env("VOLCENGINE_AGENTKIT_HOST", "VOLC_AGENTKIT_HOST")
        or DEFAULT_HOST,
        help=f"OpenAPI host. Default: {DEFAULT_HOST}.",
    )
    parser.add_argument(
        "--service",
        default=env("VOLCENGINE_AGENTKIT_SERVICE", "VOLC_AGENTKIT_SERVICE")
        or DEFAULT_SERVICE,
        help=f"Signing service. Default: {DEFAULT_SERVICE}.",
    )
    parser.add_argument(
        "--api-version",
        default=env("VOLCENGINE_AGENTKIT_API_VERSION", "VOLC_AGENTKIT_API_VERSION")
        or API_VERSION,
        help=f"OpenAPI version. Default: {API_VERSION}.",
    )
    parser.add_argument(
        "--scheme",
        default=env("VOLCENGINE_AGENTKIT_SCHEME", "VOLC_AGENTKIT_SCHEME")
        or DEFAULT_SCHEME,
        choices=("http", "https"),
        help=f"Request scheme. Default: {DEFAULT_SCHEME}.",
    )
    parser.add_argument(
        "--timeout",
        type=parse_positive_int,
        default=DEFAULT_TIMEOUT_SECONDS,
        help=f"HTTP timeout in seconds. Default: {DEFAULT_TIMEOUT_SECONDS}.",
    )
    args = parser.parse_args()
    if not args.tool_id:
        parser.error("--tool-id or AGENTKIT_TOOL_ID is required")
    if not args.access_key:
        parser.error("--access-key or VOLCENGINE_ACCESS_KEY is required")
    if not args.secret_key:
        parser.error("--secret-key or VOLCENGINE_SECRET_KEY is required")
    if not args.user_session_id:
        args.user_session_id = f"efs-demo-{uuid4().hex[:16]}"
    return args


def hmac_sha256(key: bytes, message: str) -> bytes:
    return hmac.new(key, message.encode("utf-8"), hashlib.sha256).digest()


def canonical_query(query: dict[str, Any]) -> str:
    parts: list[str] = []
    for key, value in sorted(query.items()):
        if isinstance(value, list):
            for item in value:
                parts.append(
                    f"{quote(str(key), safe='-_.~')}={quote(str(item), safe='-_.~')}"
                )
        else:
            parts.append(
                f"{quote(str(key), safe='-_.~')}={quote(str(value), safe='-_.~')}"
            )
    return "&".join(parts)


def sign_headers(
    *,
    method: str,
    host: str,
    query: dict[str, Any],
    body: bytes,
    access_key: str,
    secret_key: str,
    service: str,
    region: str,
    session_token: str = "",
    content_type: str = "application/json",
    path: str = "/",
) -> dict[str, str]:
    now = _datetime.datetime.now(_datetime.timezone.utc)
    x_date = now.strftime("%Y%m%dT%H%M%SZ")
    short_date = x_date[:8]
    payload_hash = hashlib.sha256(body).hexdigest()

    signed = {
        "content-type": content_type,
        "host": host,
        "x-content-sha256": payload_hash,
        "x-date": x_date,
    }
    if session_token:
        signed["x-security-token"] = session_token

    signed_headers = ";".join(sorted(signed))
    canonical_headers = "".join(f"{key}:{signed[key]}\n" for key in sorted(signed))
    canonical_request = "\n".join(
        [
            method.upper(),
            path,
            canonical_query(query),
            canonical_headers,
            signed_headers,
            payload_hash,
        ]
    )

    credential_scope = f"{short_date}/{region}/{service}/request"
    string_to_sign = "\n".join(
        [
            "HMAC-SHA256",
            x_date,
            credential_scope,
            hashlib.sha256(canonical_request.encode("utf-8")).hexdigest(),
        ]
    )
    signing_key = hmac_sha256(
        hmac_sha256(
            hmac_sha256(
                hmac_sha256(secret_key.encode("utf-8"), short_date),
                region,
            ),
            service,
        ),
        "request",
    )
    signature = hmac.new(
        signing_key, string_to_sign.encode("utf-8"), hashlib.sha256
    ).hexdigest()

    headers = {
        "Accept": "application/json",
        "Content-Type": content_type,
        "Host": host,
        "X-Date": x_date,
        "X-Content-Sha256": payload_hash,
        "Authorization": (
            f"HMAC-SHA256 Credential={access_key}/{credential_scope}, "
            f"SignedHeaders={signed_headers}, Signature={signature}"
        ),
    }
    if session_token:
        headers["X-Security-Token"] = session_token
    return headers


def call_create_session(args: argparse.Namespace, body: dict[str, Any]) -> dict[str, Any]:
    payload = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode(
        "utf-8"
    )
    query = {"Action": "CreateSession", "Version": args.api_version}
    headers = sign_headers(
        method="POST",
        host=args.host,
        query=query,
        body=payload,
        access_key=args.access_key,
        secret_key=args.secret_key,
        service=args.service,
        region=args.region,
        session_token=args.session_token,
    )
    url = f"{args.scheme}://{args.host}/?{urlencode(query)}"
    request = Request(url, data=payload, headers=headers, method="POST")

    try:
        with urlopen(request, timeout=args.timeout) as response:
            status = response.status
            raw_response = response.read()
    except HTTPError as exc:
        status = exc.code
        raw_response = exc.read()
    except URLError as exc:
        raise RuntimeError(f"CreateSession request failed: {exc.reason}") from exc

    try:
        response_data = json.loads(raw_response.decode("utf-8"))
    except ValueError as exc:
        text = raw_response.decode("utf-8", errors="replace")
        raise RuntimeError(
            f"CreateSession returned non-JSON HTTP {status}: {text}"
        ) from exc

    metadata = response_data.get("ResponseMetadata", {})
    error = metadata.get("Error") if isinstance(metadata, dict) else None
    if error:
        code = str(error.get("Code") or "")
        message = str(error.get("Message") or "Unknown error")
        raise RuntimeError(f"CreateSession failed: {code}: {message}")
    if status >= 400:
        raise RuntimeError(f"CreateSession failed: HTTP {status}: {response_data}")
    return response_data


def redact_sensitive_values(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: redact_sensitive_values(item) for key, item in value.items()}
    if isinstance(value, list):
        return [redact_sensitive_values(item) for item in value]
    if isinstance(value, str):
        return AUTHORIZATION_QUERY_RE.sub(r"\1<redacted>", value)
    return value


def main() -> None:
    args = parse_args()
    request_body = {
        "ToolId": args.tool_id,
        "Ttl": args.ttl,
        "TtlUnit": "second",
        "UserSessionId": args.user_session_id,
        "EfsMountConfigs": args.efs_mount_configs,
    }
    response = call_create_session(args, request_body)
    print(
        json.dumps(
            redact_sensitive_values(
                {
                    "request": request_body,
                    "response": response,
                }
            ),
            indent=2,
            ensure_ascii=False,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
```

1. 准备 Python 3.9 或更新版本，并将“查看完整 Python 示例脚本”折叠块中的脚本保存为 `create_efs_session.py`置于本地。

2. 在本地终端配置环境变量。以下值均需替换为实际配置，请勿将密钥写入代码仓库或公开文档。

   ```Bash
   export VOLCENGINE_ACCESS_KEY="your-access-key"
   export VOLCENGINE_SECRET_KEY="your-secret-key"
   export AGENTKIT_TOOL_ID="t-your-sandbox-tool-id"
   
   # 使用临时凭证时，还需配置：
   # export VOLCENGINE_SESSION_TOKEN="your-session-token"
   ```

3. 将挂载配置内容保存为 `efs_mount_configs.json`。

   ```JSON
   [
     {
       "FilespaceName": "user001",
       "LocalMountPath": "/mnt/efs/"
     }
   ]
   ```

4. 运行脚本。签名地域需与沙箱资源所在地域保持一致，下例使用北京地域。

   ```Bash
   python3 create_efs_session.py \
     --region cn-beijing \
     --ttl 3600 \
     --user-session-id efs-example-001 \
     --efs-mount-configs @efs_mount_configs.json
   ```

脚本执行成功后，会输出请求体与 OpenAPI 响应。请检查响应中是否包含错误信息，确认无报错后，再使用现有的沙箱连接方式进入本次创建的实例。

## 验证文件读写与持久化

> **注意**

> 以下命令均需在**沙箱实例内部的终端**中执行，而不是在调用方电脑上执行。示例中的 `/mnt/efs/` 请替换为实际配置的挂载路径。

> ![](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9cdf5d2b5645e36c2ce900de445c969b.png)

### 步骤一：确认挂载结果

先执行以下命令检查挂载信息：

> **说明**

> `grep`的匹配模式不要带结尾斜杠。内核挂载表不保留路径结尾的`/`，配置中的`/mnt/efs/`在`mount`输出中记录为`/mnt/efs`，带斜杠匹配会导致挂载成功却查不到记录。

```Bash
mount | grep '/mnt/efs'
```

命令输出中应包含目标路径对应的挂载信息。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_126891ad2625e4a0580e3f500dc61980.png)

### 步骤二：写入并读取测试文件

确认挂载成功后，写入并读取一个测试文件，验证读写能力：

```Python
python3 - <<'PY'
from pathlib import Path

path = Path("/mnt/efs/persistence-check.txt")
path.write_text("Hello, AgentKit EFS!\n", encoding="utf-8")
print(path.read_text(encoding="utf-8"), end="")
PY
```

预期输出如下：

```Bash
Hello, AgentKit EFS!
```

业务程序也可以通过该挂载目录读写文件。需要持久化保留的文件，应写入已确认挂载成功的 EFS 目录，写入实例其他目录的文件不会被持久化。

### 步骤三：验证跨实例持久化

1. 确认测试文件已写入 EFS 挂载目录后，释放当前测试实例，文件空间会保留。

2. 使用相同的 EFS 资源范围和相同的文件空间名称创建新实例，并配置相同的挂载路径。

3. 在新实例中确认挂载成功后，读取测试文件。

```Python
python3 - <<'PY'
from pathlib import Path

path = Path("/mnt/efs/persistence-check.txt")
print(path.read_text(encoding="utf-8"), end="")
PY
```

如果新实例能够读取到原有内容，即表示跨实例持久化验证通过。若新实例配置了不同的本地挂载路径，请同步修改读取路径。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6e855003c4b047ec98a0c780cf37aa8c.png)

## 常见问题

### 删除沙箱实例后，文件会丢失吗？

不会。删除沙箱实例不会删除 EFS 文件空间。只要文件空间保留，新实例挂载同一文件空间后即可继续读取其中的文件。该保证仅适用于写入 EFS 挂载目录的文件，不适用于实例内的其他目录。

### 不同实例能否使用相同的挂载路径？

可以。本地挂载路径是各个实例内部的目录，实例之间互不影响。是否复用同一份数据取决于挂载的文件空间名称，而不是路径是否相同。例如两个实例都使用 `/mnt/efs/`，但配置了不同的文件空间名称，二者访问的仍然是相互独立的文件空间。

### 多个实例挂载同一文件空间时需要注意什么？

这些实例会复用同一文件空间，业务程序需要自行处理共享文件的并发写入，避免多个任务同时覆盖同名文件。需要隔离的数据应使用不同的文件空间名称。

### 为什么无法创建实例或挂载失败？

请按照以下顺序逐项排查：

1. 账号是否已完成邀测开通，是否已在 EFS 控制台完成跨服务授权。

2. 沙箱模板选择的地域、可用区、VPC 和子网是否为开通时确认可用的配置，网络访问是否包含私网访问。

3. 文件空间名称是否正确，对应资源是否已就绪。

4. 挂载路径是否为绝对路径，是否误用了 `/tmp/` 等保留目录，是否与其他挂载路径重复或嵌套。

5. 挂载点数量是否超过 10 个。

6. 通过 OpenAPI 调用时，ToolId、访问凭证和签名地域是否正确。

> **说明**

> 如果仍无法解决，请联系技术支持或提交工单，并提供地域、沙箱模板或工具标识、挂载配置、错误信息及请求时间。为保障账号安全，请勿在工单中提供 AK/SK 等访问密钥。
