

# Amazon Bedrock AgentCore payments: Enable AI agents to make and accept payments

## What is Amazon Bedrock AgentCore Payments?
<a name="payments-what-is"></a>

Amazon Bedrock AgentCore payments is a fully managed service that lets AI agents make and accept payments. It supports two kinds of payments:
+  **Pay for resources** — Your agent pays for paid APIs, MCP servers, and content. It uses stablecoin microtransactions over open protocols, such as x402 and the Machine Payments Protocol (MPP). To buy AWS Marketplace products, your agent can use AWS Billing instead, and the charges appear on your AWS bill. Payment limits help you control agent spending.
+  **Accept payments for agentic commerce** — Your shopping agent takes payments from buyers through your own Amazon Pay, Stripe, or PayPal account. The buyer approves each purchase, and the funds go to your account at the payment service provider. For more information, see [Accept payments for agentic commerce](payments-agentic-commerce.md).

Both kinds of payments use the same Payment Manager, credential storage in AgentCore Identity, and observability in Amazon CloudWatch.

## What customer problem does it solve?
<a name="payments-what-customer-problem-solve"></a>

Amazon Bedrock AgentCore payments addresses challenges that agent developers face when they add payments to their AI agents.

 **Agents that pay for resources** — Developers must set up and manage a separate billing relationship with each external service that their agents use. Individual API calls or content requests often cost only cents. Traditional payment methods, such as credit cards, charge minimum transaction fees that make these microtransactions too expensive. Content providers and publishers also add paywalls for AI agents.

 **Agents that accept payments** — A shopping agent must take a payment without access to the buyer’s payment details. The buyer must approve each purchase. Each payment service provider has its own API, so developers build and maintain a separate integration for each one. They must also track each purchase from checkout to capture.

In both cases, developers can face months of work to integrate wallets and payment service providers, support new agentic protocols, and handle edge cases. Because agents act on their own, developers also build spending controls, approval steps, and observability from scratch. AgentCore payments gives you a fully managed service for these tasks. It provides wallet integration, one payment intent API for Amazon Pay, Stripe, and PayPal, buyer approval, spending limits, and end-to-end observability.

## Use cases
<a name="payments-key-use-cases"></a>

Amazon Bedrock AgentCore payments supports use cases where AI agents pay for resources and services, or take payments from buyers.
+  **Research** — Research agents can operate with allocated budgets, intelligently selecting and purchasing access to specialized paid data sources on demand to deliver insights while staying within cost constraints.
+  **Financial analysis** — Financial analysts can use agents to pay for access to real-time market data behind paywalls (such as proprietary financial databases and trading platforms) to perform analysis and inform investment decisions.
+  **Browser agents** — Browser-based UI or browser agents can navigate and extract content from websites that monetize or restrict bot access, enabling automated research, data collection, and task completion at scale.
+  **Pay-per-intelligence** — Agents can dynamically route tasks to the optimal AI model, paying only for actual token usage rather than maintaining subscriptions across multiple model providers.
+  **On-demand storage** — Agents can provision temporary storage resources on demand with granular pay-per-use pricing, helping to reduce the need for pre-allocated capacity and reducing waste.
+  **Agentic commerce checkout** — A merchant’s shopping agent builds the cart and takes payment through the merchant’s own Amazon Pay, Stripe, or PayPal account. The buyer approves each purchase in a widget that AgentCore payments hosts. The agent can charge the buyer at checkout, authorize at checkout and capture when the order ships, or save a payment method and charge it later. For more information, see [Capture strategies](payments-agentic-commerce.md#payments-agentic-commerce-capture-strategies).

These capabilities enable autonomous workflows that were previously impractical due to payment friction, while giving developers more control over costs and resource allocation.

## Key features
<a name="payments-key-features"></a>

Amazon Bedrock AgentCore payments provides the following capabilities to simplify and secure payment operations for AI agents.
+  **Agent payments over x402 and MPP** — For agents that pay for resources, AgentCore payments orchestrates payments using open HTTP-native standards, including the x402 protocol and the Machine Payments Protocol (MPP). Both protocols use the HTTP 402 Payment Required status code for programmatic payments. AgentCore payments manages the complete lifecycle on the agent side, from receiving the merchant’s payment request, through transaction signing by using the configured wallet provider, to returning the payment proof that the agent submits back to the merchant. It handles multi-step flows and exceptions automatically, enabling real-time agent-to-merchant microtransactions that would be cost-prohibitive with traditional payment methods (which impose minimum fees).
+  **Payment limits** — For stablecoin wallet and AWS Billing payments only, built-in payment limits help developers to establish granular budget controls at both user and agent levels. Each PaymentSession has a configurable budget limit (maxSpendAmount, currency) and an expiry time. When the session expires or the budget is reached, further payment requests are denied. If a payment signing fails after budget deduction, the budget does not deduct the failed payment.
+  **Third-party wallet integration** — The service offers secure wallet integration with two providers: CoinbaseCDP and Stripe(Privy) for embedded stablecoin wallet operations. Sensitive credentials such as API keys and wallet secrets are stored via AgentCore Identity. AgentCore helps developers limit which agents can access wallet resources.
+  ** AWS Billing for AWS Marketplace products** — With an AWS Billing connector, agents can pay AWS Marketplace sellers that accept x402 payments, and they don’t need a crypto wallet. AWS bills the charges to your AWS account, and the charges appear on your AWS bill.
+  **Agentic commerce payments** — Agents can take payments from buyers in `USD` or `EUR` through your Amazon Pay, Stripe, or PayPal account. A payment intent tracks each purchase from create to capture, and the buyer approves it in a widget that AgentCore payments hosts. For more information, see [Accept payments for agentic commerce](payments-agentic-commerce.md).
+  **Endpoint discoverability** — AgentCore payments offers a ready-to-use Coinbase x402 Bazaar MCP server, which exposes 10,000\+ pay-per-use x402 endpoints through the AgentCore Gateway. Developers can browse and search for x402-enabled services and add them as targets in a Gateway via the console or CLI.
+  **Observability** —  End-to-end observability through Amazon CloudWatch provides visibility across the entire payment lifecycle. Vended logs are application logs that AgentCore payments publishes to your CloudWatch log group for every data plane API call. Vended spans are trace records in AWS X-Ray for sampled calls. Use them to monitor transaction success rates, track spending patterns, and diagnose errors.

## Accessing AgentCore payments
<a name="payments-accessing"></a>

You can interact with AWS AgentCore payments by directly invoking the payments service’s public APIs through the AWS CLI, AWS SDKs, AgentCore SDK, and AgentCore CLI.

For agents that pay for resources, use the AgentCore payments skill in the AWS agent toolkit to scaffold your payment resources and add a process payment tool to your agent. At runtime, you can integrate payment processing with supported agent SDK frameworks like Strands Agents and LangGraph.

For agentic commerce payments, call the payment intent operations from your agent’s tools and your checkout backend. Show the buyer approval widget in your web page with the Buyer Approval SDK (`@aws/buyer-approval-sdk-agentcore-payments`). For more information, see [Accept payments for agentic commerce](payments-agentic-commerce.md).

## Related services
<a name="payments-related-services"></a>
+  ** [AgentCore Identity](identity.md) ** - Securely store and federate payment credentials to help implement least permissions principle for access. Your Coinbase API keys, Stripe (Privy) wallet credentials, and payment service provider credentials are stored here as a PaymentCredentialProvider. Payment service provider credentials are an Amazon Pay token, a Stripe restricted key, or a PayPal client ID and client secret.
+  ** [AgentCore Gateway](gateway.md) ** - Connect to paid MCP servers ensuring your agents have secure access to them via AgentCore Gateway. You can also leverage pre-existing integration of Coinbase x402 Bazaar through AgentCore Gateway to discover thousands of existing paid MCP tools.
+  ** [AgentCore Browser](browser-tool.md) ** - AgentCore Browser, together with AgentCore payments, helps you autonomously and securely access paywalled websites that support x402.
+  ** [AgentCore Observability](observability.md) ** - Helps you trace, debug, and monitor AI agents' performance in production environments. AgentCore payments provides metrics and traces for you to observe for your AI agent.