# Manage Grounding With Bing Access - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/manage-grounding-with-bing

Grounding with Bing enables agents to retrieve and incorporate real-time public web data into model-generated responses. It supports summarization, question answering, conversational assistance, and other scenarios by using Grounding with Bing Search or Grounding with Bing Custom Search to fill knowledge gaps.

Grounding is available across features in Foundry Agent Service and Foundry IQ (Azure AI Search). To meet compliance, privacy, or data governance requirements, you might need to disable access to these features.

As an admin, you can manage access to Grounding with Bing in the following ways:

- Disable Grounding with Bing Search tools in Foundry Agent Service.
- Disable web search tool in Foundry Agent Service.
- Disable web knowledge in Foundry IQ.

## Disable Grounding with Bing Search tools

You can disable Grounding with Bing Search, Grounding with Bing Custom Search, or both at the subscription or resource group level. For more information, see [Disable use of Grounding with Bing Search and Grounding with Bing Custom Search](tools/bing-tools.md#disable-use-of-grounding-with-bing-search-and-grounding-with-bing-custom-search).

## Disable web search tool

You can disable the web search tool for all accounts in a subscription. For more information, see [Disable Web Search](tools/web-search.md#disable-web-search).

## Disable web knowledge

You can disable Web Knowledge Source access for all Foundry IQ services in a subscription. For more information, see [Disable use of Web Knowledge Source](https://learn.microsoft.com/en-us/azure/search/agentic-knowledge-source-how-to-web-manage#disable-use-of-web-knowledge-source).

Tip

To reenable access after disabling it, follow the steps in the linked articles to reverse the policy, setting, or feature registration.