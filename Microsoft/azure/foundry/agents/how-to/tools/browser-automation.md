# Automate browser tasks with Foundry agents - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/browser-automation

Browser automation tool is a generally available (GA) service that lets Microsoft Foundry agents navigate websites, read information, and interact with web applications through a managed remote browser. Powered by Azure Playwright Workspaces, it gives secure, reliable, and isolated browser sessions as part of its managed browser infrastructure. The service is scalable with concurrent browser sessions to meet your agentic needs.

Use the Browser automation tool typically when the application you need has no API or connector, or when its API doesn't cover your task.

[![Screenshot that shows the browser automation tool in the toolbox.](https://learn.microsoft.com/en-us/azure/foundry/agents/media/tools/browser-automation/browser-automation-toolbox.png)](https://learn.microsoft.com/en-us/azure/foundry/agents/media/tools/browser-automation/browser-automation-toolbox.png#lightbox)

Important

The Browser automation tool controls web browsers on your behalf and can take unintended actions. Testing and monitoring are recommended. To learn more, see [Transparency Note for Foundry Agent Service - Microsoft Foundry](../../../responsible-ai/agents/transparency-note.md).

## Use cases

| Scenario | What the agent can do |
| --- | --- |
| **Form filling and third-party integration** | Complete forms and move information between browser-based applications when an API isn't available. |
| **Web research and data extraction** | Navigate websites, filter results, and collect or compare information with source links. |
| **Quality assurance and regression investigation** | Explore end-to-end user flows, reproduce issues, and investigate failures in a browser session. Use Playwright testing for repeatable regression tests with explicit assertions. |
| **Customer support and issue replication** | Re-create a customer journey and gather page context and evidence to help support teams investigate browser-based issues. |
| **Legacy-system automation** | Automate repetitive interactions with internal or vendor portals that don't provide suitable APIs. |
| **Employee and business operations** | Support supervised employee-lifecycle tasks, invoice processing, and other browser-based operational workflows. |

Review supported scenarios and limitations for authentication and network requirements, and require human approval for consequential actions.

## Example browser workflow

The following example illustrates a public-site research task:

| Stage | Example |
| --- | --- |
| User request | "Visit this supplier's public catalog. Find three products matching these requirements, compare their specifications, and include source links." |
| Browser activity | The agent navigates the catalog, inspects product pages, and collects specifications. Follow its progress in Live View. |
| Expected result | A comparison of matching products with links to the pages visited. If fewer than three match, the agent reports what it found. |

## Tool primitives for browser actions

The Browser automation tool exposes a Model Context Protocol (MCP) tool set that's optimized for browser actions.

| Primitives | Supported operations |
| --- | --- |
| Navigate and read | Open URLs, follow links, find content, and inspect page elements. |
| Interact | Enter text, complete forms, select options, handle dialogs, and manage tabs. |
| Upload files | Upload through website controls, within tool limits. |
| Observe and intervene | Watch with Live View and intervene with Take control. |
| Inspect activity | Capture screenshots and inspect console messages and network requests. |
| Extend control | Run JavaScript or Playwright code. Enable these tools only for reviewed scenarios. |

For tool names, parameters, and limits, see the [browser tool reference](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/how-to-playwright-workspaces-remote-mcp#tool-reference).

## Capabilities

Browser automation tool combines browser actions with capabilities for human oversight, secure access, networking, and observability.

### Browser actions and batching

Browser automation tool provides an expanded set of browser tools for navigating pages, reading content, completing forms, managing tabs, and capturing screenshots. For repetitive multistep workflows, agents can batch actions by running a Playwright script instead of making separate tool calls for each action. Code execution tools are opt-in and should be enabled only for reviewed scenarios.

### Live View and Take control

Use Live View to watch an agent's browser session in real time. By using Take control, a person can intervene to complete a sign-in, provide approval, or recover from an unexpected page state. They can then return control to the agent to continue the workflow. See [monitoring a run](browser-automation-manage-troubleshoot.md#monitor-a-run).

### Session recording

Opt in to session recording to replay browser activity for debugging, auditing, and compliance reviews. Recordings are stored in your own storage account, where role-based access control determines who can view them. Foundry replay provides a complementary view of sessions and tool-call traces. See [Manage and troubleshoot](browser-automation-manage-troubleshoot.md).

### Private website access (preview)

Connect a Playwright workspace to your virtual network and a dedicated delegated subnet to let cloud browsers reach privately hosted applications and endpoints. You can apply your subnet's networking policies to control browser egress and define network boundaries. Learn more about [accessing privately hosted websites](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/capabilities/private-website-access).

### Browser proxy (preview)

Bring your own proxy to route cloud-browser traffic through your existing infrastructure. Configure proxy pools and domain-based routing rules to select a proxy for each destination, with priorities determining which rule applies when multiple rules match. Proxy credentials are stored in Azure Key Vault and accessed by using a managed identity. Learn more about [browser proxies](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/capabilities/browser-proxies?tabs=github-copilot-app).

### Profile reuse (preview, coming soon)

Save and reuse browser profiles containing authentication, cookies, and other browser state across sessions. Profile reuse reduces repeated sign-ins and setup for recurring or long-running workflows. The service keeps profiles in encrypted storage, and workspace-level role-based access control governs who can use them.

### Secret management (preview)

Store website credentials in Azure Key Vault and pass them directly to the browser. The Playwright Workspaces remote MCP server retrieves secret values server-side, without exposing them to the model or application code. You can restrict each secret to an allowed list of domains, and rotated Key Vault secrets are picked up automatically. Learn more about [managing credentials with secret stores](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/capabilities/secret-store?tabs=vscode).

### CAPTCHA handling with Web Bot Auth (preview)

Web Bot Auth helps identify legitimate browser automation by cryptographically signing HTTP requests. Participating bot management providers can verify the agent's identity and apply the website owner's access policies. You can register your own bot identity or request Microsoft platform registration through supported providers. Web Bot Auth can reduce CAPTCHA challenges, but it doesn't solve CAPTCHAs or bypass website security controls. See Reduce CAPTCHA challenges with Web Bot Auth.

For tool names, parameters, and limits, see the [browser tool reference](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/how-to-playwright-workspaces-remote-mcp#tool-reference). For setup and runnable samples, choose a quickstart.

## How it works

The Browser automation tool exposes browser operations to a Foundry agent, while Playwright Workspaces provides the managed remote browser. You don't need a local browser or Playwright runtime. You configure access, approvals, and supervision for your application.

1. **Receive a task.** The agent interprets the user's natural-language request and determines whether browser interaction is needed.
2. **Create a session.** The Browser automation tool starts a browser in the connected Playwright workspace. Subsequent operations reuse its browser session ID to maintain the same browser context.
3. **Observe, act, and verify.** The agent inspects page content and controls, then navigates, selects elements, or enters information. It checks the resulting page state and repeats, adapting its actions to the user's goal and page changes.
4. **Finish and close.** The agent reports the outcome, and the session is closed to release browser resources.

Use Live View and browser session data to observe activity and troubleshoot failures.

Use a [Foundry toolbox](../../concepts/toolbox-overview.md) to reuse the Browser automation tool across agents through a managed MCP endpoint.

## Choose your starting point

| Agent type | Use this option when |
| --- | --- |
| **Prompt agent (recommended to start)** | Define instructions, a model, and tools without implementing a custom runtime. |
| **Prompt agent with GitHub Copilot harness** | Run a prompt agent with a Foundry-managed harness, without deploying or operating the harness code yourself. |
| **Hosted agent** | Run custom agent code in a Foundry-hosted runtime. |

For your first run:

1. **Connect:** Configure a Playwright workspace and Browser Automation connection.
2. **Add:** Add Browser automation tool to your agent.
3. **Run:** Submit a task, watch in Live View, and verify the result.

Follow the [quickstart](browser-automation-prompt-agent-quickstart.md) for setup and a runnable example.

## Supported scenarios and limitations

| Supported scenarios | Limitations |
| --- | --- |
| Expanded tools for efficient browser actions | Browser extensions |
| Private VNet injection (preview) | Enterprise scenarios that require an Intune-enabled device or passkey |
| Browser proxies (preview) | Browser profile reuse |
| Live View and Take control for sign-in and MFA |  |
| Secret management with Azure Key Vault (preview) |  |
| Web Bot Auth to reduce CAPTCHA challenges (preview) |  |

### Reduce CAPTCHA challenges with Web Bot Auth (preview)

AI agents that browse the web often run into anti-bot defenses such as CAPTCHA challenges, rate limits, and blocked requests. Sites use these defenses to stop malicious automated traffic, but because they can't reliably tell a legitimate agent from a malicious bot, they often block legitimate agents too. Web Bot Auth addresses this problem by implementing the [IETF](https://datatracker.ietf.org/doc/html/draft-meunier-web-bot-auth-architecture) draft architecture for HTTP Message Signatures for automated traffic.

When you turn on Web Bot Auth for your Playwright workspace, the Browser Automation tool cryptographically signs each browser request with a private key and adds verification headers. Bot management providers verify the signature against a public key directory and apply the access policies that site owners configure. This approach gives legitimate automation a standard, verifiable way to identify itself, while site owners keep control over who gets access. Web Bot Auth doesn't solve CAPTCHAs or bypass site policies. It works with prompt and hosted agents, needs no agent code or connection changes, and has no extra cost.

| Option | How it works | Who registers with providers | Best for |
| --- | --- | --- | --- |
| Microsoft keys (preview) | Requests are signed with a Microsoft-managed platform identity. The platform expects responsible use of bots. | Microsoft, after you complete the [interest form](https://forms.cloud.microsoft/r/feSSnFeQMq) and it is approved. | Getting started without managing provider accounts |
| Customer dedicated keys | A key pair unique to your workspace is created. The private key stays in a Microsoft-managed vault, and the public key directory is hosted at your workspace's directory URL. | You, by submitting your directory URL in each provider's portal. | Organizations that want their own verified bot identity |

Playwright Workspaces and the Browser Automation tool in Foundry support Web Bot Auth with the following bot management providers as part of the Microsoft keys option:

- Cloudflare
- Akamai Technologies
- F5

As we finalize support with additional providers, we will update this article. When you enable Web Bot Auth, your agents can browse websites protected by these services with reduced friction.

For setup instructions, see the [Web Bot Auth documentation for Playwright Workspaces](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/capabilities/captcha-handling).

## Security and reliability

Before production:

- Restrict tools, identities, and destinations to the task's needs.
- Verify application state before retrying: an action might complete despite a timeout.
- Protect Live View URLs, screenshots, traces, and tool-call data. Foundry traces can contain sensitive information, including tool inputs and outputs. To restrict access to sensitive trace content, follow the additional configuration steps in [Restrict access to sensitive content in Microsoft Foundry traces](../../../observability/how-to/traces-sensitive-content.md).
- Review [regional and model support](../../concepts/limits-quotas-regions.md#tool-support-by-region-and-model), [browser session and tool limits](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/how-to-playwright-workspaces-remote-mcp#limits-and-current-behavior), and [Playwright Workspaces pricing](https://azure.microsoft.com/pricing/details/app-testing/). Review feature-specific status under supported scenarios and limitations.

## Transparency note

Browser automation tool carries security risks. Both errors in judgement by the AI and the presence of malicious or confusing instructions on web pages encountered by agents may cause them to execute commands you or others do not intend, which could compromise the security of your or others' browsers, computers, and any accounts to which the browser or AI has access, including personal, financial, or enterprise systems. Testing and monitoring of agents' actions is recommended to reduce risk. [Learn More](../../../responsible-ai/agents/transparency-note.md)