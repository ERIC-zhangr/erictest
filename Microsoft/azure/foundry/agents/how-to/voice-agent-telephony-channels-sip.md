# Connect a voice agent to telephony by using SIP (preview) - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/voice-agent-telephony-channels-sip

Use Session Initiation Protocol (SIP) to connect your existing telephony infrastructure to a Microsoft Foundry voice agent. You can route inbound calls from a SIP trunk or session border controller (SBC) to the agent and place outbound calls through a SIP connection.

Important

Items marked preview in this article are currently in preview. This preview is provided without a service-level agreement, and Microsoft doesn't recommend it for production workloads. Certain features might not be supported or might have constrained capabilities. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/).

Caution

SIP calling isn't currently supported for voice agents in network-isolated projects, such as projects that use virtual network injection or a Foundry resource with public network access disabled.

## Prerequisites

Before you begin, ensure you have:

- A saved voice agent in a Foundry project that passes testing. For outbound calls, publish the agent first. See [Quickstart: Create a voice-based prompt agent](../quickstarts/prompt-voice-agent.md).

Important

SIP inbound connection currently requires a Foundry resource in **East US 2**, **France Central**, **South India**, **Southeast Asia**, **Sweden Central**, or **West US**.

SIP outbound connection currently requires a Foundry resource in **East US 2**, **France Central**, **Southeast Asia**, **Sweden Central**, or **West US**.

- The [Foundry User role](../../concepts/rbac-foundry.md) on the project.

Important

The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.

- Permission to update the agent and its channels, manage project connections, and create or update telephony bindings.
- A SIP trunk or SBC that supports SIP over TLS and, for outbound calls, non-ICE SDES-SRTP (`srtp`).
- The SIP authentication information required by your telephony.

For inbound calling, create a `SipInbound` project connection. For outbound calling, create a `SipOutbound` project connection. Create both connections if your agent needs to receive and place calls.

Store SIP credentials in the project connection. Don't include credentials in binding or call-job requests.

Note

Direct SIP connectivity doesn't require an Azure Communication Services resource, a Teams resource account, a Twilio account, or an Event Grid subscription.

## How SIP calls reach the agent

For inbound calling, the call follows this path:

```text
Caller
  -> telephony provider or enterprise telephony system
  -> SIP trunk or SBC
  -> Foundry SIP endpoint
  -> telephony binding
  -> voice agent
```

When you create a SIP telephony binding, Foundry generates a SIP or SIPS ingress URI. Configure your trunk or SBC to route inbound calls to this URI.

Foundry authenticates the SIP peer through the associated `SipInbound` connection and routes the call to the agent that owns the binding.

For outbound calling, the agent uses a `SipOutbound` project connection to route the call through your telephony infrastructure. An inbound binding isn't required for outbound-only scenarios.

## Set up your interface

Complete the configuration by using the Foundry portal or the REST API.

# [Foundry portal](#tab/portal)
Open your project in the [Foundry portal](https://ai.azure.com).

Use the portal to create SIP project connections and configure inbound SIP calling. To place outbound calls, use the Python SDK or REST API.

# [REST](#tab/rest)
Replace `{projectEndpoint}` with your Foundry project endpoint and `{agentName}` with the name of your voice agent.

Send a Microsoft Entra bearer token with every request:

```http
Authorization: Bearer <access-token>
Foundry-Features: VoiceAgents=V1Preview
```

The examples in this article use `api-version=v1`.

---

## Configure SIP project connections

Create a direction-specific project connection.

| Direction | Connection category | Purpose |
| --- | --- | --- |
| Inbound | `SipInbound` | Authenticates inbound SIP traffic and is referenced by a telephony binding. |
| Outbound | `SipOutbound` | Routes outbound call jobs through a SIP trunk or SBC. |

SIP connections support Digest authentication or source IP access control.

For outbound calling, you can also configure the preferred codec order.

# [Foundry portal](#tab/portal)
1. Open your Foundry project.
2. Open the project connections page.
3. Create a connection with the `SipInbound` or `SipOutbound` category.
4. Select Digest authentication or source IP access control.
5. Enter the requested credentials or source IP ranges.
6. For an outbound connection:
    - Enter the target trunk or SBC address provided by your SIP provider, in the format `<dns-host>[:<port>]`, for example, `sbc.contoso.com:5061`. Don't enter a SIP URI, IP address, path, or URI parameters.
    - Optionally configure the preferred codecs.
7. Save the connection.

Caution

If you use source IP access control, allowing all source IP addresses can expose the SIP endpoint to unwanted traffic. Restrict access to your trunk or SBC egress addresses whenever possible.

# [REST](#tab/rest)
In the project-connection resource, set `authType` to `CustomKeys`.

Use the optional, case-insensitive `metadata.sip_auth_type` property to select the SIP authentication mode. If you omit this property, the connection uses Digest authentication.

### Configure Digest authentication

Set:

```text
metadata.sip_auth_type = digest
```

Enter nonempty credential values for the following fields:

```text
credentials.keys.username
credentials.keys.password
```

### Configure source IP access control

Set:

```text
metadata.sip_auth_type = ip_acl
```

Provide:

```text
credentials.keys.source_cidrs
```

A comma-separated string containing up to 64 IPv4 or IPv6 addresses or CIDR ranges.

For example:

```text
20.51.10.4,20.51.10.0/24,2001:db8::/48
```

Foundry trims each entry and validates its IP address or CIDR syntax.

Caution

An empty `source_cidrs` string allows traffic from all source IP addresses. Use an empty value only when you want unrestricted source access.

Whitespace-only values, empty entries, leading or trailing commas, scoped IPv6 addresses, and IPv4-mapped IPv6 addresses aren't supported.

A credential key named `sip_auth_type` doesn't select the authentication mode. Configure the mode through `metadata.sip_auth_type`.

### Configure outbound codecs

For a `SipOutbound` connection, you can optionally set `metadata.enabled_codecs` to an ordered, comma-separated list.

Supported codecs are:

- `g722`
- `pcmu`
- `pcma`
- `opus`
- `amr-wb`

Codec names are case-insensitive. Empty entries, unknown codecs, and duplicates aren't supported.

If you omit the setting or provide a blank value, the runtime uses:

```text
g722,pcmu,pcma
```

When you update a SIP connection, include its current `target` value to avoid replacing it with a client default.

---

## Configure inbound SIP calling

A SIP telephony binding connects one `SipInbound` project connection to one voice agent. When you create the binding, Foundry generates a SIP or SIPS ingress URI that you configure on your trunk or SBC.

You can optionally add a display label, a display phone number, and inbound caller-number restrictions. The display phone number isn't used as the SIP routing key.

The source IP policy on the `SipInbound` connection and the caller-number restrictions on the binding are independent controls.

# [Foundry portal](#tab/portal)
### Create an inbound SIP binding

1. In the Foundry portal, open **Build** &gt; **Agents**.
2. Select your voice agent.
3. Open **Channels**.
4. Under **Phone numbers**, select **Add a number**.
5. Select **Direct SIP**.
6. Select a compatible `SipInbound` connection.
7. Enter an optional label and display phone number.
8. Optionally configure allowed caller numbers. You can add up to 64 patterns, each up to 256 characters. Patterns must use the supported anchored E.164 syntax with ASCII digits, digit ranges, and bounded quantifiers. Arbitrary regular expressions aren't supported.
9. Review the connection and access restrictions.
10. Create the binding.
11. Copy the generated SIP or SIPS ingress URI.
12. Configure your trunk or SBC to route inbound calls to the ingress URI.

To allow all caller numbers, leave the allowed-caller list empty.

# [REST](#tab/rest)
### Binding properties

A SIP binding supports the following properties:

| Property | Description |
| --- | --- |
| `id` | Service-generated binding identifier. |
| `provider` | Must be `sip`. |
| `connection_name` | Name of the `SipInbound` project connection. |
| `phone_number` | Optional display metadata. It's not used as the SIP routing key. |
| `allowed_calling_numbers` | Optional list of allowed caller numbers or supported E.164 patterns. |
| `label` | Optional display label. |
| `incoming_call_url` | Service-generated SIP or SIPS ingress URI. |

### Create an inbound SIP binding

Send a `POST` request to:

```http
POST {projectEndpoint}/agents/{agentName}/telephony/bindings?api-version=v1
Authorization: Bearer <access-token>
Foundry-Features: VoiceAgents=V1Preview
Content-Type: application/json
```

Use the following request body:

```json
{
  "provider": "sip",
  "connection_name": "my-sip-inbound-connection",
  "phone_number": "+12065550123",
  "label": "Support SIP trunk",
  "allowed_calling_numbers": [
    "+14255550123",
    "^\\+1425[0-9]{7}$"
  ]
}
```

Omit `allowed_calling_numbers`, or send an empty list, to allow all caller numbers.

The service returns `201 Created`, the binding ID, the generated `incoming_call_url`, and an `ETag` header.

Configure your trunk or SBC to route calls to the returned SIP or SIPS URI.

### Update an inbound SIP binding

1. Read the binding to get its current ETag:

    ```http
    GET {projectEndpoint}/agents/{agentName}/telephony/bindings/{bindingId}?api-version=v1
    Authorization: Bearer <access-token>
    Foundry-Features: VoiceAgents=V1Preview
    ```
2. Use `PATCH` with the latest ETag. The following example updates the binding's display label:

    ```http
    PATCH {projectEndpoint}/agents/{agentName}/telephony/bindings/{bindingId}?api-version=v1
    Authorization: Bearer <access-token>
    Foundry-Features: VoiceAgents=V1Preview
    Content-Type: application/merge-patch+json
    If-Match: <etag-from-latest-binding-read>
    
    {
      "label": "Customer support SIP trunk"
    }
    ```

Read the latest ETag before each update. Don't reuse an ETag after the binding changes.

---

## Place outbound calls through SIP

To place an outbound call, create a call job that references a `SipOutbound` project connection. You don't need an inbound telephony binding.

`SipOutbound` connections support IP ACL authentication only. Digest authentication isn't supported. You don't need to specify source IP ranges; an empty IP ACL allows all source IP addresses.

Provide a `SipOutbound` connection name, an authorized E.164 source number, and the recipient's E.164 destination number. Use only destinations that you have permission to call.

Note

Create the `SipOutbound` project connection in the Foundry portal. Use the Python SDK or REST API to create and manage outbound call jobs.

# [Foundry portal](#tab/portal)
This section covers outbound calls through the API. Select **REST** to create and monitor a call job. For Python SDK examples and cancellation, see [Place outbound calls and manage campaigns](voice-agent-outbound-calls.md). You can use a project connection created in the portal without creating an inbound binding.

# [REST](#tab/rest)
### Create an outbound SIP call job

Generate a unique idempotency key between 1 and 256 characters for each new call intent.

Send a `POST` request to the call-jobs endpoint:

```http
POST {projectEndpoint}/agents/{agentName}/telephony_call_jobs?api-version=v1
Authorization: Bearer <access-token>
Foundry-Features: VoiceAgents=V1Preview
Content-Type: application/json
Idempotency-Key: <unique-key>
```

Use the following request body:

```json
{
  "connection_name": "my-sip-outbound-connection",
  "source": {
    "type": "phone_number",
    "value": "+14255550100"
  },
  "destination": {
    "type": "phone_number",
    "value": "+14255550123"
  }
}
```

The call job references the `SipOutbound` connection. Don't repeat SIP credentials, source IP policies, codec preferences, or custom SIP headers in the call-job request.

Add any required agent inputs to `structured_inputs`.

The service returns `202 Accepted` with the job ID and the `Location`, `ETag`, and `Retry-After` headers. Acceptance doesn't mean the recipient answered or the call completed.

If a response is uncertain, retry the equivalent request with the same idempotency key. Using the same key with a different request returns `409 Conflict`.

### Check the call job status

Use the returned job ID or follow the `Location` header:

```http
GET {projectEndpoint}/agents/{agentName}/telephony_call_jobs/{callJobId}?api-version=v1
Authorization: Bearer <access-token>
Foundry-Features: VoiceAgents=V1Preview
```

Poll according to the `Retry-After` interval returned when the job was created.

Inspect `status`, `attempt_count`, and `terminal_reason`.

Terminal statuses are:

- `completed`
- `blocked`
- `expired`
- `failed`
- `cancelled`

---

## Test SIP calling

### Test inbound calling

1. Wait for trunk routing and access-control changes to take effect.
2. Place a call from a controlled caller through your SIP trunk.
3. Confirm that the agent answers.
4. Complete a short conversation.
5. Interrupt the agent while it's speaking.
6. Test an approved tool or knowledge path.
7. Test the expected human-handoff behavior, if configured.
8. End the call.
9. Confirm that monitoring and trace data are available.

Record the following information:

- Test timestamp and time zone.
- Voice-agent name and version.
- `SipInbound` connection name.
- Generated SIP or SIPS ingress URI.
- SIP authentication mode.
- Calling and called numbers.
- Trunk or SBC call identifier.
- Foundry session or trace identifier.

### Test outbound calling

Create a call job for an approved test recipient and record:

- Call-job ID.
- Source and destination numbers.
- Job status.
- Attempt count.
- Terminal reason.
- Trunk or SBC call identifier.

Don't treat `202 Accepted` as confirmation that the call connected.

## Troubleshoot SIP connectivity

### Inbound and trunk connectivity

| Symptom | What to check |
| --- | --- |
| An inbound SIP call is rejected before the agent answers | Confirm that the connection category is `SipInbound`. Check the selected authentication mode. For Digest authentication, verify the username and password. For source IP access control, verify that the observed source IP is allowed. |
| The call reaches Foundry, but the agent doesn't answer | Confirm that the binding belongs to the intended agent, references the correct `SipInbound` connection, and uses the correct SIP or SIPS ingress URI. Verify that the allowed-caller configuration permits the normalized caller number. |
| An outbound job is accepted but doesn't reach the trunk | Confirm that the connection category is `SipOutbound`, the authentication settings are valid, the source number is authorized, and the trunk supports the configured codecs. |
| The outbound destination doesn't ring | Check the job status, attempt count, schedule, and terminal reason. Verify caller authorization, trunk routing, and provider connectivity. |

### REST API requests

| Symptom | What to check |
| --- | --- |
| Outbound creation returns `400 Bad Request` | Check `connection_name`, the E.164 source and destination numbers, required `structured_inputs`, and the idempotency key. |
| Outbound creation returns `409 Conflict` | The idempotency key was used with a different request. Repeat the original request or use a new key for a new call intent. |
| Outbound creation returns a dispatch-not-configured error | Outbound SIP dispatch isn't configured for the service instance. Contact support to confirm availability. An inbound binding doesn't enable outbound dispatch. |
| An update or deletion fails with a precondition error | Read the resource again and retry the request with its latest ETag. |

## Disconnect inbound SIP calling

Disconnecting removes the mapping between the SIP ingress URI and the voice agent. It doesn't delete the SIP project connection or update your trunk configuration.

# [Foundry portal](#tab/portal)
1. Open the voice agent's **Channels** tab.
2. Under **Phone numbers**, open the connected SIP endpoint's actions menu.
3. Select **Disconnect number**.
4. Confirm the operation.
5. Remove or update the corresponding route on your trunk or SBC.

# [REST](#tab/rest)
Read the binding to get its current ETag:

```http
GET {projectEndpoint}/agents/{agentName}/telephony/bindings/{bindingId}?api-version=v1
Authorization: Bearer <access-token>
Foundry-Features: VoiceAgents=V1Preview
```

Delete the binding by using the current ETag:

```http
DELETE {projectEndpoint}/agents/{agentName}/telephony/bindings/{bindingId}?api-version=v1
Authorization: Bearer <access-token>
Foundry-Features: VoiceAgents=V1Preview
If-Match: <etag-from-latest-binding-read>
```

A successful deletion returns `204 No Content`.

After you delete the binding, remove or update the corresponding route on your trunk or SBC.

---

## Security recommendations

- Store SIP Digest credentials only in the Foundry project connection.
- Rotate SIP credentials immediately if they're exposed.
- Restrict source IP addresses when your trunk or SBC uses stable egress addresses.
- Avoid allowing all source IP addresses unless you intend to allow unrestricted source access.
- Use caller-number restrictions when the scenario requires inbound caller filtering.
- Treat caller ID as asserted signaling data, not proof of caller identity.
- Use Microsoft Entra authentication for Foundry API requests.
- Use the latest ETag when updating or deleting a binding through the SDK or REST API.
- Don't persist service-generated callback or media tokens.
- Apply applicable recording, consent, disclosure, retention, and privacy requirements.
- Limit access to traces that contain calling or called numbers.
- Avoid reading sensitive caller information aloud or storing it unnecessarily.