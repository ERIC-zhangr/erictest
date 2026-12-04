---
title: "Responses API"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/responses?hl=zh-cn
---

> **非公开预览版**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

Gemini Enterprise Agent Platform 上的 OpenAI 合作伙伴模型支持 OpenAI Responses API (`publishers/openai/v1/responses`)，可用于根据文本和图片输入生成文本、调用工具、控制推理工作量以及压缩对话。

## 准备工作

如需将 OpenAI 合作伙伴模型与 Gemini Enterprise Agent Platform 搭配使用，您必须完成以下步骤。必须在 Google Cloud 项目中启用 Gemini Enterprise Agent Platform API (`aiplatform.googleapis.com`)。

1. 完成 [OpenAI GPT 模型](../openai.md#preview-access)中的初始配置步骤，包括通过 Google Cloud Marketplace 购买产品并在 Model Garden 中启用模型。
2. 如果贵组织的政策限制了模型访问权限，请[在该政策中允许使用该模型](../../control-model-access.md)。

### 所需的角色

如需获得调用 OpenAI 合作伙伴模型所需的权限，请让您的管理员为您授予项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 端点

OpenAI 合作伙伴模型通过以下智能体平台基础网址提供：

- **全球端点 (`global`)：**`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1`
- **美国多区域端点 (`us`)：**
  `https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/openai/v1`

请将 `<var>PROJECT_ID</var>` 替换为您的 Google Cloud 项目 ID。

## 使用 OpenAI Python SDK 调用 Responses API

您可以使用官方 `openai` Python 库，方法是将 `base_url` 设置为您的 Agent Platform 端点，并将刷新的 Google Cloud OAuth 2.0 访问令牌作为 `api_key` 传递。为无状态请求和 ZDR 工作负载设置 `store=False`。

```python
import google.auth
from google.auth.transport.requests import Request
from openai import OpenAI

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(Request())

project_id = "PROJECT_ID"
base_url = (
    f"https://aiplatform.googleapis.com/v1/projects/{project_id}"
    "/locations/global/publishers/openai/v1"
)

client = OpenAI(
    base_url=base_url,
    api_key=credentials.token,
)

response = client.responses.create(
    model="gpt-6.1-sol",
    input="Explain how Zero Data Retention works on Agent Platform.",
    reasoning={"effort": "medium"},
    store=False,
)
print(response.output_text)
```

### 流式传输响应

如需通过服务器发送的事件 (SSE) 流式传输增量文本，请设置 `stream=True`：

```python
import google.auth
from google.auth.transport.requests import Request
from openai import OpenAI

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(Request())

project_id = "PROJECT_ID"
base_url = (
    f"https://aiplatform.googleapis.com/v1/projects/{project_id}"
    "/locations/global/publishers/openai/v1"
)

client = OpenAI(
    base_url=base_url,
    api_key=credentials.token,
)

stream = client.responses.create(
    model="gpt-6-luna",
    input="Write a short Python function to validate a JSON schema.",
    stream=True,
    store=False,
)

for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="")
```

### 紧凑的对话记录

对于长跨度智能体对话，请调用独立的压缩端点 (`POST .../responses/compact`)，将之前的消息压缩为加密的压缩项，以便传递到后续的无状态 `/responses` 调用中：

```python
import google.auth
from google.auth.transport.requests import Request
from openai import OpenAI

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(Request())

project_id = "PROJECT_ID"
base_url = (
    f"https://aiplatform.googleapis.com/v1/projects/{project_id}"
    "/locations/global/publishers/openai/v1"
)

client = OpenAI(
    base_url=base_url,
    api_key=credentials.token,
)

compacted = client.responses.compact(
    model="gpt-6-astra",
    input=[
        {"role": "user", "content": "Audit our multi-region VPC firewall rules."},
        {"role": "assistant", "content": "I checked the ingress rules for us-east1 and us-central1."},
    ],
)
print(compacted.output)
```

## 使用 OpenAI Node.js SDK 调用 Responses API

您可以将官方 `openai` Node.js 库与 Google Cloud OAuth 凭据搭配使用：

```javascript
import OpenAI from "openai";

const projectId = "PROJECT_ID";
const client = new OpenAI({
  apiKey: process.env.GOOGLE_CLOUD_ACCESS_TOKEN,
  baseURL: `https://aiplatform.googleapis.com/v1/projects/${projectId}/locations/global/publishers/openai/v1`,
});

const response = await client.responses.create({
  model: "gpt-6-luna",
  input: "Write a short summary of how authentication works on Agent Platform.",
  store: false,
});
console.log(response.output_text);
```

## 使用 OpenAI Go SDK 调用 Responses API

您可以将官方 `openai-go` 库与 Google Cloud OAuth 凭据搭配使用：

```go
package main

import (
    "context"
    "fmt"
    "os"

    "github.com/openai/openai-go/v3"
    "github.com/openai/openai-go/v3/option"
    "github.com/openai/openai-go/v3/responses"
)

func main() {
    ctx := context.Background()
    projectID := "PROJECT_ID"
    client := openai.NewClient(
        option.WithAPIKey(os.Getenv("GOOGLE_CLOUD_ACCESS_TOKEN")),
        option.WithBaseURL("https://aiplatform.googleapis.com/v1/projects/"+projectID+"/locations/global/publishers/openai/v1"),
    )

    response, err := client.Responses.New(ctx, responses.ResponseNewParams{
        Model: "gpt-6-luna",
        Input: responses.ResponseNewParamsInputUnion{
            OfString: openai.String("Write a one-sentence bedtime story about a unicorn."),
        },
        Store: openai.Bool(false),
    })
    if err != nil {
        panic(err)
    }
    fmt.Println(response.OutputText())
}
```

## 使用 curl 调用 Responses API

您可以使用 curl 直接向 Responses API 发送 REST 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。

HTTP 方法和网址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1/responses
```

请求 JSON 正文：

```
{
  "model": "gpt-6.1-sol",
  "input": "Summarize the key differences between Google Cloud and OpenAI terms.",
  "reasoning": {"effort": "medium"},
  "store": false
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意：**以下命令使用应用默认凭据。如果您尚未设置，请运行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login?hl=zh-cn)。如需了解详情，请参阅[为本地开发环境设置 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1/responses"
```

#### PowerShell (Windows)

> **注意：**以下命令使用应用默认凭据。如果您尚未设置，请运行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login?hl=zh-cn)。如需了解详情，请参阅[为本地开发环境设置 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth application-default print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1/responses" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

> **注意**：设置 `store: false` 会将请求配置为无状态，但不会启用零数据保留 (ZDR)。ZDR 需要获得 OpenAI 的项目级批准。

## 错误处理

在生产工作负载中，针对 429 和 5xx 响应构建具有抖动的指数退避算法。

| 状态代码 | 可能的原因 | 建议采取的操作 |
| --- | --- | --- |
| `401` | 访问令牌已过期或无效。 | 刷新 Google Cloud 访问令牌，然后重试请求。 |
| `403` | 调用方身份缺少所需权限，或者 API、项目或模型未启用。 | 验证 IAM 角色、API 启用情况、项目许可清单和 Model Garden 启用情况。 |
| `404` | 端点路径、位置或模型标识符不正确。 | 验证基础网址、位置细分和模型名称。 |
| `429` | 已达到速率、配额或可用容量上限。 | 请使用指数退避算法重试。如果持续出现此问题，请与您的客户支持团队联系。 |
| `5xx` | 服务器出现暂时性问题。 | 请使用指数退避算法重试。 |

## 将 Codex 关联到 Google Cloud

您可以配置 OpenAI Codex（CLI 或桌面应用），以使用 Google Cloud 身份验证通过 Google Cloud 项目路由模型请求。如需查看完整的设置说明、交互式登录步骤和手动 `config.toml` 选项，请参阅[将 OpenAI Codex 连接到Google Cloud](codex.md)。

## 后续步骤

- 在[将 OpenAI Codex 连接到Google Cloud](codex.md) 中配置开发者工具。
- 在 [OpenAI GPT 模型](../openai.md)中查看模型规范、ZDR 流程和管辖条款。
- 了解[滥用行为监控](../../abuse-monitoring.md)和[零数据保留](../../../resources/zero-data-retention.md)。
