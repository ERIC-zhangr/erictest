

# Specify long-term memory organization with namespaces

When you [create](memory-create-a-memory-store.md) an AgentCore Memory, use a namespace to specify where the [long-term memories](memory-types.md#memory-long-term-memory) for a [memory strategy](memory-strategies.md) are logically grouped. Every time a new long-term memory is extracted using the memory strategy, it is saved under the namespace you set. This means that all long-term memories are scoped to their specific namespace, keeping them organized and preventing any mix-ups with other users or sessions. You should use a hierarchical format separated by forward slashes `/`, starting and ending with a slash (for example, `/actors/alice/`). This helps keep memories organized clearly. As needed, you can choose to use the following pre-defined variables within braces in the namespace based on your application’s organization needs:
+  **actorId** – Identifies who the long-term memory belongs to.

  An actor refers to entity such as end users or agent/user combinations. For example, in a coding support chatbot, the actor is usually the developer asking questions. Using the actor ID helps the system know which user the memory belongs to, keeping each user’s data separate and organized.
+  **strategyId** – Shows which memory strategy is being used. This strategy identifier is auto-generated when you create an AgentCore Memory.
+  **sessionId** – Identifies which session or conversation the memory is from.

  A session is usually a single conversation or interaction period between the user and the AI agent. It groups all related messages and events that happen during that conversation.

For example, if you define the following namespace as the input to your strategy when creating an AgentCore Memory:

```
/strategy/{memoryStrategyId}/actor/{actorId}/session/{sessionId}/
```

After memory creation, this namespace might look like:

```
/strategy/summarization-93483043/actor/actor-9830m2w3/session/session-9330sds8/
```

A namespace can have different levels of granularity. The following examples use built-in variables only:

 **Granular at the session level** 

 `/strategy/{memoryStrategyId}/actor/{actorId}/session/{sessionId}/` 

 **Granular at the actor level across sessions** 

 `/strategy/{memoryStrategyId}/actor/{actorId}/` 

 **Granular at the strategy level across actors** 

 `/strategy/{memoryStrategyId}/` 

 **Global across all strategies** 

 `/` 

For even more granular organization, you can add [custom namespace variables](#specify-custom-namespace-variables) to represent additional dimensions such as tenant, team, or environment.

For example code, see [Enable long-term memory](long-term-enabling-long-term-memory.md).

## Namespace format
<a name="memory-namespace-format"></a>

AgentCore Memory stores each namespace in a normalized form, with one leading slash `/` and one trailing slash `/` (for example, `/actors/alice/`). We recommend that you use this format everywhere you specify a namespace:
+  **Memory strategies** – The namespace templates in `CreateMemory` and `UpdateMemory`.
+  **Writing memory records** – The `namespaces` of each record in `BatchCreateMemoryRecords` and `BatchUpdateMemoryRecords`, and `sourceNamespaces` in `BatchUpdateMemoryRecords`.
+  **Reading memory records** – The `namespace` and `namespacePath` in `ListMemoryRecords` and `RetrieveMemoryRecords`.
+  **IAM policies** – The values for condition keys such as `bedrock-agentcore:namespace` and `bedrock-agentcore:namespacePath`. Use the same normalized value that your application sends, for example `/summaries/agent1/`, or `/summaries/agent1/*` for a hierarchy.

**Note**  
If a namespace value in an IAM policy omits the leading or trailing slash (for example, `summaries/agent1` or `/summaries/agent1`), the policy will not match the namespace that AgentCore Memory acts on.

## Handle condition keys that are absent from a request
<a name="memory-condition-keys-absent"></a>

AgentCore Memory adds a condition key to the request context only when the request includes the value that the key describes. For example, `bedrock-agentcore:namespace` is absent from a `GetMemoryRecord` request that does not specify a `namespace`. How a condition evaluates when its key is absent depends on the condition operator:
+ Operators that require a match, such as `StringEquals` and `StringLike`, evaluate to false.
+ Negated operators, such as `StringNotEquals`, evaluate to true.
+ Operators with the `IfExists` suffix evaluate to true.

For example, a `Deny` statement with `StringLike` on `bedrock-agentcore:namespace` does not apply to a request that omits the namespace. To require that a request includes a key, deny requests where the `Null` condition for that key is `true`.

For more information, see [IAM JSON policy elements: Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html) in the *IAM User Guide*.

## Custom namespace variables
<a name="specify-custom-namespace-variables"></a>

In addition to the built-in variables (`actorId`, `sessionId`, `memoryStrategyId`), you can define custom namespace variables to represent your application’s unique organizational dimensions, such as company, organization, team, or environment. With custom variables, you can scope long-term memories along arbitrary hierarchies without creating duplicate strategies or overloading the built-in variables.

For example, a multi-tenant application might need memories scoped by organizations:

```
/org/{orgname}/team/{teamname}/actor/{actorId}/session/{sessionId}/
```

You define the custom variables when creating or updating an existing memory resource using the `namespaceKeys` parameter, and supply their values at runtime through the `extractionConfig.namespaceVariables` field in the [CreateEvent](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_CreateEvent.html) operation.

**Important**  
All custom namespace variable keys and values must be lowercase.

### Define namespace keys
<a name="specify-define-namespace-keys"></a>

When you create or update a memory resource, use the `namespaceKeys` parameter to declare your custom variable keys and optional validation rules. Each key must:
+ Contain only lowercase alphanumeric characters.
+ Not be a built-in variable name (`actorId`, `sessionId`, or `memoryStrategyId`).
+ Be at most 32 characters long.

You can define up to 5 namespace keys per memory resource, and up to 5 custom variables per `namespaceTemplate`.

Keep the following in mind when defining namespace keys:
+ You can define namespace keys that are not referenced by any strategy to pre-register keys for future use.
+ A single namespace key can be referenced by multiple strategies. For example, `{companyname}` can appear in the `namespaceTemplate` of both a semantic strategy and a summary strategy.
+ A namespace key that is currently referenced by a strategy’s `namespaceTemplate` cannot be deleted. You must first remove the reference from the strategy (de-reference the key), then delete it.

For each key, you can optionally specify validation rules that constrain the values accepted at runtime:
+  **allowedValues** – A list of up to 10 permitted values (case-sensitive). Values must start with a lowercase alphanumeric character and contain only lowercase alphanumeric characters, hyphens, and underscores.
+  **regexPattern** – A regex pattern (up to 64 characters) that the value must match.

When you specify both `allowedValues` and `regexPattern`, the service enforces both rules (logical `AND`).

The following example shows how to create a memory resource with custom namespace variables and validation:

```bash
aws bedrock-agentcore-control create-memory \
    --name "MultiTenantAgentMemory" \
    --description "Memory for a multi-tenant AI agent" \
    --event-expiry-duration 10 \
    --memory-strategies '[
        {
            "semanticMemoryStrategy": {
                "name": "TenantScopedStrategy",
                "namespaceTemplates": ["/org/{orgname}/team/{teamname}/actor/{actorId}/session/{sessionId}/"]
            }
        }
    ]' \
    --namespace-keys '[
        {"key": "orgname", "validation": {"allowedValues": ["acme", "globex", "initech"]}},
        {"key": "teamname", "validation": {"regexPattern": "^[a-z][a-z0-9-]*$"}}
    ]'
```

### Supply namespace values at runtime
<a name="specify-supply-namespace-values-at-runtime"></a>

When you create an event using the [CreateEvent](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_CreateEvent.html) operation, pass the custom namespace variable values in the `extractionConfig.namespaceVariables` field:

```bash
aws bedrock-agentcore create-event \
    --memory-id "MultiTenantAgentMemory-n29sh5ka8r" \
    --actor-id "user123" \
    --session-id "session67" \
    --event-timestamp "$(date -u +"%Y-%m-%dT%H:%M:%S.%3NZ")" \
    --payload '[
        {
            "conversational": {
                "content": {"text": "I need help debugging my application."},
                "role": "USER"
            }
        }
    ]' \
    --extraction-config '{
        "namespaceVariables": {
            "orgname": "acme",
            "teamname": "engineering"
        }
    }'
```

The service substitutes these values into the namespace templates during long-term memory extraction.

**Note**  
If a custom namespace variable that is referenced by a strategy’s `namespaceTemplate` is not provided in the `CreateEvent` request, namespace resolution does not take place for that strategy. As a result, long-term memory extraction is not initiated for that strategy. The `CreateEvent` operation still succeeds and the event is persisted in short-term memory.  
To detect these failures, set up vended logs and monitor for the `NamespaceResolutionFailure` metric, which reports with the dimensions: `Operation`, `Resource`, `StrategyType`, and `StrategyId` for which extraction was skipped.

### Update namespace keys
<a name="specify-update-namespace-keys"></a>

When you update namespace keys with the [UpdateMemory](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_UpdateMemory.html) operation, the `namespaceKeys` value fully replaces the existing set. To safely update, retrieve the current keys with `GetMemory`, apply your changes, and submit the complete list.

Keep the following constraints in mind:
+ If you omit a key that is still referenced by a strategy’s `namespaceTemplate`, the service throws a `ValidationException`. You must first remove the key from the strategy’s `namespaceTemplate` before you can remove it from `namespaceKeys`.
+ To add a new key, include it alongside all existing keys in the request.

```python
# Get the current memory configuration
current = control_client.get_memory(memoryId="MultiTenantAgentMemory-n29sh5ka8r")
existing_keys = current['memory'].get('namespaceKeys', [])

# Add a new key while preserving existing ones
existing_keys.append({
    'key': 'category',
    'validation': {
        'allowedValues': ['backend', 'frontend', 'data']
    }
})

# Update with the full set
control_client.update_memory(
    memoryId="MultiTenantAgentMemory-n29sh5ka8r",
    namespaceKeys=existing_keys
)
```