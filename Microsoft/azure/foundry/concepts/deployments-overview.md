# Deployment overview for Microsoft Foundry Models - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/concepts/deployments-overview

Microsoft Foundry Models is the hub for discovering and deploying a wide range of AI models for generative AI applications. To make a model available for inference requests, you deploy it. Foundry offers multiple deployment options depending on the model type and your infrastructure needs.

Tip

You don't always need to create a deployment. With [instant access (preview)](instant-models.md), you call supported models by name and start running inference immediately — no deployment required.

## Deployment options

Foundry provides these deployment options:

- **Serverless API** — For Foundry Models, including [Foundry Models sold by Azure](../foundry-models/concepts/models-sold-directly-by-azure.md) and [select Models from partners and community](../foundry-models/concepts/models-from-partners.md). This option is the preferred and most capable deployment path. It includes the standard, provisioned throughput, batch, and developer deployment types.
- **Managed compute** — For open-source, partner, and custom models that run on dedicated GPU capacity that Foundry manages for you.
- **Foundry Local on Azure Local (preview)** — For eligible models that run on Azure Arc-enabled Kubernetes clusters that you own and operate on connected [Azure Local](https://learn.microsoft.com/en-us/azure/azure-local) infrastructure. For details, see [Foundry Local on Azure Local model deployment from Microsoft Foundry](../../azure-sovereign-clouds/private/foundry-local/concept-model-foundry-portal-deployment.md).

Foundry surfaces the appropriate deployment options based on the model you choose.

If you only need to try a supported model, you can skip deployment entirely and use [instant access (preview)](instant-models.md), which calls models by name without creating a Serverless API or managed compute deployment.

[![Diagram that shows choosing between instant access, Serverless API deployment types by launch order, managed compute with dedicated accelerators, and Foundry Local on customer-owned Azure Arc-enabled clusters.](https://learn.microsoft.com/en-us/azure/foundry/concepts/media/deployments-overview/deployment-options-hierarchy.png)](https://learn.microsoft.com/en-us/azure/foundry/concepts/media/deployments-overview/deployment-options-hierarchy.png#lightbox)

For a full capability comparison, see Deployment option comparison.

## Serverless API

Serverless API is **the preferred deployment option** in Foundry. It supports the widest range of capabilities and deployment types.

### Which models use serverless API deployments?

All Foundry Models, including [Foundry Models sold by Azure](../foundry-models/concepts/models-sold-directly-by-azure.md) and [select Models from partners and community](../foundry-models/concepts/models-from-partners.md), use serverless API deployments. Foundry Models sold by Azure include all Azure OpenAI models and selected models from top providers that are billed through your Azure subscription, covered by Azure service-level agreements, and supported by Microsoft. Models from partners and community that use serverless API deployments include Anthropic models and specific models from partners like Mistral, Cohere, and Meta.

### Serverless API capabilities

Serverless API deployments support:

- **Multiple deployment types (or deployment SKUs)** — Global Standard, Data Zone Standard, Standard (single region), provisioned, batch, and more. Each type controls where data is processed and how you pay. For details, see [Deployment types for Microsoft Foundry Models](../foundry-models/concepts/deployment-types.md).
- **Data processing flexibility** — Choose regional, data zone (US, EU, or APAC), or global processing based on your compliance requirements.
- **Content filtering** — Built-in Azure AI Content Safety filters with customizable configurations.
- **Keyless authentication** — Microsoft Entra ID (recommended) and key-based authentication.
- **Private networking** — Virtual network integration for secure access.
- **Provisioned throughput** — Reserve capacity with provisioned throughput units (PTUs) for predictable, low-latency performance. For details, see [Provisioned throughput](../openai/concepts/provisioned-throughput.md).

### Resource requirements

Serverless API deployments are available in:

- **Foundry resources** — The primary resource type for new Foundry projects. No AI Hub required.
- **Azure OpenAI resources** — If you use Azure OpenAI resources, the model catalog shows only Azure OpenAI models for deployment. Upgrade to a Foundry resource for access to the full set of Foundry Models.

To get started with serverless API deployment, see [Deploy Microsoft Foundry Models in the Foundry portal](../foundry-models/how-to/deploy-foundry-models.md) or [Deploy models using Azure CLI and Bicep](../foundry-models/how-to/create-model-deployments.md).

## Managed compute deployment

Managed compute in Foundry is a managed GPU platform-as-a-service (PaaS) that hosts open-source and custom-weight models on dedicated GPU capacity. You access managed compute deployments through the same Foundry project endpoint as other deployment types, with no virtual machines, clusters, or serving runtimes to own. Foundry sizes the deployment, provisions the accelerators, and keeps the runtime patched.

Important

Managed compute supports open-source, partner, industry, and custom models. Managed compute deployments are served on the **unified Foundry project endpoint**, using the same authentication, networking, and SDK surface.

### Which models use managed compute?

You can deploy models from the Hugging Face Collection by using managed compute. Examples include:

- Qwen models
- NVIDIA Nemotron models
- Selected Meta models
- Selected Mistral models

Microsoft Foundry's catalog includes a large and growing selection of open-source and partner models. For the current catalog, see the [model catalog](https://ai.azure.com/explore/models).

### Managed compute capabilities

Managed compute supports:

- **Unified Foundry endpoint and authentication** — Use the same project endpoint, API keys, Microsoft Entra ID, and private networking as pay-per-token and provisioned throughput deployments. Inference routes use `<endpoint>/managed-deployments/<deployment-name>/`. Chat-completions-compatible runtimes also work on the standard `/openai/v1/` route with the OpenAI SDK.
- **Model-instance sizing** — Deployments are sized in model-centric terms. You don't need to pick virtual machine SKUs, because Foundry chooses GPUs per instance based on model size, architecture, context length, and whether the workload is optimized for latency or throughput.
- **Optimized inference runtimes** — Microsoft-curated vLLM, SGLang, and NVIDIA NIM containers with continuous batching and tensor parallelism.
- **Accelerator families** — A100 (80 GB), H100 (80 GB), and MI300X (192 GB).
- **Microsoft-managed runtimes** — Microsoft owns serving runtimes, base container images, and security patches. Updates are applied to live deployments automatically.
- **Observability metrics** — Each deployment emits API call count by status code and response-time percentiles. Chat-completion models also emit input and output token counts, time-to-first-token (TTFT) percentiles, and total response-time percentiles, grouped by time.

### Billing and quota

Managed compute billing is hourly per accelerator SKU, with throughput per GPU as the underlying billing unit.

Quota is granted per accelerator SKU per region through the **Foundry quota process** and is **separate from Azure VM quota**. Azure virtual machines are an infrastructure-as-a-service (IaaS) offering with regional SKUs; managed compute is a PaaS offering that leads with Global and Data Zone processing. Existing Azure VM quota can't be applied to a managed compute deployment.

Managed compute is currently available for global deployment. For rate estimates, see the [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).

### Get started

To get started with managed compute deployment, see [Deploy open-source models with managed compute](../how-to/deploy-models-managed.md).

## Foundry Local on Azure Local deployment (preview)

Foundry Local on Azure Local (preview) deploys eligible models to Azure Arc-enabled Kubernetes clusters that you own and operate on connected [Azure Local](https://learn.microsoft.com/en-us/azure/azure-local) infrastructure. Unlike managed compute, where Microsoft owns the GPU capacity, you own and operate the underlying infrastructure while you discover, deploy, and manage models through the Foundry portal.

You discover eligible models through the **Foundry Local** collection in the model catalog, then deploy them to your clusters by choosing **Deploy** &gt; **Deploy to Azure Local**. This option requires a connected Azure Local environment. Installation, cluster, hardware, and extension prerequisites are documented in the [Azure Local documentation](https://learn.microsoft.com/en-us/azure/azure-local).

Foundry Local on Azure Local is distinct from the **Foundry local on devices** catalog filter. Foundry local on devices surfaces models for local, SDK-based deployment on individual devices rather than portal deployment to a cluster.

### Billing and costs

Foundry Local on Azure Local runs on infrastructure that you own and operate. Applicable charges for Azure Local and related Azure services, such as compute, storage, networking, Azure Arc, or Kubernetes cluster infrastructure, are billed through your Azure subscription according to the pricing for those services. The exact meters and charges depend on the infrastructure and services enabled in your environment. Review [Azure Local pricing](https://learn.microsoft.com/en-us/azure/azure-local/overview) and use [Azure Cost Management](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/quick-acm-cost-analysis) to review charges for your subscription.

### Get started with Foundry Local on Azure Local

To get started, see [Foundry Local on Azure Local model deployment from Microsoft Foundry](../../azure-sovereign-clouds/private/foundry-local/concept-model-foundry-portal-deployment.md) and [Deploy a model to Foundry Local on Azure Local from Microsoft Foundry](../../azure-sovereign-clouds/private/foundry-local/how-to-deploy-model-foundry-portal.md).

## Deployment option comparison

Use Serverless API whenever possible. The following table compares capabilities across the three deployment options:

Note

Instant access (preview) isn't a deployment option in this comparison. It calls supported models by name without creating a Serverless API or managed compute deployment.

| Capability | Serverless API | Managed compute | Foundry Local on Azure Local |
| --- | --- | --- | --- |
| Which models can be deployed? | All Foundry Models, including [Foundry Models sold by Azure](../foundry-models/concepts/models-sold-directly-by-azure.md) and [select Models from partners and community](../foundry-models/concepts/models-from-partners.md) | Open-source and partner models from the model catalog, NVIDIA NIM, and industry models | Eligible models from the **Foundry Local** collection |
| Where models run | Microsoft-hosted endpoints | Microsoft-managed GPU capacity | Your connected Azure Local clusters |
| Infrastructure owner | Microsoft | Microsoft | You (customer-owned) |
| Deployment resource | Foundry resource | Foundry project | Foundry project |
| Requires AI Hub | No | No | No |
| Requires a connected environment | Yes | Yes | Yes (connected Azure Local) |
| Data processing options | Regional, data zone, global | Global, Data Zone (US/EU) | Your Azure Local environment |
| Private networking | Yes | Yes | Determined by your Azure Local environment |
| Content filtering | Built-in and customizable | Not available | Guardrails setting available at deployment |
| Keyless authentication | Yes (Microsoft Entra ID and key-based) | Yes (Microsoft Entra ID and key-based) | See [Azure Local documentation](https://learn.microsoft.com/en-us/azure/azure-local) |
| Billing | Token usage or [provisioned throughput units](../openai/concepts/provisioned-throughput.md) | Hourly per accelerator SKU | Azure Local and related Azure infrastructure charges apply; see [Azure Local pricing](https://learn.microsoft.com/en-us/azure/azure-local/overview) |

Tip

For detailed pricing information, see [Plan and manage costs for Microsoft Foundry](manage-costs.md).