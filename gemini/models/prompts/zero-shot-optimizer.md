---
title: "零样本优化器"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/zero-shot-optimizer?hl=zh-cn
---

借助**零样本优化器**，您可以自动优化和改进用户撰写的提示。通常，由于语言含糊不清、缺少上下文或包含无关信息，提示可能无法生成您想要的模型回答。此优化器会分析并改写现有提示，使其更清晰、更有效，并更好地与模型的功能相契合，最终生成更优质的回答。

零样本优化器特别适合以下情况：

- **适应模型更新**：升级到较新版本的模型后，您现有的提示可能无法再发挥最佳效果。
- **增强提示理解能力**：当提示措辞复杂或可能被误解时，该工具可以重新措辞，以最大限度地提高清晰度和准确性，从而减少出现不良结果的可能性。

您可以通过以下两种方式使用优化器：

- **指令生成**：您无需从头开始编写复杂的系统指令，只需用简单明了的语言描述您的目标或任务即可。然后，优化器将生成一套完整且结构合理的系统指令，旨在实现您的目标。
- **提示优化**：您有一个可用的提示，但模型的输出不一致、略微偏离主题，或者缺乏您想要的细节。优化器可以帮助改进提示，以便获得更好的输出。

优化器支持 Gemini 支持的所有语言的提示优化，并且可通过 [Agent Platform SDK](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/libraries?hl=zh-cn) 使用

## 准备工作

为确保 [Compute Engine 默认服务账号](https://docs.cloud.google.com/iam/docs/service-account-types?hl=zh-cn#default)具有优化提示所需的权限，请让您的管理员向该服务账号以及具有 Agent Platform User (`roles/aiplatform.user`) 角色的用户账号授予项目的以下 IAM 角色：

> **重要提示：**您必须向 Compute Engine 默认服务账号以及具有 Agent Platform User (`roles/aiplatform.user`) 角色的用户账号授予这些角色。如果未能向正确的主账号授予这些角色，可能会导致权限错误。

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)
- [Vertex AI Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.serviceAgent) (`roles/aiplatform.serviceAgent`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您的管理员也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)为 [Compute Engine 默认服务账号](https://docs.cloud.google.com/iam/docs/service-account-types?hl=zh-cn#default)和您的用户账号授予所需的权限。

## 优化提示

```python
# Import libraries
import vertexai
import logging

# Google Colab authentication
from google.colab import auth
PROJECT_NAME = "PROJECT"
auth.authenticate_user(project_id=PROJECT_NAME)

# Initialize the Agent Platform client
client = vertexai.Client(project=PROJECT_NAME, location='us-central1')

# Input original prompt to optimize
prompt = """You are a professional chef. Your goal is teaching how to cook healthy cooking recipes to your apprentice.

Given a question from your apprentice and some context, provide the correct answer to the question.
Use the context to return a single and correct answer with some explanation.
"""

# Optimize prompt
output = client.prompt_optimizer.optimize_prompt(prompt=prompt)

# View optimized prompt
print(output.model_dump_json(indent=2))
```

此 `output` 对象属于 `OptimizeResponse` 类型，可提供有关优化流程的信息。最重要的部分是 `suggested_prompt`，其中包含经过优化的提示，您可以使用该提示从模型中获得更好的结果。其他字段（尤其是 `applicable_guidelines`）有助于了解系统改进提示的原因和方式，从而帮助您日后撰写更好的提示。以下是输出示例：

```json
{
  "optimization_mode": "zero_shot",
  "applicable_guidelines": [
    {
      "applicable_guideline": "Structure",
      "suggested_improvement": "Add role definition.",
      "text_before_change": "...",
      "text_after_change": "Role: You are an AI assistant...\n\nTask Context:\n..."
    },
    {
      "applicable_guideline": "RedundancyInstructions",
      "suggested_improvement": "Remove redundant explanation.",
      "text_before_change": "...",
      "text_after_change": ""
    }
  ],
  "original_prompt": "...",
  "suggested_prompt": "Role: You are an AI assistant...\n\nTask Context:\n..."
}
```

### 针对较小模型进行优化

与较大的模型相比，Gemma 3n E4B 等较小的模型具有不同的指令遵循能力。对大型模型表现良好的提示可能不适合这些较小的模型。零样本优化器提供 `gemini_nano` 模式来解决此问题。`gemini_nano` 模式会优化提示，使其专门契合较小模型的特征，这有助于生成更符合较小模型功能的提示。

以下示例展示了如何针对较小的模型优化提示：

```python
client = vertexai.Client(project=PROJECT_NAME, location='us-central1')
prompt = 'Generate system instructions for analyzing medical articles'

# optimize_prompt returns OptimizeResponse type, which has 2 fields: raw_text_response and parsed_response
# raw_text_response is guaranteed and always will be given to the user.
# parsed_response is not guaranteed. If parsing is possible, the parsed response is stored in this field.
#    parsed_response contains the following 4 fields:
#    optimization_type, applicable_guidelines, original_prompt, suggested_prompt
response = client.prompt_optimizer.optimize_prompt(
    prompt=prompt,
    config=vertexai.types.OptimizeConfig(
        optimization_target=vertexai.types.OptimizeTarget.OPTIMIZATION_TARGET_GEMINI_NANO
        )
    )

# print(response.raw_text_response)
print(response.parsed_response.suggested_prompt)
```
