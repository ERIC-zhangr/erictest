# Manage and troubleshoot Browser automation tool - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/browser-automation-manage-troubleshoot

Use this guide to monitor Browser automation tool runs, manage browser sessions, diagnose failures, and prepare workflows for production.

Browser automation tool is generally available. Some capabilities, including private website access, have separate preview status and availability requirements. Review [supported scenarios and limitations](browser-automation.md#supported-scenarios-and-limitations) before deployment.

## Monitor a run

Use the right view for the question you're investigating:

| Need to see | Use |
| --- | --- |
| What the browser is doing now | **Live View** to observe the active browser session. Treat its URL as sensitive; anyone with access to it might be able to view or interact with the session. |
| What the agent requested and how the tool responded | **Foundry replay and tool-call traces** to review the agent run and browser tool activity. |
| Browser visuals captured for later review | **Playwright Workspace session recording**, when enabled. Session recordings are stored in customer-owned storage. |
| Why a browser action behaved unexpectedly | Browser snapshots, screenshots, console messages, and network-request information, when exposed by the configured tool integration. |

Use Live View during development and human takeover. Use traces and recordings to investigate completed runs without relying only on the agent's final answer. A plausible answer does not prove that the browser tool ran or that an action succeeded.

Important

Prompts, page content, screenshots, recordings, Live View URLs, and traces can contain sensitive data. Limit access and retention, and avoid putting credentials or sensitive page contents in logs or support requests.

For Foundry trace security guidance, see [Restrict access to sensitive content in Foundry traces](../../../observability/how-to/traces-sensitive-content.md). For Playwright Workspace capabilities, see [What is Playwright Workspaces?](https://learn.microsoft.com/en-us/azure/app-testing/playwright-workspaces/overview-what-is-microsoft-playwright-workspaces).

## Manage browser sessions

Keep the browser context consistent throughout a task and release it when the task ends:

1. **Start:** Create a browser session when the workflow needs browser interaction.
2. **Reuse:** Pass the session identifier returned by the tool to subsequent browser operations in the same workflow. Don't expose it or reuse it across users or unrelated runs.
3. **Observe:** Check the page state after navigation and other page-changing actions. Refresh snapshots when controls or content change.
4. **Close:** Close the session after success, cancellation, or failure when the integration exposes explicit session cleanup.
5. **Restart:** If a session is closed, expired, or disconnected, create a new one and resume from a known application state. A previous session might not be recoverable.

Don't run concurrent browser actions against the same session unless the integration explicitly supports it. Review the current [tool reference and limits](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/how-to-playwright-workspaces-remote-mcp#limits-and-current-behavior); service limits and cleanup behavior can vary by integration and change over time.

## Troubleshoot common problems

| Symptom | Check | Recommended action |
| --- | --- | --- |
| **The agent doesn't call BAT** | Confirm the Browser Automation tool or toolbox is attached, enabled, and allowed for the agent. Review the run trace for tool selection. | Name the configured browser tool in the task instructions. Test with one clear, read-only browser task and verify that the trace shows a tool call. |
| **Connection or authorization failure** | Check the Foundry project connection, authentication method, credential status, and the identity's access to the Playwright Workspace. | Correct the connection or grant the required least-privilege workspace access. If a token expired or was revoked, replace it in the connection; don't repeat requests with an invalid credential. |
| **A public site won't load** | Check the URL, site availability, regional or network restrictions, and whether the site blocks automated access or presents a CAPTCHA. | Inspect the current page and browser/network details. Stop if the site requires CAPTCHA or bot verification; BAT doesn't bypass those controls. |
| **A private site won't load** | Confirm private website access is configured for the Playwright Workspace, the workspace can reach the target, and required identity and network permissions are in place. | Follow [private website access setup](https://learn.microsoft.com/en-us/azure/app-testing/playwright-workspaces/how-to-access-private-websites). A URL in the prompt alone doesn't enable private network access. |
| **A sign-in flow is blocked** | Check whether the flow needs user-specific credentials, supported SSO/MFA/OTP, a passkey, or a device-bound requirement. | Use Live View and Take control for supported user sign-in flows. Passkey and Intune-enabled device requirements aren't supported. Don't ask users to paste secrets into prompts. |
| **An element can't be found or an action fails** | The page might have navigated, rerendered, opened a dialog, or changed its controls. | Take a fresh snapshot or find result and use a current target. Handle an open dialog explicitly. Avoid selectors based on generated classes or stale page state. |
| **A browser operation times out** | Message: "The browser operation timed out. Check the current page state before deciding whether to retry." | Inspect the current page. The operation might have completed despite the timeout; verify its effect before retrying. |
| **A browser action times out** | Message: "The browser action timed out before the page was ready for it. Take a snapshot to check the current page state, then decide whether to retry." | Take a fresh snapshot, check page readiness and the target control, and retry only if repeating the action is safe. |
| **Page navigation times out** | Message: "The page did not finish loading in time. Take a snapshot to check the current page state, then decide whether to retry." | Take a snapshot to check whether navigation reached the intended page and whether it is ready. Don't assume the page is unchanged or repeat navigation without checking. |
| **The run is interrupted** | Check whether the browser session is still available and whether the last action changed application state. | Verify before retrying clicks, submissions, uploads, or other non-idempotent actions. If the session is unavailable, create a new session and restart from a known state. |
| **The response is incomplete or too large** | Check whether the page snapshot, screenshot, or returned content exceeded an integration limit. | Request a smaller page region, a focused search, or less output. Use a viewport or element screenshot when a full-page image is unnecessary. |
| **A session is closed or expired** | Check whether the browser session is still available. | Create a new session and restart from a known application state. Don't reuse a closed or expired session identifier. |
| **Model quota is reached** | This error comes from the host, not the browser tool. The message depends on the hosting service. | Review the host's error details and model deployment quota. Follow the host's quota or rate-limit guidance rather than creating another browser session. |
| **Playwright Workspace quota is reached** | The `create_browser_session` tool fails. This condition can currently appear as: "The browser is temporarily unavailable. Try again; if the problem continues, create a new browser session." This message isn't specific to quota exhaustion. | Check workspace quota and active sessions. Close unused sessions and retry session creation only after capacity is available. Repeated creation attempts don't resolve an exhausted quota. |

For service error codes and current operation limits, see the [Playwright Workspaces remote MCP troubleshooting and limits reference](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/how-to-playwright-workspaces-remote-mcp#limits-and-current-behavior). The remote MCP integration and individual capabilities can have their own preview status; don't infer BAT's overall availability from the status of a specific integration path.

## Recover safely

An error or timeout doesn't guarantee that the browser action had no effect. Before retrying:

1. **Observe:** If the session is still active, inspect the current page, dialog, and visible confirmation.
2. **Verify:** Check whether the intended navigation, field update, upload, or submission already occurred.
3. **Decide:** Retry only when the operation is safe to repeat. For consequential actions, ask a person to review or confirm.
4. **Restart if needed:** If the session can't continue, open a new session and return the application to a known state before resuming.
5. **Report clearly:** Tell the user what you verified, what remains uncertain, and whether any action might have completed.

Build recovery into the workflow instructions. Avoid automatic retries for payments, submissions, account changes, or other operations that can create duplicate or irreversible effects.

## Prepare for production

Before deploying a browser workflow:

- **Limit access:** Use the least-privilege identity, approved destinations, and only the browser tools required by the task.
- **Gate consequential actions:** Require explicit human approval before submitting forms or making important changes.
- **Protect data:** Don't expose credentials, Live View URLs, session identifiers, screenshots, traces, or page data in prompts and logs.
- **Plan for changes:** Websites can change without notice. Verify state after important actions and test representative page variations.
- **Bound task duration:** Split long workflows into smaller tasks with explicit completion checks and safe recovery points.
- **Review observability:** Enable only the recording and trace access needed for support and compliance. Follow customer storage, retention, and access policies.
- **Review service constraints:** Check [regional and model support](../../concepts/limits-quotas-regions.md#tool-support-by-region-and-model), [browser tool limits](https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/how-to-playwright-workspaces-remote-mcp#limits-and-current-behavior), and [Playwright Workspaces pricing](https://azure.microsoft.com/pricing/details/app-testing/).

For security considerations, see the [Foundry Agent Service transparency note](../../../responsible-ai/agents/transparency-note.md).