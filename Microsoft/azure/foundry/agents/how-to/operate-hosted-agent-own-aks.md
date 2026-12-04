# Operate BYO-AKS hosted agents in Microsoft Foundry - Microsoft Foundry | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/operate-hosted-agent-own-aks

When you run Microsoft Foundry hosted agents on your own Azure Kubernetes Service (AKS) cluster, you operate the cluster while Foundry manages its platform components and agent lifecycle.

This guide helps you understand the shared operating model and assess the impact of sharing a cluster with other workloads. It also covers planning for concurrent sessions, improving session performance, and planning Foundry extension upgrades.

## Understand the shared operating model

Foundry manages the agent platform and its workloads in dedicated namespaces. You provide a compatible cluster with enough capacity for those workloads and control access to your infrastructure and data.

| Area | Foundry responsibility | Customer responsibility | Healthy outcome |
| --- | --- | --- | --- |
| Agent platform and managed components | Install, operate, patch, and upgrade Foundry-managed components. Manage agent resources and sessions. | Grant the required permissions and allow supported components to run. Don't modify or remove Foundry-managed resources. | The Foundry integration remains healthy and compatible with the cluster. |
| Sessions and isolation | Schedule a sandbox per session, enforce Kata microVM isolation, and manage session lifecycle, routing, and persistence. | Maintain enough capacity in eligible node pools and use policies compatible with the supported cluster profile. | Sessions start, run, resume, and stop within the approved boundary. |
| AKS cluster and nodes | Publish and validate the supported cluster profile. Report compatibility and capacity failures. | Provision, secure, patch, upgrade, and operate the cluster and its node pools. | Foundry workloads can run on supported nodes with available capacity. |
| Identity and access | Create a dedicated Foundry-managed identity for each agent and separate platform identities by purpose. | Grant agent identities access to approved tools and data. Govern customer identities and role assignments. | Agent access remains separate from infrastructure management permissions. |
| Networking | Document required network traffic, authenticate inbound service requests, manage Foundry routing, and apply network policy to Foundry workloads. | Configure network policies, network security groups, firewalls, DNS, routes, and private endpoints to permit approved traffic. | Foundry and its dependencies can communicate through approved network paths. |
| Data and observability | Manage session persistence within service limits and route Foundry telemetry. | Manage storage policies, Application Insights settings, AKS monitoring, retention, and access. | Session data and telemetry stay within the configured project and infrastructure boundaries. |

## Assess the impact of sharing an AKS cluster

When you run Foundry on a cluster that already hosts other workloads, evaluate the impact in both directions. Foundry manages only its own components and agents, but workloads can still compete for capacity. Your cluster policies also determine which operations are allowed on Foundry-managed workloads.

### How Foundry affects your existing workloads

Foundry manages its components and agents in dedicated namespaces. It doesn't manage your existing workloads, and the network allowances it requires apply only to Foundry traffic, such as emitting platform telemetry, governing agent-to-agent calls, and blocking undesired traffic to Foundry-managed components. Review any changes to shared network controls to make sure your existing workloads retain the access they need.

Dedicated namespaces separate what Foundry manages. If Foundry sessions and your existing workloads share a node pool, they still draw from the same capacity. Include peak agent demand when sizing shared pools so your existing workloads have enough capacity.

### How existing workloads and cluster governance affect Foundry

Existing workloads that share eligible node pools reduce the capacity available to Foundry sessions. When you plan for concurrent sessions, account for CPU reserved for those workloads before estimating how many sessions can run.

#### Review policies and tools that modify Foundry-managed pods

Foundry generally respects cluster policies. A policy or tool that changes a Foundry-managed pod's configuration, runtime state, or network behavior can interfere with Foundry's management of that pod. Review which policies and tools apply to those pods and avoid the following changes:

- Injecting a sidecar through an admission webhook or service mesh.
- Rewriting container startup commands, environment variables, resource settings, or volume mounts.
- Intercepting or rewriting pod traffic through node-level agents.
- Evicting or restarting Foundry-managed pods.

#### Observe Foundry-managed pods without modifying them

Read pod status, configuration, and logs. You can also scan images or the runtime environment without changing pods, and use node telemetry to observe runtime metrics.

A read-only sidecar can still be intrusive: injecting it typically changes the pod configuration. Before deploying a sidecar, confirm that the deployment leaves the Foundry-managed pod configuration unchanged and neither intercepts nor alters application traffic. If the deployment doesn't meet both conditions, avoid it.

## Plan for concurrent sessions

In general, you can reach your desired concurrent session count by provisioning sufficient node pool capacity dedicated to Foundry agents.

Start with your peak concurrent-session target and the CPU configured for each session. When estimating capacity, calculate the number of sessions that can fit on each individual node, rather than dividing the aggregate available CPU across the entire node pool.

This is important because Kubernetes schedules each session onto a single eligible node. Unused CPU capacity spread across multiple nodes cannot be combined to accommodate a session that requires more CPU than any individual node has available.

### Estimate session capacity

For a node pool with nodes of the same VM size, count only the nodes eligible to run Foundry agent sessions. Express CPU inputs in cores.

| Input | Meaning |
| --- | --- |
| `N` | Number of nodes eligible to run sessions. |
| `C` | Total CPU cores per node. |
| `X` | CPU reserved for AKS platform overhead per node (0.18 cores). |
| `Y` | CPU reserved for Foundry components per node (0.85 cores). |
| `W` | CPU capacity reserved for other workloads per node. |
| `S` | CPU cores configured per session. |

First, calculate the CPU capacity available for agent sessions on each node:

```text
available CPU per node = max(0, C - X - Y - W)
```

Then calculate the maximum number of sessions that can fit on a single node:

```text
sessions per node = floor(available CPU per node / S)
```

Finally, multiply by the number of eligible nodes:

```text
total concurrent sessions = N * sessions per node
```

For the current BYO-AKS configuration, each node reserves approximately:

- 0.18 CPU cores (180m) for AKS platform overhead.
- 0.85 CPU cores (850m) for Foundry components.
- 1.03 CPU cores (1030m) in total.

Therefore, the calculation can be simplified to:

```text
sessions per node = max(0, floor((C - 1.03 - W) / S))
total concurrent sessions = N * sessions per node
```

Count each reservation only once, and use a positive value for the session CPU configuration (S).

### Reference: Estimated sessions per node

The following table shows the estimated number of concurrent sessions supported by common Azure VM sizes.

These estimates assume:

- Each node reserves 180m CPU for AKS and 850m CPU for BYOAKS components.
- No additional CPU is reserved for other workloads (W = 0).
- All remaining CPU is available for Foundry agent sessions.

| Node VM size | Total CPU cores | Available CPU cores | 0.5 CPU / 1 GiB | 1 CPU / 2 GiB | 2 CPU / 4 GiB |
| --- | --- | --- | --- | --- | --- |
| `E8s_v5` | 8 | 6.97 | 13 | 6 | 3 |
| `E16s_v5` | 16 | 14.97 | 29 | 14 | 7 |
| `E32s_v5` | 32 | 30.97 | 61 | 30 | 15 |

Note

These estimates are based on CPU capacity only. Actual session capacity might be lower due to memory availability, Kubernetes scheduling constraints, and other resource requirements.

### Example - Planning node capacity for 200 concurrent sessions

Suppose your target is to support 200 concurrent sessions, with each session configured to use 1 CPU core.

You plan to use E16s\_v5 nodes, each providing 16 CPU cores.

First, calculate the capacity per node:

```text
Available CPU per node = 16 - 0.18 - 0.85 = 14.97 cores
Sessions per node = floor(14.97 / 1) = 14
```

Next, calculate the number of nodes required:

```text
Required nodes = ceil(200 / 14) = 15
```

**Result:** You need at least 15 E16s\_v5 nodes to support 200 concurrent sessions, assuming no additional workload reservations or scheduling constraints.

### Additional considerations

The calculation above provides a CPU-based capacity estimate. Actual concurrent-session capacity may also depend on:

- **Subscription-level concurrent session quota:** Concurrent sessions are subject to a subscription-level quota enforced per region. This quota is shared across all Foundry accounts and projects within the same subscription and region, including both ADC and BYO AKS sessions. Exceeding the quota results in an HTTP 429 error, even if sufficient AKS capacity is available.
- **Memory availability:** Each node must have sufficient allocatable memory to accommodate the sessions.
- **Kubernetes scheduling:** Sessions must fit on individual eligible nodes, subject to resource requests, placement rules, and other scheduling constraints.
- **Other workloads:** CPU reserved for additional workloads reduces the capacity available for agent sessions.
- **Operational headroom:** Consider provisioning additional capacity to accommodate workload fluctuations, node maintenance, and unexpected resource consumption.

For production workloads, use the calculated capacity as a planning baseline and validate it through load testing.

## Assess and improve session performance

Benchmark a representative workload at your target concurrency before changing the cluster. Measure session startup and resume times separately from end-to-end request latency so you can tell whether session provisioning or request handling needs attention. Some recommendations that can help on improving session performance:

- Try a newer [AKS long-term support (LTS) version](https://learn.microsoft.com/en-us/azure/aks/long-term-support). Confirm that it meets the Foundry cluster profile. Compare the same workload before and after the upgrade instead of assuming a newer version improves latency.
- If session startup remains a bottleneck, you may choose to onboard the Foundry-provided warm pool by raising a support ticket.

## Plan Foundry extension upgrades

Plan Foundry extension upgrades separately from AKS cluster upgrades. For each upgrade, assess the potential effect on running Foundry agent sessions and on other workloads that share the cluster.

| Extension version | Upgrade behavior | What you need to do |
| --- | --- | --- |
| Minor | Automatic by default. Minor upgrades are designed to avoid downtime and don't trigger an email notification to you. | No action is required if automatic upgrades are enabled. If you untick the "auto upgrade" on the Foundry extension explicitly via the general AKS extension configuration, check the installed extension version from the command line and upgrade on demand. |
| Major | A major release triggers an email notification. The upgrade is manual and might interrupt running workloads. | Choose a maintenance window, assess the impact on both sets of workloads, and apply the extension upgrade on your schedule. |

Note

If an API response reports that the installed extension version is too old, follow the upgrade guidance in the response before retrying. This can apply to an outdated minor or major version.