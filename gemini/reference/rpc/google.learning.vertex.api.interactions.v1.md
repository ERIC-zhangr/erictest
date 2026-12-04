---
title: "Package google.learning.vertex.api.interactions.v1"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1?hl=zh-cn
---

## Index

- `InteractionsService` (interface)

## InteractionsService

API that allows users to interact with models and agents.

| CancelInteraction |
| --- |
| `rpc CancelInteraction(CancelInteractionRequest) returns (Interaction)` Cancels an interaction. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource: - `aiplatform.interactions.cancel` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| CancelInteractionHttp |
| --- |
| `rpc CancelInteractionHttp(CancelInteractionRequest) returns (HttpBody)` Cancels an interaction by id. This only applies to background interactions that are still running. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). |

| CreateInteraction |
| --- |
| `rpc CreateInteraction(CreateInteractionRequest) returns (Interaction)` Creates an interaction. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource: - `aiplatform.interactions.create` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| CreateInteractionHttp |
| --- |
| `rpc CreateInteractionHttp(CreateInteractionHttpRequest) returns (HttpBody)` Creates a new interaction. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource: - `aiplatform.interactions.create` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| CreateInteractionStream |
| --- |
| `rpc CreateInteractionStream(CreateInteractionRequest) returns (InteractionStreamingEvent)` Creates an interaction and streams the response. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource: - `aiplatform.interactions.create` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| DeleteInteraction |
| --- |
| > This item is deprecated! `rpc DeleteInteraction(DeleteInteractionRequest) returns (DeleteInteractionResponse)` Deletes an interaction. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource: - `aiplatform.interactions.delete` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| GetInteraction |
| --- |
| `rpc GetInteraction(GetInteractionRequest) returns (Interaction)` Fully typed proto, unary version of GetInteraction that returns Interaction proto. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource: - `aiplatform.interactions.get` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| GetInteractionHttp |
| --- |
| `rpc GetInteractionHttp(GetInteractionRequest) returns (HttpBody)` Retrieves the full details of a single interaction based on its `Interaction.id`. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). |

| GetInteractionStream |
| --- |
| `rpc GetInteractionStream(GetInteractionRequest) returns (InteractionStreamingEvent)` Fully typed proto, streaming version of GetInteraction that returns Interaction proto. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource: - `aiplatform.interactions.get` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| ListInteractions |
| --- |
| `rpc ListInteractions(ListInteractionsRequest) returns (ListInteractionsResponse)` List interactions. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource: - `aiplatform.interactions.list` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |

| ListInteractionsHttp |
| --- |
| `rpc ListInteractionsHttp(ListInteractionsRequest) returns (HttpBody)` List interactions. Authorization scopes Requires the following OAuth scope: - `https://www.googleapis.com/auth/cloud-platform` For more information, see the [Authentication Overview](https://docs.cloud.google.com/docs/authentication#authorization-gcp). IAM Permissions Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource: - `aiplatform.interactions.list` For more information, see the [IAM documentation](https://cloud.google.com/iam/docs). |
