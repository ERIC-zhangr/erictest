# Region availability for Foundry Models sold by Azure - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability

Microsoft Foundry provides customers with choices on the hosting structure that fits their business and usage patterns. In Foundry Models sold by Azure, model offerings include both Azure OpenAI models and models from other providers. This article introduces regional availability across both collections.

Serverless API deployment in Microsoft Foundry includes three deployment categories: *standard* (pay-per-token), *provisioned* (reserved capacity), and *batch* (for asynchronous requests). Within these categories, you can choose global, data zone, or regional deployment types based on your compliance requirements. For all deployment types, data stored at rest remains in the designated Azure geography (Americas, Europe, Asia Pacific, and Middle East and Africa). However, inferencing data is processed as follows:

- **Global** types: Might be processed in any Azure region where the model is deployed
- **Data Zone** types: Processed anywhere within the Microsoft-specified data zone (US, EU, or Asia Pacific (APAC))
- **Standard/Regional** types: Processed in the region associated with your deployment (not available for batch deployments)

All deployments can perform the exact same inference operations, but the billing, scale, and performance are substantially different. To learn more about Microsoft Foundry deployment types, including *batch* deployment types, see [Deployment types for Microsoft Foundry Models](deployment-types.md).

Tip

Use the tabs at the top of this page to switch deployment categories: [Standard deployment options](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability?pivots=standard), [Provisioned deployment options](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability?pivots=provisioned), and [Batch deployment options](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability?pivots=batch).

::: zone pivot="standard"

## Global Standard

For **global deployments**, Azure OpenAI can process prompts and responses in any Azure region where you deploy the model.

For the complete list of model router regions, see [Model router supported regions](../../openai/concepts/model-router-models.md#supported-regions).

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadacentral** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| computer-use-preview | 2025-03-11 | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4.1 | 2025-04-14 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini-transcribe | 2025-03-20 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-4o-mini-transcribe | 2025-12-15 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-4o-mini-tts | 2025-03-20 | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4o-mini-tts | 2025-12-15 | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4o-transcribe | 2025-03-20 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-4o-transcribe-diarize | 2025-10-15 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-5 | 2025-08-07 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-codex | 2025-09-15 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-nano | 2025-08-07 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-pro | 2025-10-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex-max | 2025-12-04 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex-mini | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-nano | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-pro | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-terra | 2026-10-26 | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| gpt-audio | 2025-08-28 | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-audio-1.5 | 2026-02-23 | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-audio-mini | 2025-10-06 | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-audio-mini | 2025-12-15 | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-chat-latest | 2026-10-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-05-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-05-28 | - | - | - | - | - | ✅ | - | ✅ | - | ✅ |
| gpt-chat-latest | 2026-06-24 | - | - | - | - | - | ✅ | - | ✅ | - | ✅ |
| gpt-image-1 | 2025-04-15 | - | - | - | - | - | ✅ | - | - | - | ✅ |
| gpt-image-1-mini | 2025-10-06 | - | - | - | - | - | ✅ | - | - | - | ✅ |
| gpt-image-1.5 | 2025-12-16 | - | - | - | - | - | ✅ | - | - | - | ✅ |
| gpt-image-2 | 2026-04-21 | - | - | - | - | - | ✅ | - | - | - | ✅ |
| gpt-image-2.5-flare | 2026-09-08 | - | - | - | - | - | ✅ | - | - | - | ✅ |
| gpt-image-2.5-sunburst | 2026-09-08 | - | - | - | - | - | ✅ | - | - | - | ✅ |
| gpt-live-1 | 2026-09-10 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-live-transcribe | 2026-07-28 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime | 2025-08-28 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-1.5 | 2026-02-23 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-2 | 2026-05-06 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-2.1 | 2026-07-07 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-2.1-mini | 2026-07-07 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-mini | 2025-10-06 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-mini | 2025-12-15 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-translate | 2026-05-06 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-whisper | 2026-05-06 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-transcribe | 2026-07-28 | - | ✅ | - | ✅ | - | ✅ | - | - | - | ✅ |
| model-router | 2025-11-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **northeurope** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **switzerlandwest** | **uksouth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| computer-use-preview | 2025-03-11 | - | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4o-mini-transcribe | 2025-03-20 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4o-mini-transcribe | 2025-12-15 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4o-transcribe | 2025-03-20 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4o-transcribe-diarize | 2025-10-15 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-5-codex | 2025-09-15 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-5-nano | 2025-08-07 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-5-pro | 2025-10-06 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex-max | 2025-12-04 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex-mini | 2025-11-13 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-nano | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-pro | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-terra | 2026-10-26 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-audio | 2025-08-28 | - | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-audio-1.5 | 2026-02-23 | - | - | - | ✅ | - | - | - | ✅ | - | - | - | - |
| gpt-audio-mini | 2025-10-06 | - | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-audio-mini | 2025-12-15 | - | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-chat-latest | 2026-10-07 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-08-06 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-05-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-05-28 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-chat-latest | 2026-06-24 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-image-1 | 2025-04-15 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-image-1-mini | 2025-10-06 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-image-1.5 | 2025-12-16 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-image-2 | 2026-04-21 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-image-2.5-flare | 2026-09-08 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-image-2.5-sunburst | 2026-09-08 | - | - | - | - | - | ✅ | - | ✅ | - | - | - | - |
| gpt-live-1 | 2026-09-10 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-live-transcribe | 2026-07-28 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime | 2025-08-28 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-1.5 | 2026-02-23 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-2 | 2026-05-06 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-2.1 | 2026-07-07 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-2.1-mini | 2026-07-07 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-mini | 2025-10-06 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-mini | 2025-12-15 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-translate | 2026-05-06 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-realtime-whisper | 2026-05-06 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-transcribe | 2026-07-28 | ✅ | - | - | - | - | - | - | ✅ | - | - | - | - |
| model-router | 2025-11-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| computer-use-preview | 2025-02-11 | - | - | - | - | ✅ |
| computer-use-preview | 2025-03-11 | - | - | - | - | ✅ |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o-mini-transcribe | 2025-03-20 | - | - | - | - | ✅ |
| gpt-4o-mini-transcribe | 2025-12-15 | - | - | - | - | ✅ |
| gpt-4o-transcribe | 2025-03-20 | - | - | - | - | ✅ |
| gpt-4o-transcribe-diarize | 2025-10-15 | - | - | - | - | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-codex | 2025-09-15 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-nano | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-pro | 2025-10-06 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex-max | 2025-12-04 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex-mini | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-nano | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-pro | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-terra | 2026-10-26 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-10-07 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-05-05 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-live-1 | 2026-09-10 | - | - | - | - | ✅ |
| gpt-live-transcribe | 2026-07-28 | - | - | - | - | ✅ |
| gpt-realtime | 2025-08-28 | - | - | - | - | ✅ |
| gpt-realtime-1.5 | 2026-02-23 | - | - | - | - | ✅ |
| gpt-realtime-2 | 2026-05-06 | - | - | - | - | ✅ |
| gpt-realtime-2.1 | 2026-07-07 | - | - | - | - | ✅ |
| gpt-realtime-2.1-mini | 2026-07-07 | - | - | - | - | ✅ |
| gpt-realtime-mini | 2025-10-06 | - | - | - | - | ✅ |
| gpt-realtime-mini | 2025-12-15 | - | - | - | - | ✅ |
| gpt-realtime-translate | 2026-05-06 | - | - | - | - | ✅ |
| gpt-realtime-whisper | 2026-05-06 | - | - | - | - | ✅ |
| gpt-transcribe | 2026-07-28 | - | - | - | - | ✅ |
| model-router | 2025-11-18 | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** | **uaenorth** |
| --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ |
| gpt-4o-mini-transcribe | 2025-03-20 | - | ✅ |
| gpt-4o-mini-transcribe | 2025-12-15 | - | ✅ |
| gpt-4o-transcribe | 2025-03-20 | - | ✅ |
| gpt-4o-transcribe-diarize | 2025-10-15 | - | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ |
| gpt-5-codex | 2025-09-15 | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ |
| gpt-5-nano | 2025-08-07 | ✅ | ✅ |
| gpt-5-pro | 2025-10-06 | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ |
| gpt-5.1-codex-max | 2025-12-04 | ✅ | ✅ |
| gpt-5.1-codex-mini | 2025-11-13 | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ |
| gpt-5.4-nano | 2026-03-17 | ✅ | ✅ |
| gpt-5.4-pro | 2026-03-05 | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ |
| gpt-6.1-terra | 2026-10-26 | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ |
| gpt-chat-latest | 2026-10-07 | ✅ | ✅ |
| gpt-chat-latest | 2026-08-06 | ✅ | ✅ |
| gpt-chat-latest | 2026-05-05 | ✅ | ✅ |
| gpt-image-1 | 2025-04-15 | - | ✅ |
| gpt-image-1-mini | 2025-10-06 | - | ✅ |
| gpt-image-1.5 | 2025-12-16 | - | ✅ |
| gpt-image-2 | 2026-04-21 | - | ✅ |
| gpt-image-2.5-flare | 2026-09-08 | - | ✅ |
| gpt-image-2.5-sunburst | 2026-09-08 | - | ✅ |
| gpt-live-1 | 2026-09-10 | - | ✅ |
| gpt-live-transcribe | 2026-07-28 | - | ✅ |
| gpt-realtime | 2025-08-28 | - | ✅ |
| gpt-realtime-1.5 | 2026-02-23 | - | ✅ |
| gpt-realtime-2 | 2026-05-06 | - | ✅ |
| gpt-realtime-2.1 | 2026-07-07 | - | ✅ |
| gpt-realtime-2.1-mini | 2026-07-07 | - | ✅ |
| gpt-realtime-mini | 2025-10-06 | - | ✅ |
| gpt-realtime-mini | 2025-12-15 | - | ✅ |
| gpt-realtime-translate | 2026-05-06 | - | ✅ |
| gpt-realtime-whisper | 2026-05-06 | - | ✅ |
| gpt-transcribe | 2026-07-28 | - | ✅ |
| model-router | 2025-11-18 | ✅ | ✅ |
| text-embedding-3-large | 1 | ✅ | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ |

---

#### Flex processing for Global Standard (preview)

The following regions support [Flex processing](../../openai/how-to/flex-processing.md) on Global Standard deployments of the listed Azure OpenAI model versions.

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadacentral** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **switzerlandwest** | **uksouth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** | **uaenorth** |
| --- | --- | --- | --- |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ |

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadacentral** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westcentralus** | **westus** | **westus2** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cohere-command-a | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-command-a-plus-05-2026 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-rerank-v4.0-fast | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-rerank-v4.0-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V3.2-Speciale | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Flash | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Flash-0731 | 2026-07-31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Pro | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX-1.1-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.1-Kontext-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-flex | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.6 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.7 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.6 | 2026-04-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.7-Code | 2026-06-12 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 3 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 4 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 5 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-4-Maverick-17B-128E-Instruct-FP8 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| MAI-Image-2.5 | 2026-06-02 | - | - | - | - | ✅ | - | - | - | ✅ | ✅ | - | - |
| MAI-Image-2.5-Flash | 2026-06-02 | - | - | - | - | ✅ | - | - | - | ✅ | ✅ | - | - |
| MAI-Image-2.5-Pro | 2026-06-19 | - | - | - | - | ✅ | - | - | - | ✅ | ✅ | - | - |
| MAI-Image-2.6 | 2026-07-31 | - | - | - | - | ✅ | - | - | - | ✅ | ✅ | - | - |
| MAI-Image-2.6-Flash | 2026-07-31 | - | - | - | - | ✅ | - | - | - | ✅ | ✅ | - | - |
| MAI-Thinking-1 | 2026-06-01 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Microsoft-Decision-1.1 | 1 | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Mistral-Large-3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-large-4-latest | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-medium-3-5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-ocr-4-0 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 3 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 4 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 5 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 6 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 7 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-mini-instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-mini-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-multimodal-instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **switzerlandwest** | **uksouth** | **ukwest** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cohere-command-a | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-command-a-plus-05-2026 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-rerank-v4.0-fast | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-rerank-v4.0-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V3.2-Speciale | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Flash | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Flash-0731 | 2026-07-31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Pro | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX-1.1-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.1-Kontext-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-flex | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.6 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.7 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.6 | 2026-04-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.7-Code | 2026-06-12 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 3 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 4 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 5 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-4-Maverick-17B-128E-Instruct-FP8 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| MAI-Image-2.5 | 2026-06-02 | - | - | - | - | - | - | ✅ | - | - | - | - | ✅ |
| MAI-Image-2.5-Flash | 2026-06-02 | - | - | - | - | - | - | ✅ | - | - | - | - | ✅ |
| MAI-Image-2.5-Pro | 2026-06-19 | - | - | - | - | - | - | ✅ | - | - | - | - | ✅ |
| MAI-Image-2.6 | 2026-07-31 | - | - | - | - | - | - | ✅ | - | - | - | - | ✅ |
| MAI-Image-2.6-Flash | 2026-07-31 | - | - | - | - | - | - | ✅ | - | - | - | - | ✅ |
| MAI-Thinking-1 | 2026-06-01 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Microsoft-Decision-1.1 | 1 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | - | - | - | ✅ |
| Mistral-Large-3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-large-4-latest | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-medium-3-5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-ocr-4-0 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 3 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 4 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 5 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 6 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 7 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-mini-instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-mini-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-multimodal-instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **japanwest** | **koreacentral** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| cohere-command-a | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-command-a-plus-05-2026 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-rerank-v4.0-fast | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-rerank-v4.0-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V3.2-Speciale | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Flash | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Flash-0731 | 2026-07-31 | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Pro | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX-1.1-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.1-Kontext-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-flex | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.6 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.7 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.6 | 2026-04-20 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Kimi-K2.7-Code | 2026-06-12 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 2 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 3 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 4 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 5 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-4-Maverick-17B-128E-Instruct-FP8 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| MAI-Image-2.5 | 2026-06-02 | - | - | - | - | ✅ |
| MAI-Image-2.5-Flash | 2026-06-02 | - | - | - | - | ✅ |
| MAI-Image-2.5-Pro | 2026-06-19 | - | - | - | - | ✅ |
| MAI-Image-2.6 | 2026-07-31 | - | - | - | - | ✅ |
| MAI-Image-2.6-Flash | 2026-07-31 | - | - | - | - | ✅ |
| MAI-Thinking-1 | 2026-06-01 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Microsoft-Decision-1.1 | 1 | - | - | - | - | - |
| Mistral-Large-3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-large-4-latest | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-medium-3-5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-ocr-4-0 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 2 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 3 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 4 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 5 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 6 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4 | 7 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-mini-instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-mini-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-multimodal-instruct | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Phi-4-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** | **uaenorth** |
| --- | --- | --- | --- |
| cohere-command-a | 1 | ✅ | ✅ |
| Cohere-command-a-plus-05-2026 | 1 | ✅ | ✅ |
| Cohere-rerank-v4.0-fast | 1 | ✅ | ✅ |
| Cohere-rerank-v4.0-pro | 1 | ✅ | ✅ |
| DeepSeek-V3.2 | 1 | ✅ | ✅ |
| DeepSeek-V3.2-Speciale | 1 | ✅ | ✅ |
| DeepSeek-V4-Flash | 2026-04-23 | ✅ | ✅ |
| DeepSeek-V4-Flash-0731 | 2026-07-31 | ✅ | ✅ |
| DeepSeek-V4-Pro | 2026-04-23 | ✅ | ✅ |
| FLUX-1.1-pro | 1 | ✅ | ✅ |
| FLUX.1-Kontext-pro | 1 | ✅ | ✅ |
| FLUX.2-flex | 1 | ✅ | ✅ |
| FLUX.2-pro | 1 | ✅ | ✅ |
| grok-4-1-fast-non-reasoning | 1 | ✅ | ✅ |
| grok-4-1-fast-reasoning | 1 | ✅ | ✅ |
| grok-4-20-non-reasoning | 1 | ✅ | ✅ |
| grok-4-20-reasoning | 1 | ✅ | ✅ |
| grok-4.3 | 1 | ✅ | ✅ |
| grok-4.6 | 1 | ✅ | ✅ |
| grok-4.7 | 1 | ✅ | ✅ |
| Kimi-K2.5 | 1 | ✅ | ✅ |
| Kimi-K2.6 | 2026-04-20 | ✅ | ✅ |
| Kimi-K2.7-Code | 2026-06-12 | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 1 | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 2 | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 3 | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 4 | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 5 | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ |
| Llama-4-Maverick-17B-128E-Instruct-FP8 | 1 | ✅ | ✅ |
| MAI-Image-2.5 | 2026-06-02 | - | ✅ |
| MAI-Image-2.5-Flash | 2026-06-02 | - | ✅ |
| MAI-Image-2.5-Pro | 2026-06-19 | - | ✅ |
| MAI-Image-2.6 | 2026-07-31 | - | ✅ |
| MAI-Image-2.6-Flash | 2026-07-31 | - | ✅ |
| MAI-Thinking-1 | 2026-06-01 | ✅ | ✅ |
| Microsoft-Decision-1.1 | 1 | - | - |
| Mistral-Large-3 | 1 | ✅ | ✅ |
| mistral-large-4-latest | 1 | ✅ | ✅ |
| mistral-medium-3-5 | 1 | ✅ | ✅ |
| mistral-ocr-4-0 | 1 | ✅ | ✅ |
| Phi-4 | 2 | ✅ | ✅ |
| Phi-4 | 3 | ✅ | ✅ |
| Phi-4 | 4 | ✅ | ✅ |
| Phi-4 | 5 | ✅ | ✅ |
| Phi-4 | 6 | ✅ | ✅ |
| Phi-4 | 7 | ✅ | ✅ |
| Phi-4-mini-instruct | 1 | ✅ | ✅ |
| Phi-4-mini-reasoning | 1 | ✅ | ✅ |
| Phi-4-multimodal-instruct | 1 | ✅ | ✅ |
| Phi-4-reasoning | 1 | ✅ | ✅ |

---

## Data Zone Standard

For **Data Zone** deployments, Microsoft processes prompts and responses anywhere within the specified data zone: United States (data processed anywhere within the US), European Union (data processed within any EU member nation), or Asia Pacific (data processed within any Asia Pacific nation).

For the complete list of model router regions, see [Model router supported regions](../../openai/concepts/model-router-models.md#supported-regions).

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-transcribe | 2025-03-20 | ✅ | - | ✅ | - | - | - | - |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-nano | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-nano | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-terra | 2026-10-26 | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-10-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-image-1.5 | 2025-12-16 | - | - | ✅ | - | - | - | ✅ |
| gpt-live-1 | 2026-09-10 | ✅ | - | ✅ | - | - | - | ✅ |
| gpt-realtime-1.5 | 2026-02-23 | ✅ | - | ✅ | - | - | - | - |
| gpt-realtime-2 | 2026-05-06 | ✅ | - | ✅ | - | - | - | - |
| gpt-realtime-2.1 | 2026-07-07 | ✅ | - | ✅ | - | - | - | - |
| gpt-realtime-translate | 2026-05-06 | ✅ | - | ✅ | - | - | - | ✅ |
| model-router | 2025-11-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **northeurope** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | - | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | - | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o-transcribe | 2025-03-20 | ✅ | - | - | - | - | - | - | ✅ | - | - |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5-nano | 2025-08-07 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | - | - | - | - | - | - | ✅ | - | - |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-nano | 2026-03-17 | - | - | - | ✅ | - | - | - | - | - | - |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-terra | 2026-10-26 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-image-1.5 | 2025-12-16 | - | - | - | - | - | ✅ | - | ✅ | - | - |
| gpt-realtime-1.5 | 2026-02-23 | ✅ | - | - | - | - | - | - | ✅ | - | - |
| gpt-realtime-2.1 | 2026-07-07 | ✅ | - | - | - | - | - | - | ✅ | - | - |
| model-router | 2025-11-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-terra | 2026-10-26 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-astra | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.2-sol | 2026-11-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-chat-latest | 2026-10-07 | ✅ | ✅ | ✅ | ✅ | ✅ |
| model-router | 2025-11-18 | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
| **Model** | **Version** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westcentralus** | **westus** | **westus2** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V4-Flash | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Pro | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX-1.1-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.1-Kontext-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-1-fast-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-non-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4-20-reasoning | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| grok-4.7 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Microsoft-Decision-1.1 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Mistral-Large-3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-large-4-latest | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-medium-3-5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-ocr-4-0 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **polandcentral** | **spaincentral** | **swedencentral** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cohere-rerank-v4.0-fast | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Cohere-rerank-v4.0-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DeepSeek-V4-Flash | 2026-04-23 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX-1.1-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.1-Kontext-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| FLUX.2-pro | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Microsoft-Decision-1.1 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Mistral-Large-3 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-large-4-latest | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-medium-3-5 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| mistral-ocr-4-0 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **japanwest** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Microsoft-Decision-1.1 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

## Standard/Regional

For **Standard/Regional** deployments, Azure OpenAI processes prompts and responses in the region associated with your deployment.

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | - | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-large | 1 | - | ✅ | - | ✅ | ✅ | - | - | - | ✅ |
| text-embedding-3-small | 1 | - | ✅ | - | ✅ | ✅ | - | - | ✅ | - |
| text-embedding-ada-002 | 1 | - | - | - | ✅ | - | - | ✅ | - | - |
| text-embedding-ada-002 | 2 | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| tts | 001 | - | - | - | - | - | ✅ | - | - | ✅ |
| tts-hd | 001 | - | - | - | - | - | ✅ | - | - | ✅ |
| whisper | 001 | - | - | - | - | ✅ | ✅ | - | - | - |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **uksouth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | - | - | - | - | - | ✅ | ✅ | - | - |
| gpt-4.1-mini | 2025-04-14 | ✅ | - | - | - | - | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | - | - | - | - | - | ✅ | - | - | - |
| gpt-4o | 2024-08-06 | - | - | - | - | - | ✅ | - | - | - |
| gpt-4o | 2024-11-20 | ✅ | - | ✅ | - | - | ✅ | ✅ | ✅ | - |
| gpt-4o-mini | 2024-07-18 | - | - | - | - | - | ✅ | - | - | - |
| gpt-5.1 | 2025-11-13 | - | - | - | - | - | ✅ | ✅ | - | - |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - |
| text-embedding-3-small | 1 | - | - | - | - | - | - | ✅ | - | - |
| text-embedding-ada-002 | 2 | ✅ | - | ✅ | - | - | ✅ | ✅ | ✅ | ✅ |
| tts | 001 | - | - | - | - | - | ✅ | - | - | - |
| tts-hd | 001 | - | - | - | - | - | ✅ | - | - | - |
| whisper | 001 | - | - | ✅ | - | - | ✅ | ✅ | - | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | - | - | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | - | - | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | - | - | - | - |
| text-embedding-3-large | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| text-embedding-3-small | 1 | ✅ | ✅ | - | - | - |
| text-embedding-ada-002 | 2 | ✅ | ✅ | - | - | ✅ |
| whisper | 001 | - | - | - | - | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** | **uaenorth** |
| --- | --- | --- | --- |
| text-embedding-3-large | 1 | ✅ | ✅ |
| text-embedding-3-small | 1 | - | ✅ |
| text-embedding-ada-002 | 2 | ✅ | ✅ |
| whisper | 001 | - | ✅ |

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
Not available

# [Europe](#tab/az-europe)
Not available

# [Asia Pacific](#tab/az-apac)
Not available

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

::: zone-end

::: zone pivot="provisioned"

## Global Provisioned Managed

For **Global deployments**, prompts and responses can be processed in any Azure region where the model is deployed.

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadacentral** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | - | - | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o1 | 2024-12-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **northeurope** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **switzerlandwest** | **uksouth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | - | - | - | - | ✅ | - | - | ✅ | ✅ | - | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-image-2.5-flare | 2026-09-08 | - | - | - | - | - | - | ✅ | - | - | - | - | - |
| o1 | 2024-12-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | - | - | - | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-image-2 | 2026-04-21 | ✅ | - | - | - | - |
| o1 | 2024-12-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** | **uaenorth** |
| --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ |
| gpt-5.2-codex | 2026-01-14 | ✅ | ✅ |
| gpt-5.3-codex | 2026-02-24 | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | - | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ |
| o1 | 2024-12-17 | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ |

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadacentral** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westcentralus** | **westus** | **westus2** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **switzerlandwest** | **uksouth** | **ukwest** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **japanwest** | **koreacentral** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** | **uaenorth** |
| --- | --- | --- | --- |
| DeepSeek-V3.2 | 1 | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ |

---

## Data Zone Provisioned Managed

For **Data Zone** deployments, prompts and responses are processed anywhere within the Microsoft-specified data zone: United States (data processed anywhere within the US) or European Union (data processed within any EU member nation).

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-astra | 2026-09-03 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-sol | 2026-09-22 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o1 | 2024-12-17 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.1-codex | 2025-11-13 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.5 | 2026-04-24 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.6-luna | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-terra | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-6-luna | 2026-09-22 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| gpt-6.1-sol | 2026-09-29 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| o1 | 2024-12-17 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | - | - | ✅ | ✅ | ✅ | - | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | - | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
| **Model** | **Version** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **italynorth** | **polandcentral** | **spaincentral** | **swedencentral** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V3.2 | 1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Llama-3.3-70B-Instruct | 9 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
Not available

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

## Regional Provisioned Managed

For **Standard/Regional** deployments, prompts and responses are processed in the region associated with your deployment.

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadacentral** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | - | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5-mini | 2025-08-07 | - | - | ✅ | - | - | ✅ | - | - | - | ✅ |
| gpt-5.1 | 2025-11-13 | - | - | ✅ | - | ✅ | ✅ | - | - | - | ✅ |
| gpt-5.2 | 2025-12-11 | - | ✅ | ✅ | - | - | - | - | - | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | - | - | - | ✅ | - | - | - | - | - | ✅ |
| gpt-5.4-mini | 2026-03-17 | - | - | - | - | - | - | - | - | - | ✅ |
| gpt-5.5 | 2026-04-24 | - | - | - | - | ✅ | - | - | - | - | - |
| gpt-5.6-luna | 2026-07-09 | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-5.6-sol | 2026-07-09 | - | - | - | - | - | - | - | - | ✅ | - |
| gpt-5.6-terra | 2026-07-09 | - | - | - | - | - | - | - | - | ✅ | - |
| o1 | 2024-12-17 | - | - | - | - | - | - | - | - | - | ✅ |
| o3 | 2025-04-16 | - | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | - | - | ✅ | - | - | ✅ | - | ✅ | - | - |
| o4-mini | 2025-04-16 | - | - | - | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **norwayeast** | **polandcentral** | **spaincentral** | **swedencentral** | **switzerlandnorth** | **switzerlandwest** | **uksouth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | - | ✅ | - | - | - | ✅ | ✅ | - | ✅ | - |
| gpt-4.1-mini | 2025-04-14 | - | - | - | - | - | ✅ | ✅ | - | ✅ | - |
| gpt-4.1-nano | 2025-04-14 | - | - | - | - | - | ✅ | - | - | - | - |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | - | ✅ | - |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | - | ✅ | ✅ | ✅ | ✅ | ✅ | - |
| gpt-4o | 2024-11-20 | - | ✅ | - | ✅ | - | ✅ | ✅ | - | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | - | ✅ | - | ✅ | ✅ | ✅ | - | ✅ | - |
| gpt-5 | 2025-08-07 | - | - | - | - | - | - | - | - | ✅ | - |
| gpt-5-mini | 2025-08-07 | - | - | - | - | - | ✅ | - | - | ✅ | - |
| gpt-5.1 | 2025-11-13 | - | - | - | - | - | ✅ | ✅ | - | ✅ | - |
| gpt-5.2 | 2025-12-11 | - | - | - | - | - | ✅ | - | - | ✅ | - |
| gpt-5.3-codex | 2026-02-24 | - | - | - | - | - | - | - | - | ✅ | - |
| gpt-5.4 | 2026-03-05 | - | ✅ | - | - | - | ✅ | - | - | ✅ | - |
| gpt-5.4-mini | 2026-03-17 | - | - | - | - | - | ✅ | - | - | ✅ | - |
| gpt-5.6-luna | 2026-07-09 | - | - | - | - | - | - | - | - | ✅ | - |
| gpt-5.6-sol | 2026-07-09 | - | - | - | - | - | - | - | - | ✅ | - |
| o1 | 2024-12-17 | - | - | - | - | - | - | - | - | ✅ | - |
| o3 | 2025-04-16 | - | - | - | - | - | - | - | - | - | ✅ |
| o3-mini | 2025-01-31 | - | - | - | - | - | ✅ | ✅ | - | - | - |
| o4-mini | 2025-04-16 | - | - | - | - | - | - | - | - | - | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southeastasia** | **southindia** |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5-mini | 2025-08-07 | ✅ | ✅ | ✅ | - | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | - | - | ✅ |
| gpt-5.2 | 2025-12-11 | ✅ | ✅ | ✅ | - | - |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | - | - |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | ✅ | - | - | - | - |
| o1 | 2024-12-17 | - | ✅ | - | - | - |
| o3 | 2025-04-16 | ✅ | - | - | - | - |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | - | ✅ |
| o4-mini | 2025-04-16 | - | ✅ | - | - | - |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** | **uaenorth** |
| --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | - | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ |
| gpt-4o | 2024-08-06 | - | ✅ |
| gpt-4o | 2024-11-20 | - | ✅ |
| gpt-5-mini | 2025-08-07 | - | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ |
| gpt-5.6-sol | 2026-07-09 | - | ✅ |
| gpt-6-sol | 2026-09-22 | - | ✅ |
| o1 | 2024-12-17 | - | ✅ |
| o3-mini | 2025-01-31 | - | ✅ |
| o4-mini | 2025-04-16 | - | ✅ |

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
Not available

# [Europe](#tab/az-europe)
Not available

# [Asia Pacific](#tab/az-apac)
Not available

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

::: zone-end

::: zone pivot="batch"

## Global Batch

For **Global deployments**, prompts and responses can be processed in any Azure region where the model is deployed.

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **brazilsouth** | **canadaeast** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **norwayeast** | **polandcentral** | **swedencentral** | **switzerlandnorth** | **uksouth** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
| **Model** | **Version** | **australiaeast** | **japaneast** | **koreacentral** | **southindia** |
| --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-05-13 | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ |

# [Middle East &amp; Africa](#tab/az-mea)
| **Model** | **Version** | **southafricanorth** |
| --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ |
| gpt-4o | 2024-05-13 | ✅ |
| gpt-4o | 2024-08-06 | ✅ |
| gpt-4o | 2024-11-20 | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ |
| gpt-5 | 2025-08-07 | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ |
| o3 | 2025-04-16 | ✅ |
| o3-mini | 2025-01-31 | ✅ |
| o4-mini | 2025-04-16 | ✅ |

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
Not available

# [Europe](#tab/az-europe)
Not available

# [Asia Pacific](#tab/az-apac)
Not available

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

## Data Zone Batch

For **Data Zone** deployments, prompts and responses are processed anywhere within the Microsoft-specified data zone: United States (data processed anywhere within the US) or European Union (data processed within any EU member nation).

#### Availability for Azure OpenAI in Foundry Models

# [Americas](#tab/az-americas)
| **Model** | **Version** | **centralus** | **eastus** | **eastus2** | **northcentralus** | **southcentralus** | **westus** | **westus3** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5 | 2025-08-07 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.1 | 2025-11-13 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4 | 2026-03-05 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-5.4-mini | 2026-03-17 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3-mini | 2025-01-31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Europe](#tab/az-europe)
| **Model** | **Version** | **francecentral** | **germanywestcentral** | **polandcentral** | **swedencentral** | **westeurope** |
| --- | --- | --- | --- | --- | --- | --- |
| gpt-4.1 | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-mini | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4.1-nano | 2025-04-14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-08-06 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o | 2024-11-20 | ✅ | ✅ | ✅ | ✅ | ✅ |
| gpt-4o-mini | 2024-07-18 | ✅ | ✅ | ✅ | ✅ | ✅ |
| o3 | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ |
| o4-mini | 2025-04-16 | ✅ | ✅ | ✅ | ✅ | ✅ |

# [Asia Pacific](#tab/az-apac)
Not available

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

#### Availability for other Foundry Models sold by Azure

# [Americas](#tab/az-americas)
Not available

# [Europe](#tab/az-europe)
Not available

# [Asia Pacific](#tab/az-apac)
Not available

# [Middle East &amp; Africa](#tab/az-mea)
Not available

---

::: zone-end