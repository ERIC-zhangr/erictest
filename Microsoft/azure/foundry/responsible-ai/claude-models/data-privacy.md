# Data, privacy, and security for use of Anthropic Claude models in Microsoft Foundry - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/claude-models/data-privacy

This article explains how data is processed when you use Claude models in Microsoft Foundry. Claude models in Microsoft Foundry are third-party Marketplace offerings from Anthropic. Data handling depends on the hosting option you select when deploying the Claude model.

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

## Where can I learn about harmful content screening?

Claude models in Microsoft Foundry use Anthropic safety systems and safeguards, supported by Microsoft. To learn more about harmful content screening, safety review, and Anthropic-specific processing, see Anthropic’s documentation and the Anthropic terms presented during deployment.