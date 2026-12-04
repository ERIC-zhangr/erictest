# What is Azure text translation in Microsoft Foundry? - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/ai-services/translator/text-translation/overview

Azure text translation is a cloud-based REST API for multilingual translation across more than 100 supported languages and dialects. You can integrate it into applications, services, and automation workflows to translate text in real time at production scale by using REST APIs or SDKs.

The latest generally available release is `2026-06-06`. This version introduces a revised request and response schema, adds support for model selection between standard Neural Machine Translation (NMT) and supported Large Language Models (LLMs), and expands translation controls for scenarios that require adaptive output, tone, and gender-specific variations.

Translator is designed for high-volume multilingual workloads where consistency, scalability, and operational control matter. If you're currently on v3.0, plan migration and validation before rollout because `2026-06-06` includes breaking changes.

## What's new in `2026-06-06` (GA)

API version `2026-06-06` is generally available and includes breaking changes compared to v3.0.

This release adds new translation controls and model options while updating request and response contracts. If you're migrating from v3.0, plan a full validation pass for payload shape, response parsing, and production quality checks before rollout.

Important

- Azure Translator REST API `2026-06-06` introduces breaking changes.
- Thoroughly test your applications before migrating production workloads from v3.0.
- Validate code paths and internal workflows, and restrict production use to versions you have fully tested.

Key updates in `2026-06-06` include:

- **Revised request and response JSON schema**. The request array uses `inputs`, and the response array uses `value`. For an end-to-end example, see [REST API guide](https://learn.microsoft.com/azure/ai-services/translator/text-translation/2026-06-06/rest-api-guide#rest-api-code-sample-translate).
- **Model choice (NMT or LLM)**. You can select standard NMT or an LLM deployment (for example, GPT-5.1) based on quality, cost, and scenario requirements. Using LLM-based translation requires a Microsoft Foundry resource. For setup guidance, see [Create Translator resources](https://learn.microsoft.com/azure/ai-services/translator/how-to/create-translator-resource).
- **Adaptive custom translation**. You can provide up to five reference translations or an adaptive dataset index ID to influence LLM output style and terminology. For more information, see [Adaptive custom translation](https://learn.microsoft.com/azure/ai-services/translator/custom-translator/azure-ai-foundry/concepts/adaptive-custom-translation).
- **Tone and gender controls**. LLM-based translation supports tone variants (formal, informal, neutral) and gender-specific output controls.

## Core operations

The `2026-06-06` API includes the following primary operations:

These operations cover the most common runtime needs for text localization pipelines: discovering supported languages, translating text at scale, and transliterating scripts for language pairs that require script conversion.

- [**Languages**](https://learn.microsoft.com/azure/ai-services/translator/text-translation/2026-06-06/get-languages): Returns supported languages for translation operations. This request does not require authentication.

    ```bash
    https://api.cognitive.microsofttranslator.com/languages?api-version=2026-06-06
    ```
- [**Translate**](https://learn.microsoft.com/azure/ai-services/translator/text-translation/2026-06-06/translate-api): Translates source text to one or more target languages in a single `POST` request.
- [**Transliterate**](https://learn.microsoft.com/azure/ai-services/translator/text-translation/2026-06-06/transliterate-api): Converts script or character sets from one writing system to another.

For a complete request walkthrough, see [REST API guide](https://learn.microsoft.com/azure/ai-services/translator/text-translation/2026-06-06/rest-api-guide).

## Development options

Use the following options to build and deploy multilingual text translation solutions in your applications and workflows:

Choose your integration path based on how much control and automation you need. Most production systems use direct REST API or SDK integration, while portal workflows can be useful for setup, testing, and operational troubleshooting.

| Development option | Description |
| --- | --- |
| **Microsoft Foundry portal** | Use [Microsoft Foundry](https://ai.azure.com/) to manage projects, models, and related AI resources. |
| **REST API** | Integrate directly with [text translation REST APIs](https://learn.microsoft.com/azure/ai-services/translator/text-translation/2026-06-06/rest-api-guide). |
| **Client libraries (SDKs)** | Build with supported SDKs using [client library quickstarts](https://learn.microsoft.com/azure/ai-services/translator/text-translation/quickstart/client-library-sdk). |
| **Docker container** | Use the Translator container for supported disconnected or controlled scenarios. Start with [Container: translate text](https://learn.microsoft.com/azure/ai-services/translator/containers/translate-text-parameters). |

## Authentication

All text translation requests require authentication headers. For production deployments, choose an approach that matches your security and operations model. Resource keys are simple to start with, while Microsoft Entra ID is typically preferred for enterprise environments that require centralized identity and keyless access.

| Method | Description |
| --- | --- |
| **Resource key** | Pass `Ocp-Apim-Subscription-Key` from your Translator resource. |
| **Bearer token** | Obtain a time-limited token and send it in the `Authorization` header. |
| **Microsoft Entra ID** | Use managed identities or service principals for keyless authentication. |

For required headers and endpoint-specific examples, see [Authentication and authorization](https://learn.microsoft.com/azure/ai-services/translator/text-translation/reference/authentication).

## Endpoints and data residency

Text translation supports global, geography, and resource-specific endpoints. Endpoint selection determines where Translator processes NMT requests. For endpoint URLs, processing locations, and Foundry LLM deployment differences, see [Region support for Azure Translator](https://learn.microsoft.com/azure/ai-services/translator/region-support).

## LLM processing, limits, and pricing

For mixed NMT and LLM deployments, treat model routing, limits, and cost as part of your runtime design. Throughput and payload sizing differ between NMT and LLM paths, so baseline both latency and cost before scaling traffic.

### Service limits

| Operation | Maximum number of array elements | Maximum size of array element | LLM maximum number of array elements | LLM maximum size of array element |
| --- | --- | --- | --- | --- |
| Translate | 1,000 | 50,000 | 50 | 5,000 |

For broader quotas and limits, see [Service limits - Translator](https://learn.microsoft.com/azure/ai-services/translator/service-limits#text-translation).

### Pricing

- NMT translation is billed by source-text characters. See [Azure Translator pricing](https://azure.microsoft.com/pricing/details/cognitive-services/translator-text-api/).
- LLM translation is billed by processed input and output tokens. See [Azure OpenAI pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

If you support multiple traffic tiers, define routing rules that reserve LLM use for scenarios that require adaptive behavior, tone control, or richer contextual handling, and keep high-volume baseline traffic on NMT where appropriate.

## Troubleshooting

If a request fails, start with the HTTP status and the service error code.

In production systems, the fastest way to isolate issues is to log request IDs, endpoint, region, API version, and key headers with each failed call. This context helps distinguish authentication, quota, payload, and feature-availability failures.

| Symptom | Likely cause | Resolution |
| --- | --- | --- |
| `401 Unauthorized` | Missing or invalid subscription key. | Verify `Ocp-Apim-Subscription-Key` and resource association. |
| `403 Forbidden` | Valid credentials but unsupported operation or configuration. | Confirm region, resource type, and feature availability. |
| `429 Too Many Requests` | Rate or quota exceeded. | Reduce request rate and review [service limits](https://learn.microsoft.com/azure/ai-services/translator/service-limits#text-translation). |
| `400 Bad Request` | Invalid payload or unsupported language value. | Validate request JSON and [supported languages](https://learn.microsoft.com/azure/ai-services/translator/language-support). |

For detailed codes, see [Response codes and messages](https://learn.microsoft.com/azure/ai-services/translator/text-translation/reference/status-response-codes).

## Get started

Use this sequence to move from provisioning to your first validated translation workflow. Keep test payloads small at first, then scale request size and concurrency after you validate authentication, endpoint routing, and response handling.

1. [Create a Translator resource](https://learn.microsoft.com/azure/ai-services/translator/how-to/create-translator-resource).
2. [Get access keys and endpoint URL](https://learn.microsoft.com/azure/ai-services/translator/how-to/create-translator-resource#authentication-keys-and-endpoint-url).
3. Run the [text translation quickstart](https://learn.microsoft.com/azure/ai-services/translator/text-translation/quickstart/rest-api)in your preferred language:
    - [C#/.NET](https://learn.microsoft.com/azure/ai-services/translator/text-translation/quickstart/rest-api?tabs=csharp)
    - [Go](https://learn.microsoft.com/azure/ai-services/translator/text-translation/quickstart/rest-api?tabs=go)
    - [Java](https://learn.microsoft.com/azure/ai-services/translator/text-translation/quickstart/rest-api?tabs=java)
    - [JavaScript/Node.js](https://learn.microsoft.com/azure/ai-services/translator/text-translation/quickstart/rest-api?tabs=nodejs)
    - [Python](https://learn.microsoft.com/azure/ai-services/translator/text-translation/quickstart/rest-api?tabs=python)