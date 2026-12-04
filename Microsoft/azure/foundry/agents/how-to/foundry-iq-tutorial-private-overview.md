# Tutorial: Deploy Private Agentic Retrieval - Foundry IQ (Azure AI Search) | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-tutorial-private-overview

Important

Features or capabilities marked (preview) in this article are in Public Preview and are subject to the [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/). For preview terms specific to Foundry IQ (Azure AI Search), see [Preview functionality](https://learn.microsoft.com/en-us/azure/search/search-feature-terms#preview-functionality).

This three-part tutorial series describes how to deploy an end-to-end private agentic retrieval architecture for Foundry IQ by using Microsoft Foundry and Foundry IQ (Azure AI Search). It explains how inbound connectivity, outbound dependencies, and retrieval runtime fit together across the deployment.

In this tutorial, you:

- Establish inbound private connectivity between Foundry and Foundry IQ.
- Configure outbound private dependencies from Foundry IQ.
- Validate end-to-end retrieval with a knowledge source, knowledge base, project connection, and agent.

## What is private agentic retrieval?

Private agentic retrieval is a pattern where an agent retrieves knowledge over private network paths instead of public endpoints. In this tutorial, the agent-to-Search path and the Search-to-Storage path stay on private endpoints, shared private links, and private DNS zones. The Search-to-Foundry embedding dependency is also configured for private outbound access, but the ingestion-time embedding call currently still relies on the Foundry trusted-service bypass.

Tip

This tutorial is the private network version of [Tutorial: Build an end-to-end agentic retrieval solution using Foundry IQ](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-create-pipeline). Both tutorials use managed identities and role-based access, but this version emphasizes private connectivity and adds inbound and outbound validation at each step.

## Services in this tutorial

This topology requires a Search configuration that supports outbound shared private links. It doesn't apply to S3 HD or Serverless indexers. Review [network boundaries and supported dependencies](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-network-security) before adapting it to other sources or providers. The documented trusted-service bypass remains a separate access mechanism, not proof of a private model route.

The deployment provisions the following services. You interact with each service differently throughout this tutorial.

| Service | Role |
| --- | --- |
| Foundry (resource and project) | Orchestrates the agent runtime and hosts the project connection, the agent, and a GPT-5 family model that powers the agent. In part three, you also deploy the `text-embedding-3-large` embedding model that Foundry IQ uses to vectorize content. |
| Foundry IQ | Ingests and vectorizes your private blob content into a knowledge source, and then serves agentic retrieval through a knowledge base and its MCP endpoint. Makes a private outbound call to Azure Blob Storage for content access. For the Foundry embedding dependency, this tutorial uses the `openai_account` shared private link for the target resource, and the ingestion-time embedding call currently also relies on the trusted-service bypass. |
| Azure Blob Storage | Stores the source documents that the knowledge source ingests and indexes for agentic retrieval. |
| Azure Cosmos DB | Stores agent state for the standard agent setup, including messages, conversation history, and agent metadata. The deployment provisions it automatically, and you don't configure or use it directly. |

## Parts in this tutorial

The following table shows what you accomplish in each part, the components involved, and how to confirm success before moving to the next part.

| Part | Outcome | Components | Success criteria |
| --- | --- | --- | --- |
| 1 - Inbound | A private request path from Foundry to Foundry IQ. | - Virtual network and subnets<br>- Private endpoints<br>- Private DNS zones<br>- Foundry and Foundry IQ private access settings | From your in-VNet client, the Foundry and Foundry IQ endpoints resolve to private IP addresses and accept connections on TCP 443. |
| 2 - Outbound | Private dependency paths from Foundry IQ to Azure Blob Storage and Foundry. | - Shared private links<br>- Target-side approvals<br>- Managed identities<br>- Dependency RBAC for Azure Blob Storage and Foundry | The Azure Blob Storage and Foundry shared private links report an `Approved` state, and the Foundry IQ managed identity holds its assigned blob and model roles. |
| 3 - Retrieval validation | An agent that returns grounded answers over the private retrieval path. | - Knowledge source<br>- Knowledge base<br>- Project connection<br>- Agent configuration | The validation prompt returns an answer grounded in your blob content, with citations to the source documents. |