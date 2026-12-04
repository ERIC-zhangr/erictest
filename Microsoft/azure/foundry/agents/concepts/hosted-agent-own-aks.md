# Hosted agent on your own AKS cluster (preview) - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agent-own-aks

Important

Hosted agent on your own AKS cluster is currently in preview. See the [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/) for legal terms that apply to Azure features that are in beta, preview, or otherwise not yet released into general availability.

Hosted agent on your own AKS cluster, also known as bring your own AKS, lets you run Microsoft Foundry hosted agents on a customer-managed Azure Kubernetes Service (AKS) cluster while keeping Foundry Agent Service as the agent management and invocation plane.

## Why host agents on your own AKS cluster?

- Run hosted-agent workloads inside your existing Kubernetes governance boundary.
- Use customer-managed networking, identities, storage, and Azure Container Registry.
- Apply existing AKS capacity, policy, monitoring, and operational practices.
- Keep agent deployment, invocation, and platform component management in Foundry.

## Supported scenarios

- Deploy container-based Foundry hosted agents to a qualified AKS cluster.
- Use an existing AKS cluster or create a test cluster for evaluation.
- Connect agents to private HTTPS tools and Azure services through customer-managed networking.
- Scale the dedicated agent node pool for the expected workload.

## Co-owned operating model

| Microsoft manages | You manage |
| --- | --- |
| Foundry Agent Service and service APIs | AKS cluster, node pools, versions, and node images |
| Deployment and updates of Foundry-managed components | Virtual networks, DNS, routes, firewalls, and private endpoints |
| Agent orchestration and authenticated invocation routing | Managed identities, role assignments, storage, and Azure Container Registry |
| Foundry service health | Agent code, container images, cluster capacity, and customer monitoring |

## What's different when hosted agents run on your own AKS cluster

Some hosted agent features work differently, or aren't available, when your agents run on your own AKS cluster in this preview. Review these differences in [Feature availability and limitations](hosted-agent-own-aks-feature-availability.md) before you choose where to run an agent.