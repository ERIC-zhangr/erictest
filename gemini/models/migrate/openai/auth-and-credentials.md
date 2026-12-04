---
title: "身份验证"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials?hl=zh-cn
---

如需使用 OpenAI Python 库，请安装 OpenAI SDK：

```bash
pip install openai
```

如需使用 Chat Completions API 进行身份验证，您可以修改客户端设置或更改环境配置以使用 Google 身份验证和 Agent Platform 端点。选择更简单的方法，然后根据您要调用 Gemini 模型还是自行部署的 Model Garden 模型，按照相应的设置步骤操作。

Model Garden 中的某些模型和[受支持的 Hugging Face 模型](../../open-models/use-hugging-face-models.md)需要先[部署到 Gemini Enterprise Agent Platform 端点](../../../machine-learning/general/deployment.md)，然后才能处理请求。从 Chat Completions API 调用这些自行部署的模型时，您需要指定端点 ID。如需列出现有的 Agent Platform 端点，请使用 [`gcloud ai endpoints list` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list?hl=zh-cn)。

### 客户端设置

如需在 Python 中以编程方式获取 Google 凭据，您可以使用 `google-auth` Python SDK：

```bash
pip install google-auth requests
```

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
import openai

from google.auth import default
import google.auth.transport.requests

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())
# Note: the credential lives for 1 hour by default (https://cloud.google.com/docs/authentication/token-types#at-lifetime); after expiration, it must be refreshed.

##############################
# Choose one of the following:
##############################

# If you are calling a Gemini model, set the ENDPOINT_ID variable to use openapi.
ENDPOINT_ID = "openapi"

# If you are calling a self-deployed model from Model Garden, set the
# ENDPOINT_ID variable and set the client's base URL to use your endpoint.
# ENDPOINT_ID = "YOUR_ENDPOINT_ID"

# OpenAI Client
client = openai.OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/{ENDPOINT_ID}",
    api_key=credentials.token,
)
```

默认情况下，服务账号访问令牌的有效期为 1 小时。您可以[延长服务账号访问令牌的有效期](https://docs.cloud.google.com/docs/authentication/token-types?hl=zh-cn#extend-sa-access-token-lifetime)，也可以定期刷新令牌并更新 `openai.api_key` 变量。

### 环境变量

[安装](https://docs.cloud.google.com/sdk/docs/install-sdk?hl=zh-cn) Google Cloud CLI。 OpenAI 库可以读取 `OPENAI_API_KEY` 和 `OPENAI_BASE_URL` 环境变量，以更改其默认客户端中的身份验证和端点。
设置以下变量：

```bash
$ export PROJECT_ID=PROJECT_ID
$ export LOCATION=LOCATION
$ export OPENAI_API_KEY="$(gcloud auth application-default print-access-token)"
```

如需调用 Gemini 模型，请设置 `MODEL_ID` 变量并使用 `openapi` 端点：

```bash
$ export MODEL_ID=MODEL_ID
$ export OPENAI_BASE_URL="https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/openapi"
```

如需从 Model Garden 调用自行部署的模型，请设置 `ENDPOINT` 变量，并改为在网址中使用该变量：

```bash
$ export ENDPOINT=ENDPOINT_ID
$ export OPENAI_BASE_URL="https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT}"
```

接下来，初始化客户端：

```python
client = openai.OpenAI()
```

Gemini Chat Completions API 使用 OAuth 和[短期有效的访问令牌](https://docs.cloud.google.com/iam/docs/create-short-lived-credentials-direct?hl=zh-cn#sa-credentials-oauth)进行身份验证。
默认情况下，服务账号访问令牌的有效期为 1 小时。您可以[延长服务账号访问令牌的有效期](https://docs.cloud.google.com/docs/authentication/token-types?hl=zh-cn#extend-sa-access-token-lifetime)，也可以定期刷新令牌并更新 `openai.api_key` 变量。

## 刷新凭据

以下示例展示了如何根据需要自动刷新凭据：

### Python

```python
from typing import Any

import google.auth
import google.auth.transport.requests
import openai

class OpenAICredentialsRefresher:
    def __init__(self, **kwargs: Any) -> None:
        # Set a placeholder key here
        self.client = openai.OpenAI(**kwargs, api_key="PLACEHOLDER")
        self.creds, self.project = google.auth.default(
            scopes=["https://www.googleapis.com/auth/cloud-platform"]
        )

    def __getattr__(self, name: str) -> Any:
        if not self.creds.valid:
            self.creds.refresh(google.auth.transport.requests.Request())

            if not self.creds.valid:
                raise RuntimeError("Unable to refresh auth")

            self.client.api_key = self.creds.token
        return getattr(self.client, name)

    # TODO(developer): Update and un-comment below lines
    # project_id = "PROJECT_ID"
    # location = "global"

    client = OpenAICredentialsRefresher(
        base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
    )

    response = client.chat.completions.create(
        model="google/gemini-3.8-flash",
        messages=[{"role": "user", "content": "Why is the sky blue?"}],
    )

    print(response)
```

## 后续步骤

- 查看使用 OpenAI 兼容语法调用 [Chat Completions API](examples.md) 的示例。
- 查看使用 OpenAI 兼容语法调用 [Inference API](../../../reference/rest/v1/projects.locations.endpoints/generateContent.md) 的示例。
- 查看使用 OpenAI 兼容语法调用 [Function Calling API](../../../reference/models/function-calling.md#examples) 的示例。
- 详细了解 [Gemini API](../../../models.md)。
- 详细了解如何[迁移到最新的 Gemini 模型](../../migrate.md)。
