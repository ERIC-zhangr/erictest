# Govern Microsoft Foundry hosted agent egress with Azure Policy (preview) - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/govern-hosted-agent-egress-azure-policy

Use Azure Policy to require egress configurations that meet your organization's standards. Audit configurations before enforcement, then deny noncompliant changes without relying on each developer to apply the same conventions.

An RAI policy stores the egress rules that a hosted agent uses. An Azure Policy definition checks whether a configuration meets your requirements. Assigning an Azure Policy definition doesn't create or attach an RAI policy.

Important

Azure Policy governance for egress guardrails is currently in preview in Australia East, Brazil South, Canada Central, Canada East, Central US, France Central, Italy North, Japan West, Korea Central, Norway East, Poland Central, South Africa North, South Central US, South India, Southeast Asia, Spain Central, Switzerland North, Switzerland West, UAE North, UK West, West Central US, West US, and West US 2. Network egress controls are generally available, except for Transform rules, which remain in preview. The regional preview availability listed here applies to the governance integration, not runtime egress enforcement.

Azure Policy governance for egress guardrails is supported only for hosted agents. Prompt agents that use the [Microsoft Copilot harness](use-tools-skills-copilot-harness.md#control-network-egress) support runtime network egress controls, but not the Azure Policy governance described in this article.

## Prerequisites

- A Microsoft Foundry resource, project, and hosted agent in an environment that supports the definitions you assign.
- An RAI policy with egress rules. For configuration and attachment steps, see [Add guardrails to a hosted agent](add-hosted-agent-guardrails.md#network-egress-controls).
- Permission to read policy definitions and create policy assignments at your chosen scope. For example, the **Resource Policy Contributor** role provides policy management permissions. See [Azure Policy permissions](https://learn.microsoft.com/en-us/azure/governance/policy/overview#azure-rbac-permissions-in-azure-policy).
- Permission to create or update RAI policies and hosted agent versions for the verification steps.
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli) if you use the assignment example.
- An assignment scope that includes the resources you intend to govern. An assignment scoped only to a project doesn't cover account-level RAI policies outside that project's resource hierarchy.

## Allow time for policy propagation

Allow **30-60 minutes** for data-plane Azure Policy assignment changes to propagate to Foundry agent policy evaluation. Configure governance before deploying the agents that rely on it. This waiting period also applies when you update data-plane assignment parameters, including changing the effect from Audit to Deny.

This recommendation applies to data-plane evaluation of hosted-agent versions, not Azure Resource Manager control-plane evaluation of RAI policy resource writes.

Saving an assignment doesn't mean the change is effective immediately. During propagation, an operation can still be evaluated against the previous requirements. Don't treat a successful create operation during this window as evidence that the new policy permits it.

After the waiting period, verify both an allowed and a denied operation at the intended scope before relying on enforcement. The propagation window is planning guidance, not a fixed activation time or a guarantee of enforcement at exactly 60 minutes.

Compliance reporting has a separate evaluation and publication lifecycle. The 30-60 minute propagation window isn't a promise that all existing versions have been reevaluated or that their compliance results are visible.

## Choose the controls to assign

Control-plane and data-plane definitions protect different authoring operations. The runtime proxy separately applies the resulting egress rules to outbound requests.

| Control | Evaluated configuration | Purpose |
| --- | --- | --- |
| Control-plane baseline and endpoints | `Microsoft.CognitiveServices/accounts/raiPolicies` | Require present egress configurations to use `Enforced`, default `Deny`, permitted actions, and approved source destinations. |
| Control-plane rewrite destinations | The same RAI policy resource | Check explicit and inherited rewrite destinations against permitted and denied scopes. |
| Control-plane header and credential safety | The same RAI policy resource | Require supported header operations, reference-based values, and HTTPS for credential-bearing rewrites. |
| Data-plane hosted agent restrictions | Hosted agents' resolved RAI egress configuration | Require egress configuration and check its mode, default action, destinations, actions, and credential settings. |
| Runtime egress controls | Outbound requests from the agent sandbox | Allow, deny, transform, or rewrite traffic according to the effective egress rules. |

Assign the three control-plane definitions together to cover RAI egress authoring. They don't require an RAI policy without egress to acquire an egress configuration. They also don't require a hosted agent to attach one.

Important

To require hosted agents to use compliant egress controls, assign the data-plane hosted-agent definition in addition to the three control-plane definitions. Assignments define governance requirements; they don't create or attach guardrails. Agent authors must configure and attach a compliant RAI policy before creating the agent version.

The control-plane definitions use policy mode `All`. The data-plane definition uses mode `Microsoft.CognitiveServices.Data` and targets `Microsoft.CognitiveServices.Data/accounts/projects/agents`, not the Resource Manager project or RAI policy resource. Creating either assignment through Azure Resource Manager doesn't change which plane it evaluates.

These assignments don't revoke existing running sessions or replace your network controls. See [Networking options for Foundry Agent Service](../concepts/networking-options.md).

### Find the definitions

The definitions use the **Cognitive Services** category.

| Definition display name | Definition ID |
| --- | --- |
| Azure AI Services RAI policies should enforce egress baseline and endpoint restrictions | `0cfd954d-079f-447f-91bf-89889e9d1de0` |
| Azure AI Services RAI policy rewrites should target permitted destinations | `64a15c51-9797-4d6b-93a5-16b19e7de23b` |
| Azure AI Services RAI egress headers should use safe operations, references, and HTTPS | `29be091c-88f9-419b-8ad9-82ce5dc452d3` |
| Microsoft Foundry hosted agents should enforce resolved RAI egress restrictions | `d279dbb1-e60e-4ca0-8c2f-cc7a0f46166b` |

Before creating an assignment, confirm that each definition is available:

```azurecli
az policy definition show \
  --name 0cfd954d-079f-447f-91bf-89889e9d1de0 \
  --query "{name:displayName,mode:mode,version:metadata.version}"
```

Reference: [az policy definition show](https://learn.microsoft.com/en-us/cli/azure/policy/definition#az-policy-definition-show).

Repeat the lookup for the other three IDs and review their modes, versions, and parameter descriptions.

## Understand evaluation of new and existing versions

Azure Policy evaluation applies to proposed agent versions and to compliance reporting for versions that already exist. These serve different purposes:

| Evaluation | When it applies | Result |
| --- | --- | --- |
| New-version evaluation (greenfield) | When you create an agent version, including a new version of an existing agent. | Evaluates the proposed version and resolved RAI egress configuration against the applicable requirements available to the evaluator. An enforced Deny can reject creation. |
| Existing-version evaluation (brownfield) | When background compliance evaluation processes existing agent versions. | Reports compliance against the requirements and resolved configuration at evaluation time. It doesn't recreate, delete, or automatically repair the version. |

Passing evaluation when a version is created isn't permanent approval. After updated requirements propagate, the same configuration can fail when submitted as a new version. An existing version can also become noncompliant when background evaluation processes it, even if its stored definition hasn't changed.

For example, version 1 permits access to a service that your administrator later removes from `permittedDestinations`. After propagation, creating version 2 with the same configuration can be denied. Version 1 can be reported as noncompliant during a later background evaluation; its successful creation isn't retroactively undone.

Changes to a referenced RAI policy can also change the resolved configuration used in subsequent evaluations. Distinguish that change from an Azure Policy assignment update: the RAI policy defines runtime rules, while the assignment defines the requirements those rules must meet.

Neither a changed compliance state nor a new Deny assignment automatically stops a running session. An Azure Policy change doesn't rewrite the agent's runtime egress rules. To address a violation, correct the configuration, create a compliant version, and follow the supported session lifecycle to use it.

Background compliance reporting is asynchronous. Assignment propagation doesn't mean that a background scan has completed or that a running session has been revoked.

## Set destination and action requirements

Choose the destinations your workloads need, including redirect targets and rewrite destinations. Use the same intended requirements across assignments, but review each definition's parameter contract.

| Parameter | Used by | Meaning |
| --- | --- | --- |
| `permittedDestinations` | Baseline, rewrite, and data-plane definitions | Destination scopes that traffic-permitting rules can cover. An empty array permits no traffic-permitting scopes. |
| `deniedDestinations` | Baseline, rewrite, and data-plane definitions | Excluded scopes. A permission doesn't override a denial. The default is an empty array. |
| `allowedActionTypes` | Baseline and data-plane definitions | Permitted action types. The default includes `Allow`, `Deny`, `Transform`, and `Rewrite`. |
| `effect` | All four definitions | `Audit`, `Deny`, or `Disabled`. The default is `Audit`. |

Destination parameters use `host`, `host/path`, or `host/path/*`, not complete URLs. For example, use `api.contoso.com/public/*`, not `https://api.contoso.com/public/*`. Omit schemes, ports, queries, and fragments.

Use a bare hostname only when you intend to permit all its paths. Treat a host and its path as one approval, not independent values.

The current control-plane and data-plane definitions document a maximum of **100 entries per destination list**. Confirm the parameter descriptions for the deployed definition version.

The current definitions interpret destination parameters as follows:

| Parameter example | Approved scope |
| --- | --- |
| `api.contoso.com` | The host and all its paths. |
| `api.contoso.com/public/item` | The specified path, not its child paths. |
| `api.contoso.com/public/*` | The specified path subtree, not unrelated paths such as `/admin/`. |
| `*.contoso.com/public/*` | The path subtree on `contoso.com` and its subdomains, not a lookalike such as `contoso.com.example.net`. |

Hosts are case-insensitive in both planes. The control-plane destination checks also ignore path case. The data-plane checks use case-sensitive permitted paths, but conservatively ignore path case when checking overlap with denied paths. For example, `/public/ITEM` doesn't satisfy a data-plane permission for `/public/item`.

A traffic-permitting rule must fit a permitted scope and avoid denied scopes. A broad Allow that overlaps a denied subtree can fail governance even if a separate runtime Deny rule covers that subtree. Author narrower permitting rules instead. Each rule and header must independently satisfy its checks; a valid sibling doesn't make another rule or header compliant.

Approving a source destination doesn't approve an arbitrary rewrite target. The target must also satisfy the destination requirements, including when a Rewrite inherits the original host or path.

Azure Policy checks configuration scopes, while runtime rules evaluate individual requests. Don't assume their casing or wildcard behavior is identical.

Save the following JSON as `egress-destinations.parameters.json`. The example permits one API's public subtree and excludes its separate admin subtree.

```json
{
  "permittedDestinations": {
    "value": ["api.contoso.com/public/*"]
  },
  "deniedDestinations": {
    "value": ["api.contoso.com/admin/*"]
  },
  "effect": {
    "value": "Audit"
  }
}
```

Reference: [Azure Policy assignment parameters](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure#parameters).

Save the following JSON as `egress-headers.parameters.json`. The header and credential safety definition doesn't accept destination or action-list parameters.

```json
{
  "effect": {
    "value": "Audit"
  }
}
```

Reference: [Azure Policy assignment parameters](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure#parameters).

## Configure Azure Policy in the Foundry portal

Foundry provides an entry point to Azure Policy. Configure assignments in the Azure portal, not in the Foundry rule editor.

Create a separate assignment for each definition you need. For control-plane and data-plane coverage, assign the three control-plane definitions and the single hosted-agent data-plane definition. Start with **Audit**, especially when the scope includes existing projects.

1. In Foundry, open **Compliance** and select **Manage in Azure Policy**. You can also open **Policy** directly in the Azure portal.

    [![Screenshot of the Foundry Compliance view with the Manage in Azure Policy button.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/govern-hosted-agent-egress-azure-policy/foundry-azure-policy-entry.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/govern-hosted-agent-egress-azure-policy/foundry-azure-policy-entry.png#lightbox)
2. In Azure Policy, select **Definitions**. Set **Definition type** to **Policy** and **Policy type** to **Built-in**. Choose **Cognitive Services** under **Category**, and search for `egress`.
3. Open a definition from Find the definitions. Confirm its name and ID, then select **Assign policy**.
4. On **Basics**, use the ellipsis next to **Scope** to select your subscription and test resource group, then choose **Select**. The resource group must contain the Foundry account and project you intend to govern. The assignment applies to matching resources within that scope, including existing projects.

    You need permission to create policy assignments at the selected scope, such as **Resource Policy Contributor** on the resource group.
5. Give the assignment a unique **Assignment name**, such as `egress-agents` for the data-plane definition. Leave **Policy enforcement** set to **Enabled**. Use the **Effect** parameter to choose Audit; disabling policy enforcement isn't the same setting.
6. On **Parameters**, configure only the fields available for the selected definition. The following example values match the destination parameter file:

    | Parameter | Example value |
    | --- | --- |
    | **Effect** | `Audit` initially. Change to `Deny` only after verification. |
    | **Permitted destinations** | `api.contoso.com/public/*` |
    | **Denied destinations** | `api.contoso.com/admin/*` |
    | **Allowed actions** | Keep the defaults: `Allow`, `Deny`, `Transform`, and `Rewrite`. |

    Enter plain destinations in the portal and separate multiple values with semicolons (`;`), without JSON brackets or quotes. CLI parameter files use JSON arrays instead. See [Array parameter assignment formats](https://learn.microsoft.com/en-us/azure/governance/policy/how-to/author-policies-for-arrays#pass-values-to-a-parameter-array-during-assignment).

    The header and credential safety definition accepts only **Effect**. The rewrite definition accepts **Effect**, **Permitted destinations**, and **Denied destinations**, but not **Allowed actions**.

    Don't leave **Permitted destinations** empty: an empty list permits no traffic-permitting rule scopes. It doesn't mean unrestricted access.
7. On **Remediation**, leave **Create a Managed Identity** unchecked. These Audit and Deny definitions don't require an assignment managed identity or a remediation task. Configure any required agent runtime identities and secret-read permissions separately.
8. Select **Review + create**, check the definition, scope, and parameters, and then select **Create**.
9. Repeat the assignment procedure for the remaining definitions. Use a unique assignment name for each one.
10. Allow **30-60 minutes** for data-plane assignment changes to propagate. Then verify the controls: test RAI policy writes for the control plane and genuinely new agents or versions for data-plane admission. Audit assignments report violations rather than blocking authoring; follow the verification procedure before switching to Deny.

To inspect an existing assignment, open **Assignments**, select it, and review **Scope**, **Policy enforcement**, and **Parameters**. Select **Edit assignment** to change its settings. Saving an assignment isn't proof that enforcement or compliance reporting is effective.

For general wizard options, see [Create a policy assignment using the Azure portal](https://learn.microsoft.com/en-us/azure/governance/policy/assign-policy-portal). The Azure CLI procedure provides an alternative to the portal.

### Use a custom definition

The same assignment procedure applies to a custom definition. Select **Custom** instead of **Built-in** under **Policy type**, then select your definition and review its parameters.

You can assign a subscription-scoped custom definition only within that subscription. To use it in another subscription, create a copy there or use a definition at a shared parent management group. See [Definition location](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/scope#definition-location).

Published built-in definitions don't require you to copy them into each subscription.

## Assign the definitions in Audit

Use Azure CLI for the assignment procedure in this section. Start at a test scope. The following Bash example assigns the four definitions separately and uses their default allowed action types.

The example uses a resource-group scope so that the assignments cover the account-level RAI policies and hosted agents within that scope.

1. Replace the subscription and resource-group placeholders. Set the scope and definition IDs:

    ```azurecli
    scope="/subscriptions/<subscription-id>"
    scope="$scope/resourceGroups/<resource-group>"
    definitions="/providers/Microsoft.Authorization/policyDefinitions"
    baseline="$definitions/0cfd954d-079f-447f-91bf-89889e9d1de0"
    rewrites="$definitions/64a15c51-9797-4d6b-93a5-16b19e7de23b"
    headers="$definitions/29be091c-88f9-419b-8ad9-82ce5dc452d3"
    agents="$definitions/d279dbb1-e60e-4ca0-8c2f-cc7a0f46166b"
    ```

    Reference: [Azure Policy assignment scope](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure#scope).
2. Create the assignments with the parameter files from the previous section:

    ```azurecli
    az policy assignment create \
      --name egress-baseline --scope "$scope" --policy "$baseline" \
      --params @egress-destinations.parameters.json \
      --enforcement-mode Default
    
    az policy assignment create \
      --name egress-rewrites --scope "$scope" --policy "$rewrites" \
      --params @egress-destinations.parameters.json \
      --enforcement-mode Default
    
    az policy assignment create \
      --name egress-headers --scope "$scope" --policy "$headers" \
      --params @egress-headers.parameters.json \
      --enforcement-mode Default
    
    az policy assignment create \
      --name egress-agents --scope "$scope" --policy "$agents" \
      --params @egress-destinations.parameters.json \
      --enforcement-mode Default
    ```

    Reference: [az policy assignment create](https://learn.microsoft.com/en-us/cli/azure/policy/assignment#az-policy-assignment-create).
3. Review the assignments in **Azure Policy** in the Azure portal. Confirm the scope, parameters, and effect for each assignment.
4. Allow **30-60 minutes** for data-plane assignment changes to propagate, then verify the assignments at the test scope. See Allow time for policy propagation.

### Distinguish the three enforcement settings

These settings have similar names but different responsibilities.

| Setting | What it changes |
| --- | --- |
| Azure Policy definition parameter `effect` | Whether a noncompliant authoring operation is audited or denied, or the definition is disabled. |
| Azure Policy assignment `enforcementMode` | Whether the assignment enforces its effect. `DoNotEnforce` isn't the same as the `Audit` effect. |
| RAI `egressPolicy.mode` | Whether runtime network Deny decisions block outbound requests or are audited. |

Setting Azure Policy `effect` to `Audit` doesn't switch the runtime to Audit mode. The definitions still evaluate whether the configuration has the required `Enforced` mode.

Setting `effect` to `Disabled` disables that definition's authoring checks; it doesn't turn off runtime egress controls.

The header safety definitions require reference-based Set or Insert values. A static metadata header that the runtime supports can still fail organizational governance checks.

For general assignment behavior, see [Azure Policy enforcement mode](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure#enforcement-mode).

### Check credential-bearing rules

Use a supported secret or managed-identity reference for Set or Insert, rather than a literal header value. For managed identity, specify the target audience through `managedIdentityRef.resource`. Remove operations don't include a value or reference.

The data-plane definition also rejects Set or Insert on these routing header names: `Host`, `:authority`, `:path`, `:scheme`, `X-Rewrite-URL`, `:X-Rewrite-URL`, `X-Forwarded-Host`, `Forwarded`, and `X-Original-Host`. Matching is case-insensitive and exact; don't pad header names with whitespace. Remove remains allowed. The control-plane header definition doesn't provide this complete set of data-plane credential protections.

A credential-bearing Transform preserves the original destination. The data-plane definition rejects numeric or IP-like source hosts because they can bypass the normal HTTPS match check. Use a DNS destination for this pattern.

A credential-bearing Rewrite must explicitly select HTTPS and meet destination restrictions. An HTTPS Rewrite and a Transform aren't interchangeable: the Rewrite can change the connection, while the Transform only changes headers.

These are configuration checks, not permission grants or proof that a secret resolves. See [Inject secret-backed headers](configure-hosted-agent-secret-references.md) for access and injection checks.

## Verify the controls before enabling Deny

Use a disposable RAI policy and agent at the test scope. Wait for assignment changes to propagate before testing authoring behavior. Verify authoring, compliance reporting, and runtime behavior separately.

Use API-valid payloads and change one governance requirement at a time. Missing required rule names, duplicate headers, or other payload validation errors aren't evidence of an Azure Policy Deny.

For every agent-admission check, use a genuinely new agent or agent version. Submitting an unchanged definition can return an existing version and isn't proof that a new-version evaluation occurred.

1. Create an RAI egress configuration with `Enforced`, default `Deny`, and an approved destination. Confirm the relevant control-plane evaluations are compliant.
2. Change a copy to default `Allow` or an unapproved destination. In Audit, confirm that authoring isn't denied by these assignments and the violation appears in compliance results.
3. Attach the approved RAI policy to a new hosted agent version. Confirm the data-plane evaluation uses its resolved egress configuration.
4. Create a test agent version without the required resolved RAI egress configuration. In Audit, confirm that the data-plane definition reports the violation.
5. Test an approved and an unapproved outbound request from the correctly configured agent. Review the [runtime egress decisions](add-hosted-agent-guardrails.md#view-egress-decisions).

For each compliance result, confirm the assignment, definition version, agent version or RAI resource, and evaluation timestamp. Use a fresh result for the operation or existing version you're checking. A successful write or a stale result isn't proof of correct evaluation.

A missing compliance report isn't proof of compliance. Don't treat the assignment propagation window as a reporting deadline.

After you validate the audit results, change the assignments' `effect` parameters to `Deny` at the test scope. Allow another **30-60 minutes** for the data-plane assignment changes to propagate. Then repeat the noncompliant RAI-policy and agent-version operations and confirm they're rejected. Confirm compliant operations still succeed.

The following Azure portal example shows a baseline assignment after switching to **Deny**, with **Policy enforcement** set to **Default**. Its demo destination values illustrate the parameter fields; use your own validated scopes and destinations.

[![Screenshot of a demo baseline policy assignment showing Deny, permitted and denied destinations, and allowed actions, with identifying fields redacted.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/govern-hosted-agent-egress-azure-policy/egress-policy-assignment-parameters.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/govern-hosted-agent-egress-azure-policy/egress-policy-assignment-parameters.png#lightbox)

Check that each rejection identifies the expected Azure Policy assignment and definition. For agent-version tests, verify that a rejected version wasn't persisted and that a corrected configuration can be created. A compliance violation alone doesn't establish that admission blocked the write.

An agent-version authoring denial and a runtime network denial are separate outcomes. Don't use the runtime proxy's `HTTP 403` example to identify an agent-authoring denial.

Existing violations need configuration changes; a Deny assignment doesn't automatically repair resources or revoke running sessions. Expand the assignment scope only after the positive and negative checks succeed.

## Troubleshoot governance failures

Identify which layer produced the failure before changing the configuration.

| Symptom | Check |
| --- | --- |
| An RAI policy create or update is denied. | Find the assignment and definition in the Azure Policy error. Check baseline, rewrite, and credential requirements separately. |
| A malformed request is rejected. | Correct API validation errors first. Attribute a governance rejection to the expected Azure Policy assignment and definition, not merely an HTTP failure. |
| An agent version is denied even though the RAI resource exists. | Check the attached policy, its resolved egress configuration, and the data-plane assignment's parameters. |
| Authoring succeeds, but a network call is blocked. | Review the runtime rules, effective mode, destination, and egress-decision telemetry. |
| A static header example fails governance. | Use a supported value reference for Set or Insert, or revise the organizational requirement through your administrator. |
| A built-in definition isn't discoverable. | Confirm the definition ID, selected Azure cloud, and permissions to read policy definitions. |
| A newly assigned or tightened policy doesn't deny a test operation. | For data-plane assignments, allow 30-60 minutes for propagation. Check the effective scope, effect, enforcement mode, and applicability. Repeat the test; don't rely on the assignment's save confirmation alone. |
| A configuration that previously passed is now denied for a new version. | Check for changes to applicable assignments, parameters, and the referenced RAI policy. Earlier successful creation doesn't exempt a new version from current requirements. |
| Compliance results are missing or stale. | Confirm the correct scope and resource, assignment applicability, and reporting availability before interpreting the result. |