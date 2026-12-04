

# How AgentCore payments works

Amazon Bedrock AgentCore payments offers payment connection, wallet management, payment limits, buyer approval, payment processing, and payment observability. Using the components and workflows described on this page, you can configure payment service providers and connect to external wallet infrastructure. Your agents can then pay for APIs, MCP servers, and web content. They use the x402 protocol or the Machine Payments Protocol (MPP) with a stablecoin wallet, or the x402 protocol with AWS Billing.

AgentCore payments also lets you accept payments for agentic commerce from buyers in your on-site agent’s checkout, through your own Amazon Pay, Stripe, or PayPal account. For that flow, see [Agentic commerce payment flow](#payments-how-it-works-checkout-flow).

## PaymentManager
<a name="payments-how-it-works-payment-manager"></a>

A PaymentManager is the top-level resource that coordinates payment operations for your AWS account. It represents the configuration boundary for how your agents authenticate and interact with external wallet and payment service providers. When you create a PaymentManager, you specify an authorizer type and an IAM role, and the service provisions a corresponding workload identity in AgentCore Identity. For example, a developer building a research agent that accesses premium data sources would create a single PaymentManager and attach one or more PaymentConnectors to it.

Each PaymentManager:
+ Has a unique identifier and ARN
+ Uses either `AWS_IAM` or `CUSTOM_JWT` authorization for data plane operations
+ Manages one or more PaymentConnectors as child resources

PaymentManager lifecycle states include:
+  `CREATING` — Initial state during provisioning
+  `READY` — Operational and accepting connector configurations
+  `UPDATING` — A configuration change is being applied
+  `CREATE_FAILED` — Provisioning failure
+  `UPDATE_FAILED` — Update operation failure

You create a PaymentManager with the [CreatePaymentManager](payments-create-manager.md) operation. For the complete list of PaymentManager operations, see the [Payments API reference](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_CreatePaymentManager.html).

## PaymentConnector
<a name="payments-how-it-works-payment-connector"></a>

Use a PaymentConnector to integrate your PaymentManager with a wallet or payment service provider. The provider is a stablecoin wallet provider such as Coinbase or Stripe (Privy), AWS Billing, or a payment service provider for agentic commerce, such as Amazon Pay. Each wallet connector and each payment service provider connector references a credential provider stored in AgentCore Identity, using existing secure connection and storage for your API keys and secrets. An AWS Billing connector doesn’t use a credential provider. Instead, it uses the AWS Marketplace service-linked role in your account to make AWS Marketplace purchases on your behalf.

AgentCore payments supports the following connector types:
+  [CoinbaseCDP](https://docs.cdp.coinbase.com/embedded-wallets/welcome) — Connects to the Coinbase Developer Platform for crypto wallet operations.
+  [StripePrivy](https://docs.privy.io/basics/get-started/organization) — Connects to Stripe with Privy wallet infrastructure.
+ AwsBilling — Pays AWS Marketplace sellers and bills the charges to your AWS account. For more information, see [Pay with AWS Billing](payments-process-payment.md#payments-process-payment-aws-billing).
+  [`AmazonPay`](payments-amazon-pay.md), [`Stripe`](payments-stripe.md), and [`PayPal`](payments-paypal.md) — payment service provider connectors that accept payments for agentic commerce through your own payment service provider account. For more information, see [Accept payments for agentic commerce](payments-agentic-commerce.md).

Key connector characteristics:
+ Each PaymentConnector belongs to exactly one PaymentManager
+ For wallet connectors, credentials are stored in AWS Secrets Manager through AgentCore Identity and referenced by ARN
+ A PaymentManager can have at most one AWS Billing connector
+ Connectors share the base lifecycle states with PaymentManagers (`CREATING`, `READY`, `UPDATING`, `CREATE_FAILED`, `UPDATE_FAILED`, `DELETE_FAILED`). Coinbase Quick create connectors can also report additional states (`PENDING_AUTHENTICATION`, `PROVISIONING`, `AUTHENTICATION_EXPIRED`, `AUTHENTICATION_FAILED`) — see the following section.

You create a connector with the [CreatePaymentConnector](payments-create-manager.md#payments-create-manager-create) operation. For the complete list of connector operations, see the [Payments API reference](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_CreatePaymentConnector.html).

### Quick create and Manual provisioning
<a name="payments-how-it-works-provision-modes"></a>

You provision a connector’s credentials in one of two ways. The mode you can use depends on the payment service provider.

 **Quick create (recommended)** — Quick create is available for Coinbase connectors only. You authorize the connection through Coinbase with a one-time OAuth consent, and the service then provisions and stores the Coinbase credential provider for you. You create the connector with `provisionMode` set to `QUICK_CREATE` and an empty credential list. The connector enters `PENDING_AUTHENTICATION` and returns an `authorizationUrl`. After you authorize at that URL, the service provisions the credentials and the connector becomes `READY`. The `authorizationUrl` is valid for about 10 minutes. If it lapses before you authorize, the connector moves to `AUTHENTICATION_EXPIRED` and you re-create it.

 **Manual** — With manual provisioning, you bring your own provider API credentials. The credentials are stored as a PaymentCredentialProvider, and the connector references that provider by ARN. The `StripePrivy`, `AmazonPay`, `Stripe`, and `PayPal` connector types support manual provisioning only.

During Quick create, a connector can report these additional statuses:
+  `PENDING_AUTHENTICATION` — Waiting for you to authorize at the `authorizationUrl`.
+  `PROVISIONING` — The service is provisioning and storing the credential provider after you authorize.
+  `AUTHENTICATION_EXPIRED` — The `authorizationUrl` lapsed before you authorized. Re-create the connector to get a fresh URL.
+  `AUTHENTICATION_FAILED` — Authorization did not complete successfully.

For step-by-step instructions, see [the quick start](payments-getting-started.md) or [Create a Payment Manager and Connector](payments-create-manager.md).

## Credential management
<a name="payments-how-it-works-credential-management"></a>

AgentCore payments integrates with [AgentCore Identity](identity.md) to securely manage external payment service provider credentials. When you create a PaymentConnector, the service references a PaymentCredentialProvider in AgentCore Identity. The PaymentCredentialProvider stores vendor-specific credentials in AWS Secrets Manager. For wallet connectors, these are Coinbase CDP API keys and wallet secrets, or Privy app credentials and authorization keys. For payment service provider connectors, these are a Stripe restricted key, a PayPal client ID and client secret, or an Amazon Pay MWS authorization token. At runtime, the Payments service retrieves authentication tokens through the `GetResourcePaymentToken` Identity data plane API. What it gets depends on the payment service provider:
+ Stripe: the restricted key.
+ PayPal: a short-lived PayPal access token. AgentCore Identity gets the token from PayPal with your client ID and client secret, so the client secret doesn’t leave AgentCore Identity.
+ Amazon Pay: a signature for each Amazon Pay request, made with the AgentCore payments Solution Provider key, and your MWS authorization token. Amazon Pay doesn’t use a short-lived token. The MWS authorization token works until you remove AgentCore payments from **MWS Authorizations** in Seller Central.

## Payment sessions and instruments
<a name="payments-how-it-works-sessions-instruments"></a>

Payment sessions and instruments apply to agents that pay for resources. Agentic commerce payments don’t use them. Each purchase is a payment intent instead. For more information, see [Agentic commerce payment flow](#payments-how-it-works-checkout-flow).

Payment sessions represent individual payment contexts between an agent and an end user. Each session has configurable payment limits (`maxSpendAmount`, `currency`) and an expiry time, providing spending control per interaction. When the session expires or the payment limit is reached, further payment requests within that session are denied.

Payment instruments represent the end user’s payment credentials, such as a crypto wallet address. Each instrument is associated with a specific blockchain network and has an `INITIATED`, `ACTIVE`, `FAILED`, or `DELETED` status. AWS Billing payments use the service-managed instrument ID `aws.agentcorepayments.awsbilling.v1` instead of an instrument that you create.

At runtime, the agent creates a session and instrument, then calls `ProcessPayment` when the agent encounters a paid resource. The service orchestrates the full payment lifecycle (payment limit check, secure connection to wallet, and transaction signing across both x402 v1 and v2 and the Machine Payments Protocol (MPP)) through the configured PaymentConnector.

For more information about data plane operations, see [Processing payments](payments-process-payment.md). For the complete API schemas, see [CreatePaymentSession](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_CreatePaymentSession.html), [CreatePaymentInstrument](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_CreatePaymentInstrument.html), and [ProcessPayment](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_ProcessPayment.html) in the API Reference.

## Authentication and security
<a name="payments-how-it-works-auth-security"></a>

AgentCore payments implements authentication and authorization at multiple layers. For more details, refer to [IAM roles and permissions](payments-iam-roles.md).

## Funding the wallet (instrument)
<a name="payments-how-it-works-funding-wallet"></a>

After you create a stablecoin wallet payment instrument, it starts with 0 USDC. The agent does not have permissions to transact through the instrument unless the customer explicitly grants them. The following steps describe how to fund the wallet:

### Coinbase
<a name="payments-how-it-works-funding-coinbase"></a>

1.  **Launch Coinbase-powered frontend** — Deploy Coinbase’s wallet hub in your service. The [Coinbase AgentCore template on GitHub](https://github.com/coinbase/cdp-agentcore-template) provides a template frontend for Agent Developers integrating AWS AgentCore SDK with Coinbase to allow users to login, connect agents, and onramp funds. Alternatively, in the response body of the `CreatePaymentInstrument` API, fetch the redirect URL from `paymentInstrument.paymentInstrumentDetails.embeddedCryptoWallet.redirectUrl` to access Coinbase WalletHub directly.

1.  **Wallet top-up** — Once the user is logged in to the wallet hub, they can top up their wallet using crypto-to-crypto transfer or through traditional payment methods like Credit cards (limited availability due to geographical restrictions), Debit cards, Apple Pay, Google Pay, or ACH

1.  **Grant permissions to agent** — Within the same wallet hub, the user can grant or revoke permissions to the agent, which allows or denies the agent to operate on the user’s newly created crypto wallet.

### Stripe (Privy)
<a name="payments-how-it-works-funding-stripe-privy"></a>

1.  **Launch Privy-powered frontend** — Deploy Privy’s wallet hub in your service. The [Privy AgentCore SDK on GitHub](https://github.com/privy-io/aws-agentcore-sdk) provides a template frontend for Agent Developers integrating AWS AgentCore SDK with Privy to allow users to login, connect agents, and onramp funds.

1.  **Wallet top-up** — Once the user is logged in to the wallet hub, they can top up their wallet using crypto-to-crypto transfer or through traditional payment methods like Credit cards (limited availability due to geographical restrictions), Debit cards, Apple Pay, Google Pay, or ACH

1.  **Grant permissions to agent** — Within the same wallet hub, the user can grant permissions to the agent, which allows the agent to operate on the user’s newly created crypto wallet.

## Connecting to paid APIs, MCP servers, and content
<a name="payments-how-it-works-connecting-paid"></a>

 [AgentCore Gateway](gateway.md) lets you connect to paid MCP servers and API endpoints, ensuring your agents have secure access to them. You can also use the pre-existing integration of [Coinbase x402 Bazaar](gateway-target-integrations.md#gateway-target-integrations-supported-apis-coinbase-bazaar) through AgentCore Gateway to discover thousands of existing paid MCP tools.

 [AgentCore Browser](browser-tool.md) enables agents to autonomously access paywalled websites that support x402, securely through the AgentCore Browser and payments combination.

## Payment flow for paid resources
<a name="payments-how-it-works-payment-flow"></a>

The following steps describe the runtime flow when an agent accesses a paid resource using the x402 protocol. For agentic commerce payments through a payment service provider, see [Agentic commerce payment flow](#payments-how-it-works-checkout-flow).

1.  **Tool invocation** — The agent invokes a paid tool or endpoint (for example, `GET /premium-data`) either through AgentCore Gateway or by direct invocation.

1.  **Payment required** — The merchant responds with HTTP `402 Payment Required`, including a payment payload that specifies the amount, recipient, asset, and network.

1.  **Payment limit check** — AgentCore payments checks the active session’s spending against the configured limits. If the transaction would exceed the limits, the request is denied.

1.  **Payment signing** — AgentCore payments retrieves wallet credentials from AgentCore Identity, constructs the payment proof, and signs the transaction through the configured external partner.

1.  **Retry with payment** — The agent retries the original request with the signed payment payload in the `X-PAYMENT` header.

1.  **Verification and settlement** — The merchant verifies the payment proof and settles the transaction on-chain. Upon successful verification, the merchant returns the requested content.

1.  **State update** — AgentCore payments commits the transaction and updates the session spending ledger. If any step fails, the payment limit reservation is released and the transaction is recorded as `FAILED`.

When the agent uses the Machine Payments Protocol (MPP) instead of x402, the flow is the same except for the challenge and credential headers. With MPP, the merchant returns the payment challenge in the `WWW-Authenticate: Payment` header rather than an x402 payload. The agent then retries the original request with the signed credential in the `Authorization` header rather than the `X-PAYMENT` header.

## Agentic commerce payment flow
<a name="payments-how-it-works-checkout-flow"></a>

The following steps describe the runtime flow when your agent takes a payment for agentic commerce through a payment service provider connector. Your agent’s tools create the payment intent. Your merchant backend, which the agent never calls, gets buyer approval, starts checkout, and moves money. Both run in your environment. Funds move from the buyer to you through your payment service provider, outside AWS.

1.  **Create the payment intent** — Your agent calls a checkout tool, and the tool code calls `CreatePaymentIntent` with the connector, the checkout details, and the capture strategy. AgentCore payments doesn’t call the payment service provider. The status is `CREATED`.

1.  **Buyer approval** — The agent hands the buyer off to your checkout page. Your backend calls `CreateBuyerApprovalUrl` and sends the URL to the page, which shows the buyer approval widget. When the buyer approves, AgentCore payments records a signed payment mandate for that version of the payment intent.

1.  **Initiate** — Your backend calls `InitiatePaymentIntent`. AgentCore payments retrieves your payment service provider credentials from AgentCore Identity, starts a checkout with the payment service provider, and returns the data that your page needs, in `partnerIntentData`. The status is `INITIATED`.

1.  **Buyer checkout** — The buyer completes checkout on your page with the payment service provider’s own form or button. Payment details go only to the payment service provider.

1.  **Authorize** — Your backend calls `AuthorizePaymentIntent`. AgentCore payments confirms the payment with the payment service provider. The status is `CAPTURED` for `INSTANT`, or `AUTHORIZED` for `FUTURE`.

1.  **Capture or cancel** — For `FUTURE`, your backend calls `CapturePaymentIntent` to collect the funds. To release them, call `CancelPaymentIntent`. After a partial capture, the status is `PARTIALLY_CAPTURED`.

For an `INSTANT` payment whose capture is still `CAPTURE_PENDING`, the payment intent stays `INITIATED` until a later `AuthorizePaymentIntent` call refreshes it. A `SETUP` payment intent skips `AuthorizePaymentIntent`, and you charge the saved payment method with `CapturePaymentIntent`.

A payment intent can end in `FAILED` after a decline or a terminal payment service provider error, or in `CANCELLED` after `CancelPaymentIntent`. For `SETUP` payment intents with Stripe, the statuses `SAVE_PENDING`, `SAVED`, `SAVE_FAILED`, `REAUTH_REQUIRED`, and `PAYMENT_DECLINED` track the saved payment method. For more information, see [Save a payment method for later charges](payments-agentic-commerce-save-payment-method.md).

## Observability
<a name="payments-how-it-works-observability"></a>

 [AgentCore Observability](observability.md) provides visibility across the entire payment lifecycle, delivering detailed logs, real-time dashboards, and actionable metrics that enable developers to monitor transaction success rates, track spending patterns, diagnose errors, and optimize payment performance.