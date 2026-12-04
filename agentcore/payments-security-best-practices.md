

# Security in Amazon Bedrock AgentCore payments

The following best practices can help you prevent security incidents when using Amazon Bedrock AgentCore payments. Preventative controls stop unsafe actions before they happen. Detective controls surface unexpected activity so you can respond to it.

## Preventative controls
<a name="payments-security-preventative"></a>

Use these controls to constrain what your agent can do and to keep sensitive material out of its reach.

### Enforce least privilege with separate IAM roles
<a name="payments-security-least-privilege"></a>

AgentCore payments separates the control plane from the data plane by using distinct IAM roles. Set up IAM permissions based on the persona that matches each role. With this pattern, no single role can both raise a budget and spend against it.


| \# | Role | Purpose | 
| --- | --- | --- | 
| 1 |  `ControlPlaneRole`  | Administers the service. | 
| 2 |  `ManagementRole`  | Configures sessions. This role is explicitly denied `ProcessPayment`. | 
| 3 |  `ProcessPaymentRole`  | Executes payments. | 
| 4 |  `ResourceRetrievalRole`  | Service-assumed. Fetches session and credential state. | 
| 5 |  `AWSMarketplaceManageSubscriptions` (on `ControlPlaneRole`) | For Coinbase, subscribes the account to the Marketplace listing. An AWS managed policy on the administrator, not a separate assumable role. | 
| 6 |  `AgentCheckoutRole` and `CheckoutBackendRole`  | For agentic commerce payments only. The agent creates and tracks payment intents. A deterministic checkout backend starts checkout, authorizes, and captures. For details, see [Agentic commerce payment permissions](payments-iam-roles.md#payments-iam-checkout). | 

For more information, see [IAM roles for AgentCore payments](payments-iam-roles.md).

### Store credentials in AgentCore Identity
<a name="payments-security-credentials"></a>

Never embed wallet or payment service provider credentials in agent code or environment variables.
+ Store wallet provider credentials (Coinbase CDP or Stripe (Privy)) as a `PaymentCredentialProvider` in AgentCore Identity. Store payment service provider credentials for agentic commerce (Amazon Pay, Stripe, or PayPal) the same way.
+ The service retrieves them at runtime by using `ResourceRetrievalRole`.
+ Rotate credentials on the provider’s recommended schedule. If a credential is compromised, revoke it immediately.
+ For a Coinbase connector created with **Quick create**, the credentials are service-managed. Rotate them with `RotatePaymentConnectorCredentials` instead of generating keys in the Coinbase Developer Platform. For more information, see the next section.

For more information, see [AgentCore Identity](identity.md).

### Rotate service-managed connector credentials
<a name="payments-rotate-connector-credentials"></a>

When you create a Coinbase connector with **Quick create**, AgentCore payments issues the Coinbase CDP API key and Wallet secret for you and stores them as a payment credential provider in AgentCore Identity, which holds the secret material in AWS Secrets Manager. Because the service owns these credentials, you can replace them on demand with `RotatePaymentConnectorCredentials`, without signing in to the Coinbase Developer Platform or handling key material yourself.

A connector has two service-managed secrets, and you rotate each one for different reasons. Rotate the API key as routine maintenance. Rotate the Wallet secret only when it is compromised or lost. For more information, see [Choose which credentials to rotate](#payments-rotate-secrets).

**Note**  
Rotate credentials from the console, the AgentCore CLI (`agentcore payment connector rotate-credentials`), the AWS CLI, or the AWS SDKs.

#### Check whether a connector is eligible
<a name="payments-rotate-eligibility"></a>

Rotation applies only to connectors whose credentials the service manages. The connector’s `provisionMode` field tells you which case you are in:


|  `provisionMode`  | How to rotate | 
| --- | --- | 
|  `QUICK_CREATE`  | Amazon Bedrock AgentCore provisioned the credentials, so they are service-managed. Call `RotatePaymentConnectorCredentials`. | 
|  `MANUAL`  | You provided the credentials, so you own them. Rotate them with the payment service provider first, and then call `UpdatePaymentCredentialProvider` with the new values. | 

 `GetPaymentConnector` and `ListPaymentConnectors` return `provisionMode` and are the authoritative source for it. `GetPaymentConnector` also returns `credentialsUpdatedAt`, the timestamp when the connector’s current service-managed credentials took effect. The service seeds this timestamp with the initial provisioning time and updates it on each rotation. Use it to track credential age. It is absent for `MANUAL` connectors.

In the console, `provisionMode` appears as the **Creation type** column, which shows **Quick Create** or **Manual**. You can find it in the following places:
+ On the **Payments** page, expand a Payment Manager row to list its connectors, and then check the **Creation type** column for the connector.
+ On the Payment Manager details page, in the **Payment connectors** section, check the **Creation type** column.
+ On the connector details page, in the **Payment auth** section, check **Creation type**. This section also shows **Last credentials rotated date**, which is the console equivalent of `credentialsUpdatedAt`.

#### Choose which credentials to rotate
<a name="payments-rotate-secrets"></a>

For a Coinbase CDP connector, `credentialsToRotate` takes the `coinbaseCDP` member with one or both of the following secrets. The two secrets serve different purposes and carry different risk, so rotate them separately and for different reasons.


| Secret | When to rotate it | What it affects | 
| --- | --- | --- | 
|  `API_KEY`  | Rotate the Coinbase CDP API key ID and API key secret as routine maintenance, on a regular schedule, and immediately if you suspect that the key was exposed. | The API key authenticates requests to Coinbase. Amazon Bedrock AgentCore registers the replacement key before it removes the previous one, so payment processing is not interrupted. | 
|  `WALLET_SECRET`  | Rotate the Wallet secret only if it is compromised or lost. It is not part of routine maintenance. | The Wallet secret signs wallet write operations, so rotating it affects transaction signing. Coinbase replaces the Wallet secret in place rather than adding a second one, so expect up to one minute during which `ProcessPayment` calls can fail. A Coinbase CDP project has a single Wallet secret, so rotation affects every connector that uses the same project. | 

Rotation replaces the secret on the connector’s payment credential provider. Every connector that uses the same payment auth is affected, not only the connector that you named in the request.

#### How rotation works
<a name="payments-rotate-how"></a>

Rotation is synchronous. The operation finishes the rotation before it returns a response, and it rotates only one set of credentials at a time for a given connector. When a secret rotates successfully, the new secret takes effect immediately and the connector stays in the `READY` state. When a secret fails to rotate, the response includes an error and the secret keeps its current value. You can retry the request.

The response returns the connector’s identifiers, its `status` (which is `READY` after a successful rotation), and `lastUpdatedAt`:

```json
{
  "paymentManagerId": "<paymentManagerId>",
  "paymentConnectorId": "<paymentConnectorId>",
  "status": "READY",
  "lastUpdatedAt": "2025-11-04T18:22:41.507000+00:00"
}
```

After a rotation, call `GetPaymentConnector` and confirm that `credentialsUpdatedAt` advanced. Then replace any copy of the previous secret that you use outside Amazon Bedrock AgentCore.

 `RotatePaymentConnectorCredentials` is idempotent. Supply a `clientToken` when you want to retry a request safely, for example from an automated rotation job. Retrying with the same token returns the result of the original rotation instead of issuing another secret.

#### Rotate the API key
<a name="payments-rotate-api-key"></a>

Rotate the API key as routine maintenance. Amazon Bedrock AgentCore registers the replacement key with Coinbase before it removes the previous one, so payment processing continues while the rotation runs.

**Example**  

1. Open the [Amazon Bedrock AgentCore console](https://console.aws.amazon.com/bedrock-agentcore/).

1. In the navigation pane, under **Connections**, choose **Payments**.

1. Choose the Payment Manager that owns the connector. In the **Payment connectors** section, choose the connector.

1. On the connector details page, choose **Rotate credentials**, and then choose **Rotate API secrets**.
**Note**  
 **Rotate credentials** appears only for connectors that were created with **Quick create**. If the connector uses credentials that you provided, rotate them with Coinbase instead. For more information, see [Check whether a connector is eligible](#payments-rotate-eligibility).

1. In the **Rotate API secrets** dialog box, review the warning. Rotation deletes the current API secrets and creates new ones by using the Coinbase account that you linked with this payment auth. All connectors that use this payment auth are also affected.

1. Choose **Rotate**. The console displays a message that rotation can take up to one minute. When rotation finishes, a success message confirms that the API secrets were rotated.
Confirm that the connector is eligible, and note its current `credentialsUpdatedAt` value:  

```bash
aws bedrock-agentcore-control get-payment-connector \
  --payment-manager-id <paymentManagerId> \
  --payment-connector-id <paymentConnectorId> \
  --region us-east-1
```
Rotate the API key:  

```bash
aws bedrock-agentcore-control rotate-payment-connector-credentials \
  --payment-manager-id <paymentManagerId> \
  --payment-connector-id <paymentConnectorId> \
  --credentials-to-rotate '{"coinbaseCDP": {"secrets": ["API_KEY"]}}' \
  --region us-east-1
```
After checking [connector eligibility](#payments-rotate-eligibility), rotate its service-managed API key:  

```bash
agentcore payment connector rotate-credentials \
  --manager-id <paymentManagerId> \
  --connector-id <paymentConnectorId> \
  --secrets API_KEY \
  --region us-east-1
```
 `--secrets` selects credential kinds, not new secret values. The service creates the replacement.

```python
import boto3

client = boto3.client("bedrock-agentcore-control", region_name="us-east-1")

connector = client.get_payment_connector(
    paymentManagerId="<paymentManagerId>",
    paymentConnectorId="<paymentConnectorId>"
)

# Rotation applies only to connectors with service-managed credentials.
if connector.get("provisionMode") != "QUICK_CREATE":
    raise RuntimeError(
        "This connector uses credentials that you provided. Rotate them with the "
        "payment service provider, and then call update_payment_credential_provider."
    )

response = client.rotate_payment_connector_credentials(
    paymentManagerId="<paymentManagerId>",
    paymentConnectorId="<paymentConnectorId>",
    credentialsToRotate={"coinbaseCDP": {"secrets": ["API_KEY"]}}
)

print(f"Status: {response['status']}")
print(f"Rotation completed at: {response['lastUpdatedAt']}")
```

#### Rotate the Wallet secret
<a name="payments-rotate-wallet-secret"></a>

Rotate the Wallet secret only if it is compromised or lost. A Coinbase CDP project holds a single Wallet secret and Coinbase replaces it in place, so rotation affects transaction signing for every connector that uses the same Coinbase CDP project.

**Important**  
Expect up to one minute of downtime for the `ProcessPayment` API while the Wallet secret rotates. Plan the rotation for a period of low payment activity, and make sure that your agent handles failed payments gracefully.

**Example**  

1. Open the [Amazon Bedrock AgentCore console](https://console.aws.amazon.com/bedrock-agentcore/).

1. In the navigation pane, under **Connections**, choose **Payments**.

1. Choose the Payment Manager that owns the connector. In the **Payment connectors** section, choose the connector.

1. On the connector details page, choose **Rotate credentials**, and then choose **Rotate wallet secrets**.

1. In the **Rotate wallet secrets** dialog box, review the warning. Rotation deletes the current Wallet secret and creates a new one by using the Coinbase account that you linked with this payment auth. All connectors that use this payment auth are also affected. Expect up to one minute of downtime for the `ProcessPayment` API.

1. Choose **Rotate**. The console displays a message that rotation can take up to one minute. When rotation finishes, a success message confirms that the Wallet secret was rotated.

```bash
aws bedrock-agentcore-control rotate-payment-connector-credentials \
  --payment-manager-id <paymentManagerId> \
  --payment-connector-id <paymentConnectorId> \
  --credentials-to-rotate '{"coinbaseCDP": {"secrets": ["WALLET_SECRET"]}}' \
  --region us-east-1
```
Confirm that payments succeed after the rotation, because the Wallet secret signs every wallet write operation.

```bash
agentcore payment connector rotate-credentials \
  --manager-id <paymentManagerId> \
  --connector-id <paymentConnectorId> \
  --secrets WALLET_SECRET \
  --region us-east-1
```
The same eligibility and downtime requirements apply. Confirm that payments succeed after the rotation.

```python
response = client.rotate_payment_connector_credentials(
    paymentManagerId="<paymentManagerId>",
    paymentConnectorId="<paymentConnectorId>",
    credentialsToRotate={"coinbaseCDP": {"secrets": ["WALLET_SECRET"]}}
)

print(f"Status: {response['status']}")
print(f"Rotation completed at: {response['lastUpdatedAt']}")
```

#### Rotate both secrets in one request
<a name="payments-rotate-both"></a>

You can also list both secrets in a single request. Amazon Bedrock AgentCore then rotates them one after another in the same request, starting with the API key and followed by the Wallet secret. The same downtime consideration for the Wallet secret applies.

Because the two rotations run in sequence, a failure partway through can leave the API key already rotated while the Wallet secret keeps its current value. The response reports the error. Retry the request to finish the remaining secret.

To keep the two rotations independent, send a separate request for each secret. This is what the console does.

**Example**  

```bash
aws bedrock-agentcore-control rotate-payment-connector-credentials \
  --payment-manager-id <paymentManagerId> \
  --payment-connector-id <paymentConnectorId> \
  --credentials-to-rotate '{"coinbaseCDP": {"secrets": ["API_KEY", "WALLET_SECRET"]}}' \
  --region us-east-1
```

```bash
agentcore payment connector rotate-credentials \
  --manager-id <paymentManagerId> \
  --connector-id <paymentConnectorId> \
  --secrets API_KEY WALLET_SECRET \
  --region us-east-1
```
Pass the credential kinds as space-separated values. You can add `--client-token <token>` for idempotent retries; reuse that token only when retrying the same request.

```python
response = client.rotate_payment_connector_credentials(
    paymentManagerId="<paymentManagerId>",
    paymentConnectorId="<paymentConnectorId>",
    credentialsToRotate={
        "coinbaseCDP": {"secrets": ["API_KEY", "WALLET_SECRET"]}
    }
)
```

#### Errors
<a name="payments-rotate-errors"></a>


| Error | Cause | 
| --- | --- | 
|  `ValidationException`  | The request is not valid for this connector. This includes selecting a secret that the connector does not use, passing an empty secret list, and calling the operation on a connector whose credentials you provided yourself. | 
|  `ConflictException`  | A rotation is already running for this connector, or the connector is not in a state that accepts a rotation. Wait for the connector to return to `READY` and retry. | 
|  `ResourceNotFoundException`  | The payment manager or the payment connector does not exist in this account and AWS Region. | 
|  `AccessDeniedException`  | The caller is not authorized to call `RotatePaymentConnectorCredentials` on the payment manager. See [IAM roles for AgentCore payments](payments-iam-roles.md). | 
|  `ThrottlingException`  | The request was throttled. Retry with exponential backoff. | 

For the complete request and response schema, see [RotatePaymentConnectorCredentials](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_RotatePaymentConnectorCredentials.html) in the API Reference.

### Set the UserId header correctly
<a name="payments-security-userid-header"></a>

On an IAM-configured inbound authorization payment manager, your backend asserts the `X-Amzn-Bedrock-AgentCore-Payments-User-Id` header, and AgentCore payments does **not** verify it. You are responsible for setting this value correctly.

AgentCore payments verifies the IAM caller and the JWT (when using OAuth), but the correctness of the `UserId` header on API calls is your responsibility. Do not let end users or agents influence this header directly.

### Secure multi-tenant deployments
<a name="payments-security-multi-tenant"></a>

For multi-tenant deployments that serve multiple end users, use the `CUSTOM_JWT` (OAuth) authorization type in the payment manager. This provides the service with a verified end-user identity. With the IAM-configured payment manager, AgentCore payments does not verify end-user identity.

**Warning**  
When you authenticate data plane requests with OAuth (`CUSTOM_JWT`), IAM policies don’t restrict which data plane operations the caller can use. A valid token can call every data plane operation, such as `CreatePaymentSession`. Make sure that your identity provider issues tokens only to trusted principals. For example, don’t give an agent a token that lets it start its own payment sessions. If you need to restrict data plane operations for each caller, use `AWS_IAM` authorization and IAM roles instead.

### Require explicit end-user consent and delegation
<a name="payments-security-consent"></a>

Funding and delegation are two separate end-user decisions, and both are made out-of-band from the agent:
+  **Funding** – The end user deposits funds through the wallet provider portal. The agent has no API access to funding and must never prompt for it or auto-initiate it.
+  **Delegation** – The end user grants permission through Coinbase Spend Permissions or Privy Delegated Actions. Do not assume delegation is permanent, because users can revoke it at any time. Handle revoked delegation gracefully.

### Keep the agent isolated from payment instruments
<a name="payments-security-isolation"></a>

The agent must never access card numbers, CVV values, bank details, or wallet private keys. The agent’s view stops at "a permission to spend from a user-owned wallet."
+ Wallet keys are held by the provider in self-custody—not by AWS or the developer.
+ Never pass payment instrument details through prompts, tool inputs, or context windows.

### Scope tool access with Policy in AgentCore
<a name="payments-security-policy"></a>

For tool-level authorization, expose paid endpoints through Amazon Bedrock AgentCore Gateway. Every call through the Gateway is intercepted by Policy in AgentCore, a Cedar-based engine that evaluates the request—including the agent’s identity, the tool name, and the parameters—and decides whether to allow it.

Policy and payment sessions cover different decisions:
+  **Policy** controls *who* calls *which tool* with *what parameters*.
+  **Payment sessions** control *how much* can be spent and *for how long*.

Together, they give you orthogonal levers for tool access and spend amount.
+ Write Cedar policies scoped by agent identity, user group, and request parameters.
+ Deny access to high-cost tools for agents that don’t require them.
+ Review and audit policies regularly as your tool catalog changes.

For more information, see [Policy in AgentCore](policy.md).

### Use payment sessions with budget limits and TTL
<a name="payments-security-sessions"></a>

Every payment runs inside a payment session that has a maximum spend amount and an expiry time. The infrastructure layer enforces these limits, so prompt injection and model non-determinism cannot override them.
+ Set `maxSpendAmount` to the minimum needed for the task, and set a short TTL.
+ Start with conservative budgets and raise them only as the agent proves reliable.
+ Failed signings automatically roll back budget deductions.

For more information, see [Create a payment session](payments-create-session.md).

### Validate and restrict payTo addresses
<a name="payments-security-payto"></a>

The `payTo` address specifies the recipient wallet. AgentCore payments does not enforce `payTo` restrictions server-side, so your application must validate the address before calling the `ProcessPayment` API.
+  **Maintain an allowlist** of pre-verified merchant addresses, and reject unknown addresses.
+  **Never let the model generate payTo addresses.** They must come from a trusted source, such as an x402 payment request or a verified registry.
+  **Validate against the expected merchant** when processing x402 responses.
+  **Prefer AgentCore Gateway** for endpoint discovery, because it provides verified `payTo` addresses through the x402 Bazaar.
+  **Apply Cedar policies** to constrain which addresses an agent can pay.
+  **Don’t cache addresses across sessions.** Always use the current merchant-provided address, validated against your allowlist.
+  **Recipient screening.** Session limits bound how much an agent can spend, not who it can pay. Use a wallet policy to deny payments to specific recipients. For Stripe (Privy), follow the [sanctions screening for payments](https://docs.privy.io/recipes/agent-integrations/x402-sanctions-screening) guidance on the Privy website. Coinbase automatically screens all transactions against the OFAC sanctions list.
+  **Use wallet provider policies** to restrict wallet actions such as signing and transfer. For more information, see the [Stripe (Privy) policies documentation](https://docs.privy.io/controls/policies/overview) on the Privy website and the [Coinbase security and policies documentation](https://docs.cdp.coinbase.com/wallets/security-and-policies/security-overview) on the Coinbase website.

### Secure network access
<a name="payments-security-network"></a>
+ Use VPC endpoints to keep traffic off the public internet.
+ Apply endpoint policies and IAM conditions (`aws:sourceVpc`, `aws:sourceVpce`) to restrict origins.
+ Enable AWS CloudTrail for all AgentCore payments API calls.

### Design for payment failure and rollback
<a name="payments-security-failure"></a>
+ Implement idempotency to prevent duplicate payments on retries.
+ Handle payment failures with clear fallback behavior. Don’t retry indefinitely.
+ Monitor for partial failures and implement compensating transactions.

### Secure agentic commerce payments
<a name="payments-security-agentic-commerce"></a>

When your agent takes payments for agentic commerce through a payment service provider, such as Amazon Pay, Stripe, or PayPal, follow these practices. Also follow the [buyer approval integration rules](payments-buyer-approval.md#payments-buyer-approval-rules).
+  **Treat buyer approval as your record, not as buyer authentication.** Buyer approval fixes the terms of a payment, but any client that has the approval URL can confirm it. AgentCore payments doesn’t verify that your buyer, or any person, approved. If you need that proof, authenticate the buyer yourself before you show the widget. For more information, see [What buyer approval covers](payments-buyer-approval.md#payments-buyer-approval-trust).
+  **Keep card data out of your agent.** The buyer enters payment details only in the payment service provider’s own form or button. Your agent and your backend use payment intent IDs, and never receive card data.
+  **Keep browser values away from your agent.** `InitiatePaymentIntent` returns values that only your checkout page needs, such as the Stripe `clientSecret` or `setupCheckoutUrl`. Send them to the page. Don’t write them to logs, and don’t put them in the agent’s context.
+  **Set return URLs in your server configuration.** For Amazon Pay and for `SETUP`, the payment service provider sends the buyer to `checkoutDetails.returnUrl` after checkout. For the Stripe Payment Element, Stripe uses the `return_url` that your page passes to `confirmPayment`. Set both to a fixed URL on your own site. Don’t use a URL from model output or from the request.
+  **Use one stable, opaque user ID for each buyer.** A payment intent belongs to the user ID that created it. A call with a different user ID returns an `AccessDeniedException`. AgentCore payments also uses the user ID to find the saved payment methods of a buyer, such as the Stripe customer. Buyers who share a user ID also share payment intents and saved payment methods. Scope each agent session to one user ID, and set the header in your tool code from the signed-in buyer’s session, not from model output. For more information, see [Set the UserId header correctly](#payments-security-userid-header).
+  **Build the cart from your catalog, not from model output.** Set the line items and prices in your tool code from your own catalog. A prompt injection, such as text in a product review, can tell the agent to add an item or raise a quantity. The buyer sees the stored terms in the approval widget, and the approval applies only to that version of the payment intent. A changed cart needs a new approval.
+  **Cap the amount with Policy in AgentCore.** Expose the payment tool through AgentCore Gateway, and give the agent’s role access to the gateway only, not to AgentCore payments. Policy in AgentCore checks only calls that go through the gateway. Add a Cedar `forbid` rule for amounts above your limit. A `forbid` rule overrides any `permit` rule, and an evaluation error denies the call. Declare the amount as a `number` in the tool schema, so Cedar compares it as a `decimal`. Test new rules in `LOG_ONLY` mode before you switch to `ENFORCE`. For more information, see [Scope tool access with Policy in AgentCore](#payments-security-policy).
+  **Check the status on your server before you fulfill.** The Buyer Approval SDK result comes from the buyer’s browser. Before you ship, call `GetPaymentIntent` from your backend. Confirm that the status is `CAPTURED`, or `AUTHORIZED` for a hold that you capture later.
+  **Give your agent payments only through tools.** The agent runtime role gets no payment permissions. Your tool code calls `CreatePaymentIntent`, `GetPaymentIntent`, and `CancelPaymentIntent`, and sets the user ID, the Payment Manager, and the connector itself. IAM can’t restrict those values, so the tool code must.
+  **Keep approval and money movement in your merchant backend.** Run `CreateBuyerApprovalUrl`, `InitiatePaymentIntent`, `AuthorizePaymentIntent`, and `CapturePaymentIntent` in a backend that the agent never calls. Send the approval URL only to your checkout page. Any client that has the URL can confirm the approval. This split needs an `AWS_IAM` Payment Manager. With `CUSTOM_JWT`, IAM policies don’t restrict operations. For example roles, see [Agentic commerce payment permissions](payments-iam-roles.md#payments-iam-checkout).
+  **Limit who can capture.** For a `SETUP` payment intent, any caller with `CapturePaymentIntent` permission can charge the saved payment method up to `totalAmount`. The buyer doesn’t need to be present. Grant `CapturePaymentIntent` only to the backend that fulfills orders.
+  **Scope your payment service provider credentials.** Give the Stripe restricted key only the access that AgentCore payments needs. For the access list, see [Set up Stripe](payments-stripe.md). For Amazon Pay, the MWS authorization token works only with the AgentCore payments developer ID. To stop all Amazon Pay payments, remove AgentCore payments from **MWS Authorizations** in Seller Central.
+  **Get refunds and disputes from your payment service provider.** Refunds, disputes, and other events go from your payment service provider to your own webhook. AgentCore payments doesn’t relay them. Verify each webhook event with the signature check that your payment service provider provides. Your payment service provider’s own fraud checks, 3-D Secure, and chargeback handling still apply.

## Detective controls
<a name="payments-security-detective"></a>

Use these controls to observe payment activity and surface anomalies so you can respond to them.

### Enable observability and audit logging
<a name="payments-security-observability"></a>

AgentCore payments provides automatic observability through Amazon CloudWatch:
+  **Vended logs** – Every data plane call is logged (who, what, how much, and to whom).
+  **Vended spans** – Full payment lifecycle traces are available in AWS X-Ray.
+ Set alarms for anomalous spending patterns, such as payments to unlisted addresses, an unusually large number of distinct recipients, or sudden address changes for known merchants.
+ Retain logs according to your compliance requirements.
+ Don’t rely on agent code to log its own actions.

For payment service provider connectors (Amazon Pay, Stripe, and PayPal), also do the following:
+ Set alarms on `BuyerApprovalCount` by `BuyerApprovalStatus`. A rise in `BUYER_APPROVAL_REJECTED` or `BUYER_APPROVAL_EXPIRED` can mean that your agent builds carts that buyers don’t expect.
+ Set alarms on `PaymentIntentCount` by `PaymentIntentStatus`, for example a rise in `FAILED`.
+ Log AWS CloudTrail data events for `CreateBuyerApprovalUrl`. Each event shows which principal created an approval URL. To receive these events, add a data event selector for the `AWS::BedrockAgentCore::Payments` resource type to a trail. Review the events for principals other than your agent or your checkout backend.

For more information, see [Observability with Amazon CloudWatch](payments-observability.md).

### Regularly review configurations
<a name="payments-security-review"></a>
+ Audit budgets and reduce limits for agents that underspend.
+ Review Cedar policies and IAM roles quarterly.
+ Monitor wallet provider dashboards for unexpected delegation or funding activity.