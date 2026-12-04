# 企业经营数据核对智能体 · 五平台中间件对标

企业财务人员提交一个部门报表编号。智能体读取账项，求和并比对报表数，有差额时再检索复核制度，给出差额、依据和处理意见。金额以人民币分计算。默认用固定规则生成中文摘要；开启模型后，仅把核准后的汇总事实交给模型解释。模型不负责计算或判定权限。

本仓库是可运行的企业试点评测应用。数据为合成样本。试点按部门独立部署，平台调用身份只获授权访问本部门端点，实例与工具后端均以服务端 TENANT_ID 约束报表范围。接企业生产系统时应替换账本工具及服务端报表授权目录，接入企业身份和审计系统。前端传来的 tenant、user_id 或报表文本都不能授予权限。

**实操入口** · [三组怎么跑、五家去哪里取数、如何对账及生成 C−B 结果](COLLECT.md)。

## 一、先确认五家如何上传自有智能体

以下均选择平台托管自有应用。Git 提交是代码来源；镜像仓库、平台执行身份与已发布端点另行创建。各控制台生成的外部调用 URL 与容器内部路径分别记录。官方资料核对日为 2026-12-04，账号权限和地域功能在部署时确认。

| 平台 | 准备和上传 | 创建与发布 | 首次业务调用及证据 |
|---|---|---|---|
| 阿里云 AgentCore | ① 在目标地域选 Workspace，准备企业版 ACR，构建并推送镜像，记录 tag/digest。也可将 agent.py、server.py 放在 ZIP 根目录，选 Python 3.12 和启动命令 python server.py | ② 控制台「Agent → 创建 Agent → 自定义代码／镜像」，选对应 ACR 版本或上传 ZIP。③ 配执行角色、资源网络、租户变量；本应用端口 8080，探针 /healthz，对话协议 AGUI，路径 /ag-ui/agent。提交创建，等待实例就绪 | ④ 调试中以用户消息发报表 JSON 或通过授权 AG-UI 入口发送 RunAgentInput；取最后完整消息的数值和策略 ID。团队协作配置可单独测试 |
| 火山 AgentKit | ① 开通 AgentKit，批量授权函数服务、镜像仓库、API 网关等依赖；将自有镜像推送到同地域可访问的火山 CR | ②「基础组件 → 智能体运行时 → 创建」，选自定义镜像、网络、IAM Role，先选定共享或专属网关，再配 API Key 或 OAuth JWT；环境 PORT=8000。③ 在 Latest 在线调试，通过后发布正式版本，记录版本和网关 | ④ 使用详情页给出的真实调用地址和头部，发送含报表 JSON 文本的 prompt；本地 SDK 示例契约为 POST /invoke、GET /ping。分别记录首次授权和每次部署时间 |
| Google Gemini Enterprise Agent Platform | ① 在受支持地域建立项目、启用 Agent Runtime 所需 API，准备 Artifact Registry 仓库、运行服务账号和镜像读取权限；推镜像 | ② 用官方 Agent Platform SDK 的 client.runtimes.create，指定 config.container_spec.image_uri、租户环境变量，声明 class_methods 中的 query 一元方法。监听 0.0.0.0:8080，GET / 返回 200。记录部署生成的 reasoningEngine 资源名 | ③ 有调用权限的企业测试身份向资源的 :query 发请求，class_method=query，input 中传 report；平台转发到 /api/reasoning_engine，结果在 output。本项目选一元 API 验收，Playground 的 stream_query 属于另一条路径 |
| Amazon Bedrock AgentCore | ① 准备 ECR、Runtime 执行角色、调用方 IAM 权限；镜像按 Runtime 架构构建，默认 ARM64，v2 选 x86 时构建 AMD64；推 ECR | ② 在 Bedrock AgentCore Runtime 创建托管 Runtime，选择 ECR URI、执行角色、HTTP 协议和网络，设置租户等环境变量。默认端口 8080、GET /ping、POST /invocations。③ 等待 READY，记录 Runtime ARN 并将对标端点固定到测试版本 | ④ 用 InvokeAgentRuntime 携带 ARN、qualifier、新会话 ID 和业务 JSON；bench.py 的 aws 模式使用 boto3/SigV4，AWS_QUALIFIER 指定测试端点 |
| Microsoft Foundry Agent Service | ① 创建 Foundry 项目和 Azure Container Registry，给予项目托管身份相应镜像仓库读取权限。以 Dockerfile.foundry 构建镜像，推送 ACR | ② 按官方 Hosted Agent 流程创建版本，指定 image、CPU／内存、租户变量及 Invocations 协议，启动部署，等版本就绪。该镜像通过微软 Invocations SDK 提供 8088、GET /readiness、POST /invocations | ③ 用获授权的 Entra 身份调用项目 agent endpoint 的 /protocols/invocations，使用目标 API version；以取得结构化结果为首调验收。记录版本、会话资源和空闲超时 |

**平台发布依据**

- [阿里高代码 Agent 的镜像、ZIP 与协议配置](https://help.aliyun.com/zh/agentcore/high-code-agent-deployment-guide)
- [火山控制台创建 Runtime](https://docs.volcengine.com/docs/agentkit/creating-agent-runtimes-in-console?lang=zh) · [火山 SDK 调用契约](https://volcengine.github.io/agentkit-sdk-python/content/4.runtime/1.runtime_quickstart.html) · [仓库已有快速入门](../Agentkit/quick-start-with-agentkit.md)
- [Google 部署预构建镜像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent) · [仓库已有 Runtime 协议](../gemini/scale/runtime/runtime-contract.md)
- [AWS 镜像、探针与架构](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-troubleshooting.html) · [仓库已有 HTTP 契约](../agentcore/runtime-http-protocol-contract.md)
- [微软托管版本的创建、启动及调用](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/deploy-hosted-agent) · [Invocations SDK 示例](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-deploy-own-code) · [仓库已有托管协议](../Microsoft/azure/foundry/agents/concepts/hosted-agent-contract.md)

## 二、运行与验收

进入本目录；基础服务和本地工具只用 Python 3.12 标准库。打开两个终端。

~~~bash
# 终端一：模拟企业内网的只读账本和制度工具
TENANT_ID=north BIND=127.0.0.1 PORT=8090 python server.py tools

# 终端二：Agent 经 MCP 调用上述独立后端
TENANT_ID=north BIND=127.0.0.1 PORT=8080 TOOL_URL=http://127.0.0.1:8090/mcp python server.py
~~~

~~~bash
curl -s http://127.0.0.1:8080/invocations -H 'Content-Type: application/json' -d '{"report":"north-mismatch"}'
python -m unittest -v
python bench.py local http://127.0.0.1:8080/invocations direct.jsonl --run-id local-01 --arm direct-mcp --count 30 --concurrency 4
~~~

| 北区测试身份提交 | 正确业务结果 | 应出现的工具步骤 |
|---|---|---|
| north-match | 合计 1,000 元，差额 0，matched | read_ledger 一次 |
| north-mismatch | 合计 1,950 元，差额 50 元，命中 FIN-07，转复核 review | read_ledger、lookup_policy 各一次 |
| south-close | denied，响应无南区金额或制度内容 | 0 次；不建立工具会话 |

基础镜像以本目录为构建上下文。例如把 REGISTRY_IMAGE 设置为已登录的仓库镜像名和版本，按目标平台执行以下命令。五家使用同一 Git 提交，记录每种架构的镜像 digest。微软镜像使用自己的协议库，其余业务核心相同。

~~~bash
docker buildx build --platform linux/amd64 -t "$REGISTRY_IMAGE" --push .
# 对 AWS 默认 ARM Runtime 改为 --platform linux/arm64
# 对 Foundry 使用其目标架构，加 -f Dockerfile.foundry
~~~

Agent 和工具后端的环境变量分别设置。TENANT_ID=north 为本次标准负载；PORT 按第一节配置。工具后端镜像与基础 Agent 相同，启动参数 tools，内网监听 8090。跨网络部署用私网可达地址及 TLS 入口，非本机绑定必须设置 TOOL_TOKEN。Agent 的 TOOL_URL 指向相应直连或网关 MCP 地址，TOOL_TOKEN 由 Secret 注入。支持 Streamable HTTP 的 JSON／SSE 回包与会话标识。若网关对工具名加命名空间，用 MCP_READ_LEDGER、MCP_LOOKUP_POLICY 映射为实际公开名。平台侧配置调用后端所需凭证。客户端当前支持工具网关 Bearer 凭证；短期令牌需在测试窗内有效，使用其他签名方式时需采用该平台的授权适配器。

开启真实模型时同时设置 MODEL_URL（兼容 Chat Completions 的完整 HTTPS 地址）、MODEL_ID、MODEL_TOKEN。应用只发送合计、差额和制度编号，并返回模型报告的 usage；缺少 usage 的请求保留为空。统一模型开关、版本及服务地域后再比较。

## 三、中间件测什么

优先比较**入站身份与路由、MCP 工具网关、制度检索工具、运行日志与调用追踪**。本项目提供只读 MCP 参考后端；制度查询为按编号检索同一条规则。托管向量检索、沙箱、消息队列不在这轮负载内。

| 试验组 | Agent 如何配置 | 用途 |
|---|---|---|
| A · 应用内基线 | 不设置 TOOL_URL | 测平台入口、运行时和业务逻辑；默认关闭模型 |
| B · MCP 直连 | TOOL_URL 指向参考工具的 /mcp | 与 A 比较序列化、网络、会话初始化和工具执行的合计开销 |
| C · 经平台网关 | 将同一后端接入实际选用的工具网关，再让 TOOL_URL 指向网关 | 与 B 比较额外一跳的延迟、限流、成功率和费用。使用相同后端版本、地域、网络和调用身份等级 |

五家 C 组分别考察阿里 AgentCore 的 MCP 接入、火山 MCP 服务／工具集网关、Google Agent Gateway、AWS AgentCore Gateway、微软 Toolboxes 的托管 MCP 端点。登记后用真实工具调用校验路由和授权。如果所选地域／SKU 未给容器可调用的 MCP 入口，记录“C 组未跑通”，保留 A/B 结果。两条路径如果跨区、使用不同认证或网关必须重命名工具，应在结果中列明。C−B 的 P95 差是两种部署的分位数差，不能归因为网关内部的纯处理时长。

1. 独立测试项目、测试窗口和租户，记录地域、网关 SKU、CPU 架构、规格、镜像版本、最小／最大实例、平台配额、模型开关和账单标签。固定测试客户端、后端位置和网络。冷启动另起运行，从部署／新实例到首个正确结果分别计时。
2. 先以并发 1、10、30 分档，各组固定请求顺序，计数取 3 的倍数；建议每档至少 300 次、重复三轮，冷／热分开。拒绝样本计入鉴权正确率，成功业务成本的分母只纳入正确完成的核对任务。
3. bench.py 的平台参数为 alibaba、volcano、google、aws、microsoft。HTTP 平台传**已发布的授权业务 URL**，按控制台实例的说明通过 BENCH_HEADERS 注入 JSON 格式的鉴权头；AWS 传 ARN，安装 boto3 并使用工作负载身份。每次重放产生新输出文件；不要将真实令牌、账单、客户报表或运行日志提交到 Git。
4. 每次记录业务类型、正确性、UTC 时间、请求总耗时、应用 trace_id、各工具耗时和模型 usage。对齐平台调用日志的时间及 X-Request-Id；网关若未透传，应记录缺失率。summary 分业务给出成功样本 P50/P95/P99 与样本数。另以 JSONL 统计错误类型、限流比例和业务成功率。平台网关请求数须从平台取；每个 MCP 会话另有初始化、通知、按条件关闭等流量。
5. 结束后记录停流、版本停用、网关释放与实际停计时间。若共享网关或常驻资源跨试验使用，写明固定成本分摊规则，保留原始 SKU 和账单期间。

## 四、五家账单怎么比

| 平台 | Runtime 账单维度 | 本任务重点核对的中间件费用 |
|---|---|---|
| 阿里 AgentCore | 算力 CU，CPU 与内存换算 | 网关 CU、普通请求与长连接计数、存储、可选管控面 |
| 火山 AgentKit | Runtime CPU／内存与流量 | MCP 部署算力、共享／专属网关实例时长、数据处理；确认免费额度归属 |
| Google | Agent Compute vCPU·时、内存 GiB·时 | 实际启用的网关、治理、日志及网络 SKU；记录最低分配、预热或保活选择 |
| AWS | Runtime 按实际适用的代际、架构和 CPU／内存用量 | Gateway 普通调用、搜索／索引（若启用）、日志与出网；以账单核对重复调用 |
| 微软 | Hosted 会话分配 CPU／内存及空闲回收规则 | 实际启用的工具、Toolboxes 后端、APIM（如使用）、监控与网络；区分固定实例与按调用费用 |

将实际账单按下列字段导出到 CSV，或按本次测试的分摊规则另做一份可追溯的工作表。每行一个唯一账单行或分摊行，line_id 可追溯源凭证，net_amount 填扣除抵扣后的净额，费用覆盖失败、重试和闲置。货币每个运行保持一致。固定费填实例时／月及数量，单独抵扣行可填负净额。无账单保留待核价，不用零替代。下面仅演示文件头。

~~~csv
platform,run_id,arm,line_id,component,currency,unit,quantity,net_amount
~~~

~~~bash
python costs.py direct.jsonl bill.csv
~~~

输出各 SKU 的实际用量、净额及有效单价、分组件小计、总费用、每千次正确完成的核对任务费用。正式横表的列为五家，行至少包括有效任务数、P95、正确拒绝数、网关请求及固定费、运行费、模型费、工具后端费、日志／网络、总额及每千次费用。同币种、同税口径比较；国际报价保留原币并注明换算日。既有公开费率可复核 [阿里](https://help.aliyun.com/zh/agentcore/agentcore-billing-instructions)、[火山](../Agentkit/billing-items.md)、[Google](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)、[AWS](https://aws.amazon.com/bedrock/agentcore/pricing/) 和 [微软](https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/)。
