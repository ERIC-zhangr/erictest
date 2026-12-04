# 五个平台怎样跑对照、取数据、核算费用

目标是交付每个平台的三份原始证据：客户端逐次结果、网关及工具日志、云厂商分项账单。先做单平台 B/C 成对实验，再横向看五家。以下命令从本目录运行，Python 3.12。发布 Artifact 和自有 Agent 的前置步骤见 [README](README.md)。

## 1．先登记资源，再开始压测

- 开始前向测试账号管理员取得测试端点调用权、网关日志／指标的只读权限、账单查看／导出权限。Google、AWS 需要事先开通明细账单导出。打开 Runtime 日志和网关访问日志，记录采样率。各方时钟使用 UTC。
- 每次建立一条登记记录：platform、run_id、arm、并发、轮次、账号／项目、地域、Runtime ID 和版本、网关 ID 和 SKU、后端 ID、镜像 digest、模型开关、配额、最小实例、开始和停止 UTC、实际释放时间。推荐每组有独立可归属的资源或项目。用手机能读懂的名字标资源，如 volc-b、volc-c；run_id 是本地编号，云账单一般不会自动生成同名字段。
- 各组使用同样的北区授权身份、模型关闭、同一客户端、同一地域内的同一个工具后端、同样规格、并发和负载；C 组保留原生网关配置或路由截图。跨区、共享额度及采样策略分别注明。若三组共享常驻资源，安排不重叠的计费窗口，并提前约定固定费分摊依据。
- 权限拒绝是应用层测试用例，预期返回业务状态 denied；云平台入站鉴权拒绝（HTTP 401/403）属于测试未通过。本测试不诱发故障或探测第三方端点。

## 2．先在本机拿到第一份真实数据

在三个终端中分别运行下面三行；切换终端前均进入本目录。第一行是模拟账本／制度 MCP 服务，第二行是 A 组，第三行是 B 组。

~~~bash
TENANT_ID=north BIND=127.0.0.1 PORT=8090 python server.py tools
TENANT_ID=north BIND=127.0.0.1 PORT=8081 TOOL_URL= MODEL_URL= python server.py
TENANT_ID=north BIND=127.0.0.1 PORT=8082 TOOL_URL=http://127.0.0.1:8090/mcp MODEL_URL= python server.py
~~~

在第四个终端运行。输出目录要用新名字，脚本会保护已存在的 JSONL。

~~~bash
OUT=$(mktemp -d)
echo "$OUT"
python bench.py local http://127.0.0.1:8081/invocations "$OUT/a.jsonl" --run-id local-a --arm inline --count 30 --concurrency 4 > "$OUT/a-summary.json"
python bench.py local http://127.0.0.1:8082/invocations "$OUT/b.jsonl" --run-id local-b --arm direct-mcp --count 30 --concurrency 4 > "$OUT/b-summary.json"
head -n 1 "$OUT/b.jsonl"
~~~

一轮 30 条按固定顺序发出 10 个相符、10 个差异、10 个越权任务。全部通过时，成功核对为 20，正确拒绝为 10。B 组的工具业务调用为 10×1＋10×2＝30 次。无状态参考后端、无重试且没有额外探测时，还有 20 次 initialize、20 次 notifications/initialized，共 70 个 MCP POST。云网关可能主动发现工具、重试、按连接时长或数据量计量，其账单数量应取网关实际数据。

## 3．把三个实验组接到目标云平台

1. 将工具后端单独部署一次，启动参数 tools，环境 TENANT_ID=north、PORT=8090，设置后端 TOOL_TOKEN；通过平台支持、测试网关可达的 HTTPS 地址提供 /mcp。发布三个相同版本的 Agent，或在互不重叠的窗口切换环境变量并重启就绪。三组的 TENANT_ID=north，关闭 MODEL_URL。
2. **A 组**：Agent 不设置 TOOL_URL。**B 组**：TOOL_URL 为后端 HTTPS 地址，TOOL_TOKEN 为后端所需凭证。**C 组**：将同一后端注册到平台工具网关；显式代理时 TOOL_URL 改为托管 MCP 地址，TOOL_TOKEN 改为网关的入站令牌。网关另配访问后端的凭证。若平台采用出站策略透明转发，保留目标 URL，切换对应策略并用网关命中日志验明路径。bench 的 --arm 只给实验贴标签，不切换网络。
3. 在平台做工具发现，抄下准确的两个工具名；如有前缀，将 MCP_READ_LEDGER、MCP_LOOKUP_POLICY 配成实际对外名字，并用 C 组先实际执行一笔 north-mismatch。若网关将带前缀的工具名原样送到后端，要先完成后端名称映射并重新验收。留存网关收到请求、转发目标以及工具后端收到请求的同窗记录。不能证明经过网关时，标“C 路径未验证”，不进入跨平台排名。
4. 程序的工具出站支持 MCP Streamable HTTP 与 Bearer；选其他签名机制时需要相应身份适配。BENCH_HEADERS 是**压测客户端调用 Agent** 的头，TOOL_TOKEN 是**Agent 调工具**的凭证，两者分开配置。按厂商调用示例设置头名和令牌，在测试窗口前刷新，凭证不写入采集目录。

| 平台 / bench 参数 | C 组具体接入与核实 | 压测端点从哪里取 |
|---|---|---|
| 阿里 / alibaba | Workspace → 工具管理 → 创建 MCP 工具 → 连接已有远程 MCP 服务，录入后端地址、认证并核对工具清单。核实当前地域对自带代码开放的实际代理入口和接入凭证。[官方步骤](https://help.aliyun.com/zh/agentcore/create-mcp-tool) | 使用已授权的 AG-UI 调用入口，每次请求应有 RUN_FINISHED。 |
| 火山 / volcano | 在 AgentKit 网关中接入已有 MCP Server，提供网关可达的 Streamable HTTP 后端，核对工具并测试；记录共享／专属网关及 ID。部分接入方式限制直接使用私网 IP，按官方网络接入方式配置。[官方步骤](https://docs.volcengine.com/docs/agentkit/Integrating_existing_MCP_Servers_into_AgentKit_Gateway?lang=zh) | Runtime → 已发布版本 → 调用示例，复制完整 URL 和入站认证头。 |
| Google / google | 采用 Agent-to-Anywhere 出站治理路径，登记远程工具、绑定工作负载身份与出站策略；用单笔核对验证网关确实处理到外部 MCP 的流量。记录端点或生效策略。[官方说明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview) | 已部署 reasoningEngine 的完整 :query URL；按有权限身份注入访问令牌。 |
| AWS / aws | 建 AgentCore Gateway，将现有 MCP Server 加为 Target，设入站及出站授权，刷新工具并验证公开名；本客户端 C 组使用可用的 Bearer 入站方案。[官方步骤](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-target-MCPservers.html) | 传 Runtime ARN，通过 boto3 凭证链签名。指定 AWS_REGION 或 AWS_DEFAULT_REGION、AWS_QUALIFIER；每组绑定实际测试端点，使用 boto3 支持的地域配置。 |
| 微软 / microsoft | 在 Foundry 项目建立 Toolbox，连接现有 MCP 工具并发布默认版本；让 Hosted Agent 调托管 Toolbox MCP 端点。记录版本、连接身份和两工具的名字。[官方步骤](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent) | 传项目下带 /endpoint/protocols/invocations 和适用 api-version 的完整 URL，用 Entra 令牌调用。 |

## 4．云上发任务，留住成功和失败的原始记录

以下以火山为例。先把 B_ENDPOINT、C_ENDPOINT 和 BENCH_HEADERS 设置为当前账号控制台所示的实际值；若两个端点各自有 Key，分别在调用前切换。其他平台换第一列标识和端点；AWS 安装 boto3，通过 AWS 凭证链调用。两组同参数，文件写在运行机上。

~~~bash
OUT=$(mktemp -d)
python bench.py volcano "$B_ENDPOINT" "$OUT/b.jsonl" --run-id volc-b-r1 --arm direct-mcp --count 300 --concurrency 10 > "$OUT/b-summary.json"
python bench.py volcano "$C_ENDPOINT" "$OUT/c.jsonl" --run-id volc-c-r1 --arm gateway-mcp --count 300 --concurrency 10 > "$OUT/c-summary.json"
python compare.py "$OUT/b.jsonl" "$OUT/c.jsonl" > "$OUT/compare.json"
~~~

- 正式测试建议每个平台每一并发档分别跑 3 轮；分档 1、10、30，轮次间交替 B/C 顺序。A 组同命令改平台端点和 --arm inline。首次部署、冷实例、预热及正式样本各用单独的 run_id，记录请求总数是否达到预定数。bench 返回非零时检查错误行，保留完整结果。
- JSONL 一行就是一次客户端尝试。started_utc、attempt_id、report、seq、ms、correct、status、spans、usage 是主要字段。ms 为客户端端到端耗时；span.ms 为应用内相应步骤耗时。端点未返回时，客户端仍保留 attempt_id、错误类型、可取得的 HTTP 状态。单笔方法级原始时长不等于网关自身服务时间。
- 用差异任务的一条 attempt_id 在 Runtime 应用日志中查询同名值：应用结构化日志字段为 trace_id，再在网关记录和工具日志 event=mcp_received 中追踪。后端按 X-Request-Id 关联；网关丢弃或改写它时，保留平台原生请求 ID、资源 ID、方法、UTC 时间窗；无法唯一对应就标“仅窗口级”，不强行逐条匹配。该 UUID 是应用关联号，平台原生 Trace ID 可能不同。
- compare.json 给 B/C 两组分别列提交量、可核对业务量、成功核对数、应拒绝数／正确拒绝数、非预期结果、错误分布、成功样本各任务和步骤的 P50/P95/P99；gateway_minus_direct 是 C−B。比较前另核对同镜像、同地域、同规格和同后端。失败样本耗时保留在 JSONL，应同时披露失败率以避免只看成功路径。

## 5．分别去五家取哪两份云侧数据

菜单名可能随语言、地域或权限变化。优先按测试 ID、地域和 UTC 窗口筛选；单独开通的依赖资源应在对应云产品中补取。

| 平台 | 拿性能、错误、网关调用证据 | 拿实际用量与费用 |
|---|---|---|
| 阿里 | AgentCore 选 Workspace → 观测大盘 → Agent 应用观测；看调用量、耗时及异常，查运行日志中应用 UUID。网关侧按实际使用的网关资源另取访问日志或指标。[观测说明](https://help.aliyun.com/zh/agentcore/agent-application-observation) | 费用与成本 → 账单管理 → 账单详情 → 明细账单，筛选账期、产品、实例、计费项并导出。分列算力 CU、网关 CU、存储及 CDT 出网。[账单导出](https://help.aliyun.com/zh/user-center/billing-details) |
| 火山 | 预先开启 AgentKit 观测；在 Trace 页面选中记录导出。用 APMPlus／TLS 查看 Runtime 与工具错误，再取测试网关请求量、限流和实例用量。[Trace 导出](https://docs.volcengine.com/docs/agentkit/Observability_FAQ?lang=en) | AgentKit 费用明细或费用中心的账单，按资源和计费项导出。留意 Runtime 和 MCP 两套网关及 APMPlus、TLS 等关联产品。[费用导出](https://docs.volcengine.com/docs/agentkit/view-cost-details?lang=zh) |
| Google | Cloud Logging → Logs Explorer，资源类型选 Agent Platform Reasoning Engine；按项目、资源和时间窗过滤，查应用 UUID。已配置云追踪时查看 Cloud Trace；C 组另取 Agent Gateway 命中日志。[Runtime 日志](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging) | Cloud Billing → Billing export，启用 Detailed usage cost 到 BigQuery。用测试项目、usage_start_time、SKU、资源或标签筛选；取 usage、cost、currency 和 credits，避免重复抵扣。[账单表说明](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-tables) |
| AWS | CloudWatch → Logs Insights，分别选 Runtime 日志组和 Gateway 已配置的 APPLICATION_LOGS 目标，按 UTC 查。若选 CloudWatch 默认网关日志组，名称含 gateway_id。同步取网关调用量、耗时与错误指标。[网关指标及日志](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability-gateway-metrics.html) | Billing and Cost Management → Data Exports → CUR 2.0；设小时粒度、包含资源 ID、导出至 S3。按用量账号、地域、时间、usage type、operation 筛选可归属费用。记录没暴露资源 ID 的项目。[CUR 导出](https://docs.aws.amazon.com/cur/latest/userguide/data-exports-migrate-two.html) |
| 微软 | 在连接的 Application Insights → Logs 或 Transaction search 中按 Hosted Agent 版本、时间、应用 UUID 查；Toolbox／实际启用的 APIM 用对应日志对照。保留端点调用与网关调用的各自样本。[托管观测设置](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/deploy-hosted-agent) | Azure Cost Management → Cost analysis，选测试订阅／资源组，按 Resource、Meter、Tag 筛选；在 Exports 导出 Actual cost。Hosted 计算、工具依赖、监控和网络分别归集。[费用与导出](https://learn.microsoft.com/en-us/azure/foundry/how-to/analyze-costs-cost-management) |

## 6．账单落表后算出每千次费用

保留原始导出，再生成 bill.csv。每个独占账单行只归入一个实验；跨组资源按已登记的资源小时、可归属请求量等依据拆分，保留原行号和比例。分摊明细合计要等于原净额。没有出账、缺少读权限、只有刊例价时标“待出账／待归属”；已确认的免费额度才记净额 0。币种、税、抵扣口径须一致。

| CSV 字段 | 从哪里填 |
|---|---|
| platform、run_id、arm | 用实验登记表把厂商资源、版本和时间窗关联回 JSONL，拼写与压测命令一致 |
| line_id、component | 厂商原明细行号或可复核唯一索引；共享分摊增加后缀。component 统一为 runtime、gateway、tool_backend、model、logging、network 等 |
| currency、unit、quantity | 从原明细取币种、计量单位和计费用量；原生单位如 CU、次、GB、实例小时分别保留 |
| net_amount | 该行在同税费和抵扣口径下的净额；若折扣以负数独立列示，避免与已扣后的净额重复相加 |

以下两行**只演示格式和计算，不代表厂商价格**。若同一批还有日志或网关固定费，应继续加行。正式执行用真实导出替换示例。

~~~csv
platform,run_id,arm,line_id,component,currency,unit,quantity,net_amount
volcano,volc-b-r1,direct-mcp,example-B,runtime,CNY,h,1,0.50
volcano,volc-c-r1,gateway-mcp,example-C,runtime,CNY,h,1,0.70
~~~

~~~bash
python costs.py "$OUT/b.jsonl" bill.csv > "$OUT/b-cost.json"
python costs.py "$OUT/c.jsonl" bill.csv > "$OUT/c-cost.json"
python compare.py "$OUT/b.jsonl" "$OUT/c.jsonl" --bill bill.csv > "$OUT/compare-with-cost.json"
~~~

**最终横表每个平台交一行。** 填并发／轮次、B/C 成功核对数、正确拒绝率、两次工具任务的 B/C P95、C−B 毫秒数、业务失败率差（百分点）、原生网关计费请求／CU、网关净额、全成本每千次差额、币种和证据文件名。每千次成功核对成本＝本组所有归属净费用÷正确完成的核对数×1,000。C−B 是整个部署路径的观察差额；网关自身收费取账单 gateway 分项。只有账号级账单、归属不明时，仍可以提交性能结论，费用单列待确认。
