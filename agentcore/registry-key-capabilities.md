

# Key capabilities

**Migration Now Open**  
 AWS Agent Registry has launched under the new `agent-registry` namespace. Support for the public preview `bedrock-agentcore` namespace will be discontinued on October 30, 2026. For migration instructions, see [Comprehensive registry migration guide](registry-faq.md).

## Flexible resource types
<a name="registry-flexible-resource-types"></a>

Add records of any type with a flexible structure and custom metadata. AWS Agent Registry directly supports MCP servers, agents, and skills. For MCP Server and Agent records, AWS Agent Registry validates your definitions against the MCP and A2A protocol schemas respectively, ensuring correctness before records are published. A skill record can carry a full skill package: SKILL.md together with the scripts, references, and other files that the skill uses. You upload the package or synchronize it from Amazon S3 or GitHub, the registry validates it against the Agent Skills specification, and consumers download the approved package. For more information, see [Publish skill packages](registry-skill-packages.md). You can also register any kind of custom resource — such as agents conforming to protocols other than A2A, APIs, Lambda functions, knowledge bases, or databases — by defining your own metadata schema. This means AWS Agent Registry can serve as a unified catalog for all discoverable resources in your organization, regardless of the underlying technology.

## Hybrid, semantic, and keyword search
<a name="registry-hybrid-search"></a>

By default, AWS Agent Registry combines semantic search with keyword matching to deliver relevant results for any type of query. When you search using natural language — such as "find a tool that can book flights" — semantic search understands the intent and finds conceptually relevant records, even if those exact words don’t appear in the record metadata. When you search using exact terms — such as "weather-api-v2" — keyword search matches the precise text. In this hybrid search, both search modalities run simultaneously on every query, with results ranked by a weighted combination of relevance scores. You can also choose semantic or keyword search alone for a query, and page through the results. You can further narrow results using metadata filters on fields such as record name, record types, and version. For more information, see [Choose a search type](registry-search-records.md#registry-search-types).

## Governance and curation
<a name="registry-governance-curation"></a>

 AWS Agent Registry gives administrators control over what builders in their organization can discover and use. Administrators can ensure that only records meeting internally defined criteria for security, metadata richness, compliance, safety, and any other organizational standards are approved and made visible in search results. When a curator needs to remove a resource from discovery — whether due to a newly discovered issue, a deprecation, or a policy change — they can deprecate existing approved records, ensuring those resources can no longer be found by builders. For development environments where manual review isn’t needed, administrators can enable auto-approval so that submitted records become discoverable immediately.

**Important**  
Auto-approved records skip human review and become discoverable as soon as they’re submitted. If you enable auto-approval, use compensating controls such as the following:  
Restrict who has permission to submit records, for example by limiting access to the `SubmitRegistryRecordForApproval` action.
Use [Amazon EventBridge events](registry-eventbridge.md) to trigger automated checks on submitted records, and deprecate records that fail them.
Validate record metadata on the consumer side. For more information, see [Validate record metadata before you act on it](registry-data-protection.md#registry-consumer-validation).

## Quarantine workloads
<a name="registry-quarantine-agents"></a>

When an auto-detected agent misbehaves, administrators can quarantine it from its registry record. AgentCore Runtime denies new invocations and stops live sessions, even when the agent runtime is in another account. The quarantine stays in place until someone with permission unquarantines the record. For more information, see [Quarantining workloads](registry-quarantining-records.md).

## Amazon EventBridge notifications
<a name="registry-eventbridge-notifications"></a>

 AWS Agent Registry sends events to Amazon EventBridge when a record is submitted for approval. You can use these events to trigger automated review workflows, send alerts to curators via email or messaging, or integrate with ticketing systems and approval pipelines. Events are delivered to the default Amazon EventBridge bus in your account and Region, and can be routed to any Amazon EventBridge-supported target including AWS Lambda, Amazon Simple Notification Service, Amazon Simple Queue Service, and AWS Step Functions.

## Integrate with existing approval workflows
<a name="registry-integrate-approval-workflows"></a>

Many organizations already have established mechanisms for reviewing and approving resources — processes that include security reviews, compliance checks, safety assessments, and other evaluations. AWS Agent Registry can be integrated with these existing workflows through Amazon EventBridge and the UpdateRegistryRecordStatus API. When a publisher submits a record for approval, AWS Agent Registry sends an Amazon EventBridge notification that can trigger your existing review pipeline. Once your pipeline completes its checks, it calls the UpdateRegistryRecordStatus API to approve or reject the record. By integrating AWS Agent Registry with your existing review pipeline, you can curate the registry directly from your existing approval process without changing how your organization reviews resources.

## Discovering Resources using the Registry’s MCP Server
<a name="registry-mcp-endpoint"></a>

Each registry exposes an MCP-compatible endpoint that MCP clients can connect to directly using the Model Context Protocol. This allows agents and tools built on MCP to discover and interact with registered resources using standard MCP protocol communication — without needing to use the AWS SDK or integrate with AWS-specific APIs. Any valid MCP-compatible client can connect to the registry’s MCP endpoint and search for available resources in the registry. This enables developers using AI IDEs to easily discover existing agents and tools in the organization and leverage them as they build new agentic workflows.

## Flexible Authorization
<a name="registry-flexible-authorization"></a>

 AWS Agent Registry supports two authorization methods for the search and MCP invoke operations, so you can choose the approach that fits your organization:
+  ** AWS IAM** — Use your existing IAM credentials for authorization. This is the simplest option for teams already working within AWS, requiring no additional configuration.
+  **JSON Web Tokens (JWT)** — Integrate the registry with your organization’s existing identity provider — such as Amazon Cognito, Okta, Microsoft Azure AD, or any OAuth 2.0-compatible provider. Your developers and agents can search the registry and invoke the MCP endpoint using their existing corporate credentials, without needing individual IAM access.

Control plane operations (creating, updating, and managing registries and records) always use IAM authorization regardless of the registry’s search authorization setting.

## Entitlement-based discovery (Preview)
<a name="registry-capability-record-visibility"></a>

Different teams often need to see different tools from the same registry. With entitlement-based discovery, you add an optional record visibility configuration to a registry. The configuration decides which approved records each caller discovers through search, list, batch-get, and MCP requests. It compares caller attributes, such as IAM principal tags or JWT claims, with record attributes, such as custom metadata. For more information, see [Entitlement-based discovery in AWS Agent Registry](registry-record-visibility.md).

## Record synchronization
<a name="registry-record-synchronization"></a>

 AWS Agent Registry can synchronize record metadata from external sources, keeping your registry up to date. When you configure a record with a URL pointing to an external MCP server, AWS Agent Registry fetches the latest server (Details like Name, Description) and tool metadata (Tool Names, Tool Descriptions) from that URL and updates the record. Synchronization can be used both to create the record the first time by pulling the metadata from the URL provided, or update an existing record with fresh metadata due to changes in the underlying resource. When Synchronization is used for an existing record, a new revision for the existing record is created. Synchronization supports both OAuth and IAM credential providers for authorization.

Skill records can synchronize their SKILL.md, or a full skill package, from an Amazon S3 object or a GitHub folder. The registry reads an Amazon S3 source with an IAM role that you provide (or without credentials, for a public object), and a GitHub source with the access that a GitHub user approves through an AgentCore Identity credential provider. Skill packages and skill synchronization are available in all commercial Regions where AWS Agent Registry is available. For more information, see [Synchronize a skill from Amazon S3](registry-skill-sync-s3.md) and [Synchronize a skill from GitHub](registry-skill-sync-github.md).

## CloudTrail integration
<a name="registry-capability-cloudtrail"></a>

 AWS Agent Registry control plane API calls are logged in AWS CloudTrail, providing a complete audit trail of who did what and when. Control plane operations are logged as management events by default.

## Auto-detection
<a name="registry-capability-organizations"></a>

With AWS Agent Registry, you can automatically discover and catalog supported resources — agents, MCP servers, and gateways — in your AWS environment. With auto-detection, you get a catalog with no per-resource setup. For the supported resource types, see [Supported resource types for auto-detection](registry-auto-detection-resource-types.md).

Auto-detection covers either a single account or, if you use AWS Organizations, every member account and the management account of your organization. AWS Agent Registry creates a record for each discovered resource and keeps the catalog in sync as resources change and as accounts join or leave the organization. Auto-detection marks each record as auto-detected and links it to its source resource. You can enrich these records with your own descriptions and metadata.

Detection is fully managed, so you don’t install or configure anything in individual accounts. For setup steps, see [Auto-detecting resources in AWS Agent Registry](registry-auto-detection.md) and, for organization-wide setup, [Using AWS Agent Registry with AWS Organizations](registry-organizations.md).

## Fleet cost and usage (Preview)
<a name="registry-capability-cost-observability"></a>

For an organization-scoped registry, the **Observability** tab shows the estimated cost, tokens, and sessions of the agents across your organization. You can break cost down by resource type, by agent, and by account, and see each session’s cost and the agents that called each other. A CloudWatch Logs centralization rule copies cost-stamped spans into the registry’s account, and the tab reads them. For more information, see [Viewing agent fleet cost and usage in AWS Agent Registry](registry-cost-observability.md).