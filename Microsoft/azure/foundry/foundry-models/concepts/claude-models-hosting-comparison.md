# Compare hosting options for Claude models in Microsoft Foundry - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison

Microsoft Foundry offers Claude models in two hosting configurations: **Hosted on Azure** and **Hosted on Anthropic infrastructure**. This article outlines how the various aspects are impacted by the hosting option you choose.

For model availability and capabilities, see [Claude models in Microsoft Foundry](claude-models.md). For detailed data handling information, see [Data, privacy, and security for Claude models](../../responsible-ai/claude-models/data-privacy.md).

## At a glance

The following table summarizes the key differences between Azure-hosted and Anthropic-hosted Claude models in Microsoft Foundry.

| Topic | Hosted on Azure | Hosted on Anthropic |
| --- | --- | --- |
| **Seller of record** | Anthropic | Anthropic |
| **Data processor** | Anthropic | Anthropic |
| **SLA** | Anthropic is the operator and provides any SLA. | Anthropic is the operator and provides any SLA. |
| **Data retention** | Governed by [Anthropic's Data Processing Addendum](https://www.anthropic.com/legal/data-processing-addendum) and [Anthropic's Commercial Terms of Service](https://aka.ms/anthropic_tandc) | Governed by [Anthropic's Data Processing Addendum](https://www.anthropic.com/legal/data-processing-addendum) and [Anthropic's Commercial Terms of Service](https://aka.ms/anthropic_tandc) |
| **Data residency** | Data at rest is stored in the selected Azure geography and processing is scoped to applicable "global" or "DataZone" deployment options on Microsoft Foundry. | Data might be processed outside Azure, including outside the selected Azure region. |
| **Data zone availability** | Global Standard and Data Zone Standard (US) | Global Standard only |
| **Quota increase form** | [Foundry quota request](https://aka.ms/oai/stuquotarequest) | [Foundry quota request](https://aka.ms/oai/stuquotarequest) |
| **Compliance** | Refer to [Anthropic Trust Center](https://trust.anthropic.com/) | Refer to [Anthropic Trust Center](https://trust.anthropic.com/) |
| **Support path** | Microsoft Support | Microsoft Support |
| **Purchasing flow** | Azure Marketplace → CCU meter; MACC-eligible | Azure Marketplace → CCU meter; MACC-eligible |

Note

For both hosting options, Anthropic is the seller and operator of Claude models in Microsoft Foundry. Claude models are Non-Microsoft Products under the Product Terms. Your use of Claude models is subject to the terms of use Anthropic provides for Claude models and APIs.

## Model and API differences

The following table summarizes operational differences that affect how you build and run applications on each hosting option.

| Dimension | Hosted on Azure | Hosted on Anthropic |
| --- | --- | --- |
| **Model availability** | Opus 5.5 Fast, Opus 5.5, Opus 5, Opus 4.8, Sonnet 5, Sonnet 5.5, Haiku 5.5, and Haiku 4.5 | Opus 5.5, Opus 5, Opus 4.8, Sonnet 5, Sonnet 5.5, Haiku 5.5, Haiku 4.5, Fable 5, Fable 5.1, Fable 5.2, Fable 5.2 Fast, Mythos 5, Mythos 5.1, Mythos 5.2, Mythos 5.2 Fast, and older versions of Opus, Sonnet, and Haiku |
| **Deployment types** | Global Standard and Data Zone Standard (US) | Global Standard only |
| **Supported APIs** | Messages, Token counting | Messages, Token counting, plus /files and /skills |
| **Additional capabilities** | Core capability set | Core set plus [additional capabilities](https://docs.claude.com/en/docs/build-with-claude/overview) |
| **Content safety** | Anthropic safety systems active | Anthropic safety systems active |

## Data processing and residency

Microsoft Foundry offers two hosting options for deploying your Claude models:

- **Hosted on Azure**
- **Hosted on Anthropic infrastructure**

## Hosted on Azure

If you choose the **Hosted on Azure** deployment option, your prompts and outputs are processed on Azure infrastructure, including request ingress, API services, and GPU inference. Your prompts and outputs never leave Azure.

## Hosted on Anthropic Infrastructure

If you choose the **Hosted on Anthropic Infrastructure** deployment option, your prompts and outputs are processed on Anthropic hosted infrastructure. Data might be processed outside of Azure including outside of your selected Azure geography.

## Both Hosting Options

For both hosting options, Anthropic is the seller and operator of Claude models in Microsoft Foundry and acts as an independent data processor for prompts and outputs associated with Claude models. Anthropic's terms of use govern your use of the Claude models. To learn more about the terms that govern data processing for Anthropic models in Foundry, see [Anthropic's Data processing Addendum](https://www.anthropic.com/legal/data-processing-addendum) and [Anthropic's Commercial Terms of Service](https://aka.ms/anthropic_tandc).

Microsoft continues to provide Microsoft Foundry experience, Azure infrastructure, and billing services for this deployment option. Microsoft also collects billing, usage, customer contact, and transaction information for Marketplace operations. Microsoft might share such customer contact information, transaction details, and usage information with Anthropic so that Anthropic can operate, support, and communicate with customers about the model. Microsoft processes data for these services under the Microsoft Products and Services Data Protection Addendum and applicable Marketplace terms.

## Support path

For both hosting options, contact **Microsoft Support** for all support questions, including:

- Deployment issues in the Microsoft Foundry portal
- Billing questions and disputes
- Azure Marketplace subscription issues
- API connectivity issues

## Purchasing, billing, and quotas

### Purchasing flow

Both hosting options use the same Azure Marketplace purchasing flow:

1. Subscribe to the **Claude Platform on Foundry** offer through [Azure Marketplace](https://marketplace.microsoft.com/) or the Microsoft Foundry portal model catalog.
2. Accept the offer on your Azure billing account.
3. Deploy a Claude model from the Foundry catalog. If the model is available in both versions, you land on the Azure-hosted version by default.
4. Usage is metered and billed in Claude Consumption Units (CCU).

For step-by-step instructions, see [Deploy and use Claude models in Microsoft Foundry](../how-to/use-foundry-models-claude.md).

### Billing

Both hosting options use **Claude Consumption Units (CCU)** for billing, with the following characteristics:

- **Microsoft bills** you on your Azure invoice
- **MACC-eligible** — CCU spend decrements your Microsoft Azure Consumption Commitment
- **Hourly metering**, invoiced monthly in arrears
- **Pay-as-you-go** — no prepaid CCU credits

For a full explanation of CCU billing, see [Claude Consumption Units (CCU) billing in Microsoft Foundry](claude-models-billing.md).

### Subscription type restrictions

The following subscription types aren't supported for Claude models:

- Free trial subscriptions
- Student subscriptions
- Credit-based subscriptions
- Enterprise accounts in South Korea
- Cloud Solution Provider (CSP) subscriptions

### Quota increase

To request a quota increase beyond your default rate limits, submit the [quota increase request form](https://aka.ms/oai/stuquotarequest).

For current default rate limits by subscription type, see [Claude model quotas and rate limits](claude-models-quotas-limits.md).

## Choose the right option for your workload

**Choose Hosted on Azure if:**

- You need data residency within a specific Azure geography
- You need Data Zone Standard (US) deployment

**Choose Hosted on Anthropic if:**

- You need access to API features that aren't yet available in the hosted on Azure version