# Limited access to Azure OpenAI in Microsoft Foundry Models - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/limited-access

Important

Non-English translations are provided for convenience only. Please consult the [`EN-US` version of this document](https://learn.microsoft.com/en-us/azure/ai-foundry/responsible-ai/openai/customer-copyright-commitment) for the definitive version.

As part of Microsoft's commitment to responsible AI, we have designed and operate Foundry Models sold by Azure (as defined in the [Product Terms](https://www.microsoft.com/licensing/terms/welcome/welcomepage)) with the intention of respecting the rights of individuals and society and fostering transparent human-computer interaction. For this reason, certain Models sold by Azure (or versions of them) are designated as Limited Access Services, and access and use are subject to eligibility criteria determined by Microsoft. Unless otherwise indicated in the service, all Azure customers are eligible for access to Models sold by Azure, and all uses consistent with the Product Terms and Code of Conduct are permitted, so customers are not required to submit a registration form unless they are: (a) accessing a model sold by Azure designated as a Limited Access Service, or (b) requesting approval to modify Guardrails (previously content filters) and/or abuse monitoring for a model sold by Azure.

Models sold by Azure are made available to customers under the terms governing their subscription to Microsoft Azure Services, including [Product Terms](https://www.microsoft.com/licensing/terms/welcome/welcomepage) such as the Universal License Terms applicable to Microsoft Generative AI Services and the product offering terms for Models sold by Azure. Please review these terms carefully as they contain important conditions and obligations governing your use.

Azure OpenAI Service is made available to customers under the terms governing their subscription to Microsoft Azure Services, including such as the Universal License Terms applicable to Microsoft Generative AI Services and the product offering terms for Azure OpenAI. Please review these terms carefully as they contain important conditions and obligations governing your use of Azure OpenAI Service.

## Registration for modified Guardrails and/or abuse monitoring

All customers have the ability to configure severity thresholds on Guardrails (previously content filters), however, the modified Guardrails approval process is required to turn the Guardrails partially or fully off. Customers who wish to modify Guardrails and/or modify abuse monitoring are subject to additional eligibility criteria and requirements. At this time, modified Guardrails (previously content filters) and/or modified abuse monitoring for Models sold by Azure are available only to customers and partners managed by a Microsoft account team or under an eligible program, and are subject to additional requirements. Customers meeting these requirements can request approval for modified Guardrails and/or modified abuse monitoring using the following forms:

- [Modified Guardrails (previously content filters)](https://customervoice.microsoft.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbR7en2Ais5pxKtso_Pz4b1_xUMlBQNkZMR0lFRldORTdVQzQ0TEI5Q1ExOSQlQCN0PWcu)
- [Modified abuse monitoring](https://customervoice.microsoft.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbR7en2Ais5pxKtso_Pz4b1_xUOE9MUTFMUlpBNk5IQlZWWkcyUEpWWEhGOCQlQCN0PWcu)

### What’s changing with Modified Abuse Monitoring

Modified Abuse Monitoring will continue to apply to models made available before November 1, 2026 for customers with an existing approval, with no change to the functionality provided under that approval.

For models made available on or after November 1, 2026, Modified Abuse Monitoring will no longer be available, beginning on a future date to be announced. From that date, these models will be subject to Microsoft’s updated approach to data retention, access, and safety monitoring, including for customers with an existing Modified Abuse Monitoring approval. Customers will receive at least 30 days’ notice before Modified Abuse Monitoring becomes unavailable for a given model.

## Important links

- [Register to modify Guardrails (previously content filters)](https://customervoice.microsoft.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbR7en2Ais5pxKtso_Pz4b1_xUMlBQNkZMR0lFRldORTdVQzQ0TEI5Q1ExOSQlQCN0PWcu) (if needed)
- [Register to modify abuse monitoring](https://customervoice.microsoft.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbR7en2Ais5pxKtso_Pz4b1_xUOE9MUTFMUlpBNk5IQlZWWkcyUEpWWEhGOCQlQCN0PWcu) (if needed)

Some advanced Models sold by Azure may have more stringent criteria for turning off abuse monitoring.

## Help and support

Frequently asked questions about Limited Access can be found on the [Foundry Tools Limited Access](../../../ai-services/cognitive-services-limited-access.md) page. If you need help with Azure OpenAI, see the [Foundry Tools support options](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-support-options) page. Report abuse of Azure OpenAI [here](https://aka.ms/reportabuse).