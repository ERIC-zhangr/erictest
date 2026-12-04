

# Core concepts for AgentCore payments

## Key personas
<a name="_key_personas"></a>

Personas that interact with AgentCore payments can vary from organization to organization. The following are the general personas found across organizations.

The following diagram shows where each persona acts in the two payment flows. When an agent pays for resources, the end user asks the agent for a task, and the merchant provides the paid resource. In agentic commerce, the buyer shops through the merchant’s agent and pays on the merchant’s checkout page.

![AgentCore payments flow: an agent pays for APIs and content, and an agent takes a buyer’s payment through your checkout and your payment service provider](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/images/payments/key-personas.jpg)


1.  **Agent developer**: Agent developers build AI agents that pay for APIs, MCP servers, and web content, or that accept payments for agentic commerce from buyers. They handle administrative tasks such as configuring spending guardrails, monitoring payment activity, and managing credential policies. They perform one-time control plane setup (creating PaymentManagers and PaymentConnectors) and integrate their agent code with the AgentCore payments SDK or data plane APIs.

1.  **End user**: End users interact with the agent to achieve a specific goal. When the agent pays for resources, end users can top up the agent balance through crypto-based stablecoins or traditional payment methods like Credit cards (limited availability due to geographical restrictions), Debit cards, Apple Pay, Google Pay, or ACH so that agents can execute transactions on their behalf, with spending permissions, configurable spending limits, and full transparency into how their funds are used. When the agent accepts agentic commerce payments, the end user is the buyer. The buyer approves each purchase in the buyer approval widget, and then pays with the payment service provider’s own checkout.

1.  **Merchant**: Merchants receive payments. What they do depends on who pays:
   + When an agent pays for resources, merchants are API providers, content providers, and service operators. They set pay-per-use pricing, accept x402 or Machine Payments Protocol (MPP) payments from agents, and deliver the content or service after payment confirmation.
   + In agentic commerce, merchants run the agent that sells to buyers. They accept payments through their own payment service provider account, such as Amazon Pay, Stripe, or PayPal. The merchant’s agent creates the payment intent with the cart. The merchant’s checkout page shows the buyer approval widget. The merchant’s backend starts, authorizes, and captures the payment. In this case, the merchant is often also the agent developer.

## Key concepts
<a name="_key_concepts"></a>

The following diagram shows how PaymentManager, PaymentConnector, payment sessions, and payment instruments relate in AgentCore payments.

![AgentCore payments components: the Payment Manager, stablecoin wallet and billing connectors with payment protocols, and payment service providers for agentic commerce with payment intents and buyer approval](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/images/payments/core-concept.png)


### PaymentManager
<a name="_paymentmanager"></a>

A PaymentManager is the top-level resource you create in your AWS account to coordinate payment operations for your AI agents. Each PaymentManager has a name, an authorizer configuration that controls how agents authenticate to the data plane (`AWS_IAM` or `CUSTOM_JWT`), and an IAM role that the service assumes at runtime. When you create a PaymentManager, AgentCore payments provisions a corresponding workload identity in AgentCore Identity. Each PaymentManager has a unique identifier and ARN, and manages one or more PaymentConnectors as child resources.

How you organize your PaymentManagers depends on your needs. For example, separate PaymentManagers for different agent applications, different environments (production, staging, development), or different teams within your organization.

### PaymentConnector
<a name="_paymentconnector"></a>

A PaymentConnector integrates your PaymentManager with a wallet or payment service provider. Each wallet connector and each payment service provider connector references a credential provider stored in AgentCore Identity, ensuring that sensitive credentials such as API keys and wallet secrets are never passed directly to the Payments API. Credentials are stored in AWS Secrets Manager through AgentCore Identity and referenced by ARN. A PaymentConnector belongs to exactly one PaymentManager, and a single PaymentManager can have multiple connectors (for example, one for Coinbase and another for Stripe). An AWS Billing connector doesn’t reference a credential provider. Instead, it uses the AWS Marketplace service-linked role in your account, so you don’t store any provider credentials. AgentCore payments supports the following connector types.

Stablecoin wallet connectors, for paid APIs, MCP servers, and content:
+  ** [CoinbaseCDP](https://docs.cdp.coinbase.com/wallets/non-custodial-wallets/overview) ** — Connects to the Coinbase Developer Platform for crypto wallet operations.
+  ** [StripePrivy](https://docs.privy.io/wallets/overview/embedded) ** — Connects to Stripe with Privy wallet infrastructure.

 AWS Billing connector, for AWS Marketplace products:
+  **AwsBilling** — Pays AWS Marketplace sellers and bills the charges to the AWS account that owns the PaymentManager. An AWS Billing connector uses the AWS Marketplace service-linked role in your account instead of a credential provider. It doesn’t use payment instruments that you create. Instead, it uses the service-managed instrument ID `aws.agentcorepayments.awsbilling.v1`. A PaymentManager can have at most one AWS Billing connector. For more information, see [Pay with AWS Billing](payments-process-payment.md#payments-process-payment-aws-billing).

Payment service provider connectors, for agentic commerce payments through your own payment service provider account:
+  `AmazonPay` — Connects to your Amazon Pay merchant account. For more information, see [Accept payments with Amazon Pay](payments-amazon-pay.md).
+  `Stripe` — Connects to your Stripe account with a restricted key. For more information, see [Accept payments with Stripe](payments-stripe.md).
+  `PayPal` — Connects to your PayPal REST app. For more information, see [Accept payments with PayPal](payments-paypal.md).

### PaymentSession
<a name="_paymentsession"></a>

Payment sessions and payment instruments apply to stablecoin wallet and AWS Billing payments. Agentic commerce payments don’t use them. Instead, each purchase is a payment intent. For more information, see [PaymentIntent](#_paymentintent).

A PaymentSession is a scoped payment context that tracks spending for a single agent interaction. Each session has a configurable expiry duration and can optionally include spending limits (`maxSpendAmount`, `currency`) that enforce payment limits. When the session expires or the payment limit is reached, further payment requests within that session are denied. If a payment signing fails after a deduction, the amount is automatically rolled back.

### PaymentInstrument
<a name="_paymentinstrument"></a>

A PaymentInstrument represents an embedded crypto wallet that an agent uses to pay merchants on behalf of a user. Each instrument is associated with a specific blockchain network and has one of the following statuses: `INITIATED`, `ACTIVE`, `FAILED`, or `DELETED`. Because the same wallet address cannot be used across chains, developers maintain separate instruments for each supported network (for example, Ethereum and Solana). The only supported instrument type is `EMBEDDED_CRYPTO_WALLET`.

 AWS Billing payments use a service-managed instrument instead of a wallet, and the charges appear on your AWS bill. For information about how AWS bills are paid, see [Managing your AWS payments](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-payments.html) in the * AWS Billing User Guide*. Pass the instrument ID `aws.agentcorepayments.awsbilling.v1`, which is available for every PaymentManager that has an AWS Billing connector. You don’t create or delete this instrument.

### PaymentCredentialProvider
<a name="_paymentcredentialprovider"></a>

A PaymentCredentialProvider is a specialized credential provider in AgentCore Identity for wallet and payment service providers. It securely stores vendor-specific credentials in AWS Secrets Manager. For wallet connectors, these are Coinbase CDP API keys and wallet secrets, or Privy app credentials. For payment service provider connectors, these are a Stripe restricted key, a PayPal client secret, or an Amazon Pay MWS authorization token. At runtime, the Payments service retrieves authentication tokens through the AgentCore Identity `GetResourcePaymentToken` data plane API. Each wallet or payment service provider PaymentConnector maintains a 1:1 mapping with a PaymentCredentialProvider. AWS Billing connectors don’t use one.

### PaymentIntent
<a name="_paymentintent"></a>

A PaymentIntent is a record that tracks one checkout purchase from create to capture, with the same API for each payment service provider. It holds the checkout details (the merchant, the line items, and the total), the connector, and the capture strategy. Each payment intent has a version, and buyer approval applies to one version. Its status moves from `CREATED` to `INITIATED`, and then to `AUTHORIZED`, `PARTIALLY_CAPTURED`, or `CAPTURED`. A payment intent can also end in `FAILED` or `CANCELLED`. `SETUP` payment intents use their own statuses. For more information, see [Save a payment method for later charges](payments-agentic-commerce-save-payment-method.md). For more information, see [Accept payments for agentic commerce](payments-agentic-commerce.md).

### Capture strategy
<a name="_capture_strategy"></a>

The capture strategy sets when the buyer’s funds are collected, and when the buyer must be present. Each strategy belongs to a purchase mode:
+  `INSTANT` — Human present at payment. Charge now. Authorization captures the funds.
+  `FUTURE` — Human present at payment. Authorize now, and capture later with `CapturePaymentIntent`.
+  `SETUP` — Pre-approved purchase. The buyer is present to approve a maximum amount and save a payment method. You charge it later without the buyer present, up to that amount. Stripe only.

### Buyer approval
<a name="_buyer_approval"></a>

Buyer approval is the step in which the buyer approves a payment intent in a widget that AgentCore payments hosts. The widget reads the terms from the stored payment intent, so your page and your agent can’t change what the buyer sees. AgentCore payments starts a checkout with the provider only after the buyer approves. For more information, see [Get buyer approval for a payment intent](payments-buyer-approval.md).

### Payment mandate
<a name="_payment_mandate"></a>

A payment mandate is the signed record of a buyer’s approval. AgentCore payments creates it when the buyer approves, and binds it to that version of the payment intent and to the connector. The mandate stays inside AgentCore payments and is never returned to the caller. The buyer approval expires 15 minutes after the buyer approves, and the mandate can’t be used after that. For the time limits, see [Approval statuses and time limits](payments-buyer-approval.md#payments-buyer-approval-status).

### x402 protocol
<a name="_x402_protocol"></a>

The x402 protocol is an open, HTTP-native payment standard that repurposes the HTTP 402 status code for direct, programmatic payments. When an agent requests a paid resource, the merchant responds with HTTP `402 Payment Required` including a payment payload that specifies the amount, recipient, asset, and network. The agent signs the payment and retries the request with the signed proof in the `X-PAYMENT` header. The merchant verifies the payment and delivers the content.

### Machine Payments Protocol (MPP)
<a name="_machine_payments_protocol_mpp"></a>

The Machine Payments Protocol (MPP) is an open, HTTP-native standard for programmatic payments. It uses the standard HTTP authentication challenge flow. When an agent requests a paid resource, the merchant responds with HTTP `402 Payment Required` and a `WWW-Authenticate: Payment` challenge that specifies the payment methods, amount, recipient, and accepted tokens. The agent forwards the challenge to AgentCore payments, which signs the payment and returns a ready-to-send credential. The agent retries the request with the credential in the `Authorization` header, and the merchant verifies the payment and delivers the content.

### Microtransaction
<a name="_microtransaction"></a>

A microtransaction is a small-value payment (often in cents) for an individual API call, tool invocation, or content access. Traditional payment systems have minimum transaction costs, making them inefficient for payments under USD 0.01. AgentCore payments uses cryptocurrency and stablecoins to enable cost-effective micropayments. For larger purchases from buyers, use a payment service provider connector instead.