# Monitor AI governance and compliance in Microsoft Foundry - Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/control-plane/how-to-manage-compliance-security

Use **Compliance** in Microsoft Foundry to review the policies and protections that apply to your agents, models, and tools. Identify policy violations, affected assets, and governance gaps that need attention.

Compliance brings policy information, asset compliance, Microsoft Defender for Cloud recommendations, and Microsoft Purview insights into one experience. Start with a policy to understand its impact, or start with an asset to review its compliance with policies. Then use security and data governance information to guide further investigation.

This centralized view complements the underlying services. Policy configuration, evaluation, investigation, and enforcement remain with the relevant service or control. Available information depends on your selected scope, permissions, and configured integrations.

## Prerequisites

- An Azure account with an active subscription. If you don't have one, create a [free Azure account, which includes a free trial subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A Foundry project. If you don't have one, [create a project](../how-to/create-projects.md).

- Permission to view the relevant resources, policy assignments, and compliance information.
- Appropriate access and configuration for [Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/connect-azure-subscription) or [Microsoft Purview](https://learn.microsoft.com/en-us/purview/ai-azure-foundry) when reviewing their information.

Viewing governance information doesn't necessarily grant permission to change policies, enable integrations, or remediate resources. Follow the access requirements in the linked configuration documentation for those tasks.

Note

This capability is available only in the Foundry (new) portal. Look for ![](https://learn.microsoft.com/en-us/azure/foundry/media/version-banner/new-foundry.png) in the portal banner to confirm you're using Foundry (new).

## Open Compliance

Open the centralized view and select the scope for your review.

1. In the Foundry portal, select **Manage** &gt; **Compliance**.
2. Select the tab for the information that you want to review.
3. Use the available scope filters to select the subscriptions, resource groups, or projects relevant to your review.

Scope controls differ by tab. Check the selected scope when moving between views.

| Tab | What it shows | Use it to answer |
| --- | --- | --- |
| **Policy** | Policies and initiatives, assignment scopes, compliance results, and violating assets. | Which policy requirements need attention? |
| **Asset** | Agents, models, and toolboxes, with available policy-impact information. | Which assets need further review? |
| **Security posture** | Security recommendations from Microsoft Defender for Cloud. | Which security risks or configuration gaps should I investigate? |
| **Data security and governance** | Microsoft Purview coverage indicators and prioritized actions. | Where are data protection gaps or activities that need investigation? |

## Review policies and violations

Use the **Policy** tab to understand which policies apply within your selected scope and where violations are reported.

1. Select the **Policy** tab.
2. Select a **Subscription**, **Resource group**, and **Project** as needed.
3. Use **Search policies** to find a policy or initiative. Narrow the results with the **Area** and **Compliance** filters.
4. Review the compliance results and violating-asset counts to identify requirements that need attention.

[![Screenshot of the Policy tab showing compliance results and violating assets for the Observability R&amp;D subscription.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/policy-compliance.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/policy-compliance.png#lightbox)

| Field | Description |
| --- | --- |
| **Policy / Initiative** | The policy or initiative being reported. An initiative groups multiple policy definitions. |
| **Compliance** | The reported compliance result, such as **Compliant** or **Not compliant**. |
| **Assignment Scope** | The scope at which the policy or initiative is assigned. |
| **Violating assets** | The reported number of assets that violate the requirements. |
| **Not compliant policies** | The reported count of noncompliant policies. For an initiative, this count concerns its member policies, not the number of affected assets. |
| **Area** | The governance area associated with the policy. |
| **Enforcement mode** | The enforcement-mode information reported for the assignment. Interpret it alongside the underlying policy configuration. |

For example, your organization might restrict deployments to approved models. Use the compliance result and violating-asset count to identify whether the requirement needs attention within the selected scope.

A **Compliant** result applies to the evaluated requirements. It doesn't establish that every security or governance requirement has been assessed.

### Understand the policy areas

Governance requirements can address several areas. The applicable controls, supported assets, and enforcement mechanisms differ.

| Area | Governance focus |
| --- | --- |
| **Agents** | Requirements or restrictions for agent deployment and configuration. |
| **Models** | Approved models and model deployment requirements. |
| **Tools** | Restrictions on tools, their configuration, or their use. |
| **Network egress** | Restrictions on outbound connections and destinations for supported workloads. |
| **Safety guardrails** | Requirements for applicable safety protections and guardrail settings. |

Not every control uses the same policy system. Use the documentation for the specific requirement:

- [Configure model deployment policies](../how-to/model-deployment-policy.md) for approved-model and eligibility requirements.
- [Govern supported MCP tools through an AI gateway](../agents/how-to/tools/governance.md) for tool traffic routed through the gateway.
- [Configure network egress controls for hosted agents](../agents/how-to/add-hosted-agent-guardrails.md#network-egress-controls-preview) for hosted-agent outbound connections.
- [Configure guardrails and controls](../guardrails/how-to-create-guardrails.md) for safety protections.

The MCP gateway and hosted-agent network controls cover narrower scenarios, not every agent or tool policy.

### Continue in Azure Policy

Select **Manage in Azure Policy** to open the underlying policy-management experience.

Azure Policy provides assignment and compliance information for Azure Policy-backed requirements. Use its documentation to [review compliance data](https://learn.microsoft.com/en-us/azure/governance/policy/how-to/get-compliance-data) and manage the associated configuration. Compliance in Foundry provides visibility into relevant results; it doesn't replace Azure Policy evaluation.

To configure safety protections on agents and models, see [Configure guardrails and controls](../guardrails/how-to-create-guardrails.md).

## Review policy impact by asset

Use the **Asset** tab to start with an agent, model, or toolbox rather than a policy.

1. Select the **Asset** tab.
2. Select **Agents**, **Models**, or **Toolboxes**.
3. Adjust the subscription, resource group, and project filters. Use **Search assets** and the **Policy** filter to narrow the results.
4. Locate an asset that your team manages and review its policy impact. Note its project and subscription when reviewing policy results for the same scope.

[![Screenshot of the Asset tab showing an agent blocked by policy in the Observability R&amp;D subscription.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/asset-policy-impact.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/asset-policy-impact.png#lightbox)

| Field | Description |
| --- | --- |
| **Asset** | The asset name. |
| **Project** | The associated Foundry project. |
| **Policy impact** | The available policy-impact result for the asset. |
| **# of policies** | The reported policy count for the asset. |
| **Subscription** | The associated subscription. |
| **Last evaluated** | The reported evaluation timestamp, when available. |

Use the reported evaluation time, when available, to understand the age of the result. Don't assume that results reflect changes immediately.

## Review security posture

The **Security posture** tab brings Microsoft Defender for Cloud recommendations into the Compliance experience.

1. Select the **Security posture** tab.
2. Select a **Subscription** and **Project**.
3. Use **Search recommendations** to find relevant recommendations.
4. Review the recommendations to identify potential resource misconfigurations, security control gaps, and opportunities to improve protection.

[![Screenshot of the Security posture tab showing Defender recommendations for the Observability R&amp;D subscription.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/security-posture.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/security-posture.png#lightbox)

Recommendations reflect the capabilities and coverage configured in Defender for Cloud. A low-risk assessment or an absence of recommendations doesn't guarantee that a resource is secure.

For coverage setup and broader posture management, see [Connect an Azure subscription to Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/connect-azure-subscription). Threat protection is a separate capability; see [Enable threat protection for AI workloads](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-onboarding).

## Review data security and governance

Use the **Data security and governance** tab to review Microsoft Purview coverage and actions for the selected subscription.

1. Select the **Data security and governance** tab.
2. Select the subscription that you want to review.
3. Review the **Powered by Microsoft Purview** setting and the coverage indicators.
4. Review prioritized actions to identify concerns that need investigation.
5. Expand an action to review **Why it matters** and **What happens next**. Use **Review activity**, where provided, to continue investigating.
6. Select **Go to Microsoft Purview** for deeper investigation and management.

[![Screenshot of Purview coverage and prioritized actions on the Data security and governance tab for Observability R&amp;D.](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/data-security-governance.png)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/media/how-to-manage-compliance-security/data-security-governance.png#lightbox)

The **Powered by Microsoft Purview** setting shows the integration's enabled state. Coverage indicators summarize information such as agents, daily interactions, and subscriptions. Treat these indicators as visibility measures, not a guarantee that every interaction has active policy protection.

Prioritized actions might identify:

- Bulk access to sensitive information that warrants investigation.
- Agents without the intended data loss prevention coverage.
- Unusual access activity associated with an agent.

These findings are investigation leads, not proof of malicious activity.

Available capabilities depend on the supported scenario, authentication, configuration, and licensing. Don't equate audit visibility with data security policy enforcement. For configuration and coverage requirements, see [Microsoft Purview protections for Microsoft Foundry](https://learn.microsoft.com/en-us/purview/ai-azure-foundry).

## Bring the views together

Use the tabs as complementary perspectives during a governance review:

1. On **Policy**, identify a noncompliant policy or initiative and review its violating-asset count.
2. On **Asset**, review the relevant assets within the corresponding scope.
3. On **Security posture**, check for Defender for Cloud recommendations relevant to those resources.
4. On **Data security and governance**, review Purview coverage and investigation leads.
5. Continue configuration, investigation, or remediation in the service responsible for the control.

Compare scopes and resource identities across the views. The tabs don't necessarily represent a single, automatically correlated incident.