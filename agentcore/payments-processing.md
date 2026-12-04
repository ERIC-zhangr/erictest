

# Pay for APIs and content with stablecoin wallets

With a stablecoin wallet connector (Coinbase CDP or Stripe (Privy)), your agent pays for paid external APIs, MCP servers, and content with microtransactions. After you complete the control plane setup, use the following workflows to create instruments, sessions, and process payments. To accept payments for agentic commerce from buyers instead, see [Accept payments for agentic commerce](payments-agentic-commerce.md).

**Tip**  
You can automate the steps on this page with the AgentCore payments skill in the AWS agent toolkit. The skill is part of the **aws-agents** plugin and lets an AI coding agent create your Payment Manager, connector, and credential provider with the AgentCore CLI, create a payment instrument and session using the AgentCore SDK, and add a process payment tool to your agent. For details, see the [quickstart](payments-getting-started.md) and the [AWS agent toolkit on GitHub](https://github.com/aws/agent-toolkit-for-aws/tree/main).

**Topics**
+ [Create a payment instrument](payments-create-instrument.md)
+ [Fund the wallet and grant agent permissions](payments-fund-wallet.md)
+ [Create a payment session](payments-create-session.md)
+ [Coinbase Bazaar via AgentCore Gateway](payments-connect-bazaar.md)
+ [Process a payment](payments-process-payment.md)
+ [Integrating AgentCore payments with Browser Tool](payments-browser.md)