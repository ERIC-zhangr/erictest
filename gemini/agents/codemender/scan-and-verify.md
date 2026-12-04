---
title: "扫描和验证代码漏洞"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/scan-and-verify?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)中“通用服务条款”部分所载“非正式版产品条款”及[生成式 AI 预览版产品附加条款](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)的约束。正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 非正式版产品处于内部测试和审核的不同阶段。因此，客户应密切监督 CodeMender 的使用，并且不应在无法纠正严重错误的情况下使用 CodeMender。此产品仅供客户进行有限的测试和评估，不得用于商业或生产目的。
>
>
>
>
> 您只能使用 CodeMender 分析：(i) 您拥有或有权使用的源代码，或 (ii) 根据 OSI 批准的许可分发的开源代码。您必须仅出于合法的安全防御目的（而非未经授权的测试、利用或网络攻击）使用此产品，并遵守[《Google Cloud 使用限制政策》](https://cloud.google.com/terms/aup?e=48754805&hl=zh-cn)和[《生成式 AI 使用限制政策》](https://policies.google.com/terms/generative-ai/use-policy?hl=zh-cn)。使用基于 Google Cyber Model、Google Frontier Cyber Model 或 Google Frontier Model 构建的 CodeMender 时，您对这些模型的访问和使用还分别受[《服务专用条款》](https://cloud.google.com/terms/service-terms?hl=zh-cn#1)第 31 条和第 34 条的约束。
>
>
>
>
> 如果客户停用写入和工具执行操作的人工确认（如[配置文件参数](set-up-environment.md#configuration-file)中所述），则客户应根据《服务专用条款》第 20(j) 条（“修改、忽略或停用安全过滤器”）对该修改负责。客户同意不自动绕过或规避需要人工确认的其他响应。

CodeMender 可让您主动扫描代码库中的软件漏洞，并在本地沙盒中执行概念验证 (PoC) 漏洞利用，以确认可利用性并减少假正例。

## 扫描漏洞

如需扫描代码库中的漏洞，请运行 `cm find`。默认情况下，`cm find` 会在目标路径中运行并发的逐文件深度扫描。如需进行更快的单会话扫描，请传递 `--quick` 标志。

扫描特定子目录：

```bash
cm find ./src/auth/
```

对子目录运行更快的单会话快速扫描：

```bash
cm find ./src/auth/ --quick
```

仅扫描子目录中修改过的文件：

```bash
cm find --diff ./src/auth/
```

扫描单个文件：

```bash
cm find ./src/auth/session_manager.py
```

在扫描期间跳过交互式审批提示：

```bash
cm find ./src/auth/ -y
```

如需详细了解默认深度扫描、使用 `--diff` 扫描拉取请求或使用 `--quick` 运行单会话扫描，请参阅 [CodeMender 查找模式](find-modes.md)和[与 CI/CD 集成](integrate-with-cicd.md)。

## 验证漏洞

> **警告：**CodeMender 会执行命令，并可能直接修改主机系统上的文件。默认情况下，这些命令在本地进程级沙盒中运行，并且仅限于您的工作区目录和命令政策。如果您停用沙盒（在 `config.yaml` 中或使用 `--sandbox=false` 标志）或绕过路径或命令边界（使用 `--allow-all-paths` 或 `--allow-all-commands` 标志），请在隔离的虚拟机或容器中运行 CLI，以保护主机系统。

CodeMender 识别出潜在漏洞后，请让其验证可利用性。在验证过程中，CodeMender 会在默认[沙盒](set-up-environment.md#execution-sandboxing)中生成并执行概念验证 (PoC) 漏洞利用，以确认该问题是否确实可被利用。

从 `cm report` 或 `cm find` 的输出中找到 `finding-id`，然后运行：

```bash
cm verify FINDING_ID
```

### 验证标志

以下标志用于配置 `cm verify`：

| 标志 | 默认 | 说明 |
| --- | --- | --- |
| `-c, --context TEXT` | `""` | 传递引导指令或应用领域上下文，以引导智能体（例如 `cm verify FINDING_ID -c "Focus analysis on the multi-tenant session validation path"`）。 |
| `--skip-exploit-verification` | `false` | 在验证代理完成后，将高置信度发现结果标记为已验证，而无需重新运行 PoC 漏洞利用脚本。在验证期间，智能体仍会生成并运行 PoC 漏洞利用。 |
| `--sandbox` | `true` | 明确为此运行启用或停用操作系统级沙盒（例如，`--sandbox=false` 表示停用）。 |
| `--allow-all-paths` | `false` | 停用工作区路径边界检查，以便智能体工具可以访问项目根目录和配置的 `project_paths` 之外的路径（与 `--sandbox=false` 结合使用可访问未装载到沙盒中的主机路径）。 |
| `--allow-all-commands` | `false` | 为此运行停用 `command_policy.yaml` 屏蔽名单强制执行。 |
| `-y, --yes` | `false` | 跳过工具操作和 PoC 漏洞利用执行的交互式确认提示 (`[Y/n]`)。除非您还传递 `--sandbox=false`，否则命令仍会包含在操作系统级沙盒容器 (`exebox`) 中。 |
| `--bypass-warning` | `false` | 跳过在没有操作系统级沙盒或交互式确认提示的情况下在主机上运行命令时显示的警告提示。 |
| `--duration DURATION`（或 `--timeout DURATION`） | `0s`（无限制） | 为验证设置实际执行时长上限（例如 `15m` 或 `30m`）。您还可以在 `config.yaml` 中设置 `CM_DURATION` 环境变量或 `execution.duration`。如果会话在确认可利用性之前达到预算上限而停止，则发现结果会保持 `OPEN`（不会标记为 `DISMISSED`），并且 `cm verify` 会以状态 `50` 退出。 |
