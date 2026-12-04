# Feature availability and limitations (preview) - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agent-own-aks-feature-availability

Important

Hosted agent on your own AKS cluster is currently in preview. See the [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/) for legal terms that apply to Azure features that are in beta, preview, or otherwise not yet released into general availability.

Microsoft Foundry now supports different hosting options for your agents: fully managed hosting and bring-your-own Azure Kubernetes Service (BYO-AKS). The hosting option you choose when you create a Foundry resource determines where your hosted-agent compute runs. With fully managed hosting, Microsoft manages the hosting infrastructure. With BYO-AKS, agents run on an AKS cluster that you own.

Consistent agent management experience with feature parity is the product goal across these hosting options. The BYO-AKS preview supports the established hosted-agent scenarios except for the differences listed in this article. Some differences reflect architectural choices that preserve the BYO-AKS zero-trust model; others are gaps in the preview scope.

This comparison covers fully managed hosted-agent features released on or before the preview date, December 4, 2026. Each feature's BYO-AKS status is Available or Not supported. Features released after that date default to Not verified until their BYO-AKS compatibility is assessed. This article is updated as features are verified and availability changes to reflect the latest parity status.

## What is available

The following table summarizes the available scenarios. It includes both hosted-agent workflows and the Foundry capabilities used around them. Availability applies to established capabilities, subject to the feature-specific statuses and differences below.

| Scenario group | Description |
| --- | --- |
| Agent development and model integration | Bring your own agent code or framework, configure runtime environment variables, and connect your agent to model deployments. |
| Deployment and release management | Deploy container images, create and manage agent versions, and promote agent releases. Source-code deployment is an exception listed below. |
| Invocation, testing, and debugging | Invoke agents through their configured protocols, run and test agent code locally, and diagnose deployment or runtime failures. |
| Tools, knowledge, and application memory | Connect agents to tools through a Foundry toolbox, use knowledge retrieval, and integrate persistent agent memory. Application memory is distinct from the startup memory snapshots listed below. |
| Sessions and persisted state | Manage sessions, exchange files with a session, and preserve supported session state across idle periods. Snapshot storage differs by hosting option. |
| Identity, access, and publishing | Use Entra agent identity for supported resource access, enable or disable agent identity through Agent 365 governance, and publish to Teams or Microsoft 365 Copilot. |
| Observability, evaluation, and optimization | Use your favored observability tool on demand with built-in application insight support. View Agent 365 traces, basic invocation traces, and run and token metrics in Agent Monitor. Run evaluations, use Optimize to evaluate a baseline and draft a candidate. |
| Security and governance | Apply supported content-safety and network controls, and configure data protection for the resources your agent uses. Egress-policy scope and encryption coverage differ as described below. |
| Infrastructure and delivery automation | Use infrastructure as code (terraform, bicep, ARM template) and continuous integration and delivery to manage infrastructure and agent releases. |
| Long-running agent workflows | Run background work and manage in-progress execution. |
| Voice agents | Run voice-enabled hosted agents with `voiceLiveCompatible` enabled. |
| Autopilot agents | Publish Autopilot agents to Microsoft 365 Copilot and Teams, then hire and run the published agent. |
| Routines | Create and test recurring routines. |

## Differences and limitations

The tables below list only the features that BYO-AKS doesn't support or that work differently from fully managed hosting. All scenarios described in What is available work the same way with either hosting option.

### Not supported

These features are unavailable in the BYO-AKS preview or excluded by design.

| Feature | BYO-AKS hosted agents | Fully managed hosted agents |
| --- | --- | --- |
| Deployment from source code | Not supported by design. Deploy your agent as a container image; source-code deployment isn't a BYO-AKS product goal. | Deploy Python or .NET source code without building or pushing a container image. See [Deploy a hosted agent from source code](../how-to/deploy-hosted-agent-code.md). |
| Startup memory snapshots | Not supported in preview. | Capture initialized application state to reduce repeated startup work. See [Enable memory snapshots for hosted agents](../how-to/use-hosted-agent-memory-snapshots.md). |

### Supported with differences

These features are available in the BYO-AKS preview, but their implementation or scope differs from fully managed hosting.

| Feature | BYO-AKS hosted agents | Fully managed hosted agents |
| --- | --- | --- |
| Network egress policy | Available in same scope except: [Inject secret-backed headers](../how-to/configure-hosted-agent-secret-references.md). | Network egress controls are generally available, except for Transform rules, secret-backed header values (`secretRef`), and Azure Policy governance for egress guardrails, which remain in preview. See [Add hosted-agent guardrails: network egress controls](../how-to/add-hosted-agent-guardrails.md). |
| Third-party container registries | Available through the Kubernetes credential-provider mechanism for registry authentication.Supported registries: JFrog and Harbor.Setup steps:1. Deploy the corresponding credential provider on your AKS clusters.2. Deploy agents with the image URL through Foundry using AZD, the API, or the SDK. | Azure Container Registry workflows use configured registry access and image-pull permissions. See [Bring your own registry for hosted agents - Microsoft Foundry | Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/private-registry-connections?tabs=jfrog,connection-azd,without-vnet,deployment-azd). |
| Session snapshot storage | Available through a storage account that you own, and it can be either your specified existing account or auto created during Foundry account creation per your need. See more in the [prerequisites article](../how-to/hosted-agent-own-aks-prerequisites.md).The storage account is owned by you, while the content is managed by Microsoft. It's subject to deletion or format changes without notice, consistent with the hosted-agent design today. | Ordinary volume-backed sessions persist their filesystem in platform-managed storage. See [Manage hosted-agent sessions](../how-to/manage-hosted-sessions.md). |
| Customer-managed keys (CMKs) | Available for session snapshots as well when you configure CMK encryption on your storage account. This adds coverage for snapshot storage besides today's coverage supported by hosted agent. | CMK coverage depends on the capability and storage configuration. See [CMK coverage by Foundry capability](../../concepts/customer-managed-keys.md). |
| Concurrent sessions and private-IP consumption | Available, with concurrency determined by your AKS node-pool capacity rather than a general fixed session limit. Sessions don't consume your private IP addresses individually unless you choose an AKS flat networking model. | Hosted-agent sessions consume shared private IPs. See [Subnet sizing and concurrent sessions](agents-networking-deep-dive.md). |
| Cost controls | Available, except for per-agent cost tracking and budgets. | Track spending or token usage as requests run. Set budgets for projects, model deployments, agents, or hosted agent sessions, and configure thresholds to send alerts or block new requests. See [Cost controls overview (preview)](../../concepts/cost-controls.md). |