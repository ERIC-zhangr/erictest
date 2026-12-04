本文以 **AIO Sandbox（代码沙箱）和 VeADK（Python）**  为主，面向第一次接触 AgentKit 的新手用户，带您从零跑通“创建沙箱模板 → 在 Agent 中集成沙箱模板 → 调用并验证”的完整操作流程。

## 适用场景

当 Agent 需要在隔离环境中完成代码运行、命令执行或产出中间文件等任务时，推荐使用 AIO Sandbox 类沙箱工具。它的价值在于：让运行环境以“工具”的形式被 Agent 按需调用，并由平台统一管理生命周期与安全隔离。

## **沙箱实例调用机制**

AIO Sandbox 中的代码沙箱工具支持基于会话的智能调度管理：

* **自动创建**：首次使用某个`session_id`调用时，系统会自动创建对应的工具实例。

* **会话复用**：相同`session_id`的多次请求将共享同一个工具实例，保持代码执行的上下文连续性。

* **生命周期**：每个实例默认有效期为 30 分钟，超时后自动销毁，您也可以手动调整实例生命周期时长，详见 [更新生命周期时长](https://www.volcengine.com/docs/agentkit/modify-the-lifecycle-duration-of-a-tool-instance)。

* **隔离性**：不同`session_id`的请求使用独立的沙箱环境，互不干扰。

## 前提条件

在开始操作前，请确保已完成如下全部准备工作，不满足会导致后续操作流程无法完成。

* **基础权限：** 可以登录 [AgentKit 控制台](https://console.volcengine.com/agentkit) 并有权限创建工具。

* **本地 Python 环境：** 建议使用 Python 3.10 及以上版本，并可正常安装依赖。

* 已通过  [VeADK](https://docs.veadk.xyz/productions/veadk/preview)  构建 Agent，并且该 Agent 已发布至 AgentKit 控制台智能体运行时，详细操作可参考 [使用 VeADK 开发并部署智能体](https://docs.volcengine.com/docs/agentkit/agent-development-and-deployment-tutorial?lang=zh)。

* **AK/SK（本地运行需要）：** 已登录平台控制台 [获取 AK/SK](https://www.volcengine.com/docs/api-secret-access-key/access-key-management)，进入 [API 访问密钥](https://console.volcengine.com/iam/keymanage/) 页面，创建并获取 **Access Key ID ** 和 **Secret Access Key。**

* 以下配置为可选配置，根据实际需要选配，选配操作可能涉及费用（如TOS），本文为简便操作本文为简便操作均不配置。

   *  **（可选）TOS**：如果需要使用 TOS 存储沙箱模板数据，请确认：已 [开通对象存储 TOS](https://console.volcengine.com/tos)，待创建沙箱模板的地域创建 TOS Bucket，详细操作可参见 [创建存储桶](https://www.volcengine.com/docs/torch-object-storage/creating-buckets)。

   *  **（可选）日志**：如果需要查看服务的运行日志，请确认已[开通全栈可观测平台](https://console.volcengine.com/observe/dashboard/dashboard?)。

   *  **（可选）VPC**：如需通过私有网络 VPC 进行访问沙箱模板，请确保已开通火山引擎私有网络，并已在待创建沙箱模板的地域创建私有网络、子网。详细操作请参见 [创建私有网络](https://www.volcengine.com/docs/virtual-private-cloud/creating-a-virtual-private-cloud)、[创建子网](https://www.volcengine.com/docs/virtual-private-cloud/creating-asubnet)。

* （可选）已创建网关实例。本文演示操作均以**共享模式**创建沙箱模板。

## 操作步骤

### 步骤一：创建 AIO Sandbox 沙箱模板

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模版”。

3. 单击“创建沙箱模板”按钮，在创建页面参照下表完成参数配置，配置完成后单击“创建”按钮，完成操作。

   > **说明**

   > 本操作演示仅配置必要参数，未提及参数保持默认，全量参数介绍请参见 [创建沙箱模板](https://docs.volcengine.com/docs/agentkit/creating-tools)。

   |参数 |说明 |示例 |
   |---|---|---|
   |**基础配置** |||
   |创建方式<br><br> |选择预置沙箱模板的类型，此处选择**预置模板**、**AIO Sandbox。** <br><br>**AIO Sandbox ** 是 AI Agent 的一体化综合运行环境，包含 Browser、Terminal、Code 运行环境，适配多步骤复杂任务，支持自动根据任务切换运行环境。 |预置模版 / AIO Sandbox |
   |名称 |设置新创建沙箱模板的名称。<br><br>> **注意**<br><br><br><br>* > 同一账号下沙箱模板名称唯一，不可重复。<br><br><br>* > 沙箱模板创建成功后，不支持修改名称。<br> |Sandbox_9dzj1f |
   |**网络配置** |||
   |网络访问 |配置新创建沙箱模版被访问的方式。<br><br><br>* **私网访问**：通过私网访问沙箱模板，安全性更高。下拉选择目标私有网络（VPC）和子网，每个可用区仅支持选择一个子网。<br><br>* **公网访问**：通过公网访问沙箱模板，是默认的访问方式。 |公网访问 |
   |**运行配置** || |
   |云电脑操作 |是否为沙箱实例开启云电脑功能，开启后支持云电脑桌面截图、键鼠输入和应用操作。 |不开启 |
   |实例规格 |配置实例的规格。**此规格是沙箱模板创建成功后，Agent 关联此模板启用的沙箱实例规格，平台会按此规格计费。** <br><br><br>* **计费说明**：计费详情请参见 [计费项](https://docs.volcengine.com/docs/86681/2480915)。如果您的资源用量相对稳定，可按需购买套餐包，详见 [套餐包概述](https://docs.volcengine.com/docs/agentkit/package-overview?lang=zh)。<br><br>* **规格说明**<br><br>   * **vCPU**：2～16核。<br><br>   * **内存**：4～128 GiB。<br><br>   > **注意**<br>   <br><br>   > 配置实例规格时，vCPU 和内存需满足以下比值要求：<br>   <br><br>   * > vCPU值为整数时，比值为1:2、1:4、1:8。<br>   <br><br>   * > vCPU 值为非整数时，比值为1:2、1:4。<br>    |2 vCPU / 8 GiB |
   |磁盘容量 |设置沙箱实例的磁盘容量，当前磁盘暂不收费，仅支持 10～40 GB 的整数，默认 10 GB。 |10 GB |
   |最大实例数 |设置当前沙箱模板下最多可创建沙箱实例的数量。默认可设置 1 ～ 5000 个，具体上限以您当前的实际配额为准。 |500 |
   |预热数量 |设置沙箱模板预热实例的数量。预热是指提前启动并维护空闲实例，创建请求满足兼容条件时优先分配。<br><br><br>* IAM Role 鉴权的 TOS 挂载不支持预热。<br><br>* 取值范围为 **1** 至当前用户配额，设置为 **0 ** 表示关闭预热。<br><br>* **空闲预热实例持续占用计算资源并产生费用**，未创建业务实例不代表没有费用。 |3 |
   |快照 |是否启用快照功能 **。** <br><br><br>* 默认不启用，如果有中间产物需保留/想续接上次状态，建议启用；一次性任务/成本敏感，不建议启用。<br><br>* 启用快照功能后，平台将会在沙箱模板实例到期前自动创建快照，保存实例数据和环境，可用于后续恢复实例。恢复操作详见 [使用快照恢复实例](https://docs.volcengine.com/docs/agentkit/using-snapshots-to-restore-instances)。<br><br>* 开启快照功能后，仅在实例到期前由系统触发快照创建操作，主动删除或异常回收的实例不保留。 |启用 |
   |观测服务 |是否启用观测服务 **。** <br><br>> **注意**<br><br><br>> 观测服务**默认启用**，启用观测服务平台会同时开通 APMPIus 和 TLS 服务，并授权 APMPIus 服务写入日志。服务会产生费用，详见 [日志计费](https://www.volcengine.com/docs/torch-log-service/billing-overview)。<br> |不启用 |
   |**权限与访问控制** ||3 |
   |入站身份认证 |配置沙箱模板托管资源认证信息，用来控制谁可以访问此沙箱模板托管资源。此处配置为 **API Key。** <br><br>> **说明**<br><br><br>> 输入名称后，将自动为沙箱模板创建和绑定 API Key，沙箱模板创建成功后，可在目标沙箱模板详情页查看。<br> |apikey_fqahex2m |

### 步骤二：获取本地环境变量并在 Agent 中集成

此处在通过 VeADK 构建的 Agent 中集成沙箱模板，会先在本地机器上运行示例，因此需要手动配置沙箱模板 ID 与 AK/SK 信息。

1. 在沙箱模板 **Sandbox_9dzj1f ** 的详情页单击右上角“快捷接入”按钮，获取环境变量配置信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_379ce0e85be70e45417b0848533557b3.png)

2. 在火山引擎 [访问控制控制台](https://console.volcengine.com/iam/keymanage) “API 访问密钥”下，单击“创建 Access Key”按钮创建 Access Key，创建成功后复制 Access Key ID（AK）和 Secret Access Key（SK）信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_22a3bea3256a5c7ce4fa604a78f42426.png)

3. 您本地 VeADK 构建的 Agent 项目结构如下所示，需为 Agent 添加 AK/SK 信息和沙箱模板 ID。

   * **项目结构**

      ```Plain Text
      your_project
      ├── __init__.py # 模块导出文件
      ├── .env        # 环境变量文件，需要在这里配置您所需的环境变量信息
      └── agent.py    # Agent 定义文件
      ```

   * **在本地环境设置环境变量**

      1. 在您本地打开终端，执行`source .venv/bin/activate`命令激活虚拟环境。

      2. 输入如下命令设置环境变量，添加 AK/SK 信息，其中`<your_access_key>`、`<your_secret_key>`需替换为实际的 AK/SK 信息。

      > **注意**

      * > 由于 AK/SK 属于高敏感凭据，直接写入`.env`等静态配置文件存在泄露风险，在本地开发环境中配置火山引擎 AK/SK 时，推荐通过终端会话级环境变量导出的方式管理。

      * > 终端会话级环境变量为一次性配置，仅对当前终端窗口生效，关闭终端窗口后重新打开或开启新的终端窗口后，均需重新配置。

      ```Bash
      export VOLCENGINE_ACCESS_KEY=<your_access_key>
      export VOLCENGINE_SECRET_KEY=<your_secret_key>
      ```

      3. 执行命令`cd <Agent项目根目录>`进入 Agent 项目根目录，`<Agent项目根目录>`需替换为您的实际根目录路径。

   * **在** **`.env`中配置环境变量**

      4. 继续在终端窗口执行如下命令，在 **`.env`**文件中添加沙箱模板 ID 和 Region 信息，此命令为信息追加，不会覆盖已有沙箱模板信息。

      ```Bash
      echo "AGENTKIT_TOOL_ID=<tool_id>" >> <Agent项目根目录>/.env
      echo "AGENTKIT_TOOL_REGION=<tool_region>" >> <Agent项目根目录>/.env
      ```

      |参数 |来源 |
      |---|---|
      |<tool_id\> |替换为沙箱模板的 ID 信息，此信息已在上述操作中获取。 |
      |<tool_region\> |替换为沙箱模板所属的 Region，此信息已在上述操作中获取。 |
      |<Agent项目根目录\> |替换为实际 Agent 的项目根目录路径，如`/Users/Doc/personal_assistant`。 |

      4. 执行如下命令，检查信息是否添加成功。

      ```JSON
      cat <Agent项目根目录>/.env
      ```

      **操作结果**：返回信息中已添加沙箱模板信息。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_255e9484af2cc73feeec04fc635bf107.png)

### 步骤三：结果验证

1. 继续在终端窗口执行`veadk web`命令，启动 VeADK Web 界面。

   > **说明**

   > 本文操作前提条件已明确在 [VeADK](https://docs.veadk.xyz/productions/veadk/preview) 构建了 Agent，因此可以直接执行`veadk web`命令启动 VeADK Web 界面，若您还未完成 Agent 构建，直接执行此命令无法启动，请先参考 [使用 VeADK 开发并部署智能体](https://docs.volcengine.com/docs/agentkit/agent-development-and-deployment-tutorial?lang=zh)。

2. 在您的项目所在终端的本地浏览器中输入 VeADK Web 链接，选择目标 Agent 后输入提示词“1加到100等于多少，帮我写Python代码计算”，执行中出现“run_code”表明 Agent 已拉起沙箱实例并在沙箱实例中处理任务。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_39a1d4bcb4b81e6ffba270e7d4fac436.png)

3. 返回运行 veadk web 的终端里按键盘 Ctrl + C，终止进程，然后执行命令`agentkit launch`将本地配置推送到 AgentKit 平台智能体运行时中。

4. 返回 [AgentKit 控制台](https://console.volcengine.com/agentkit)。在沙箱模板 **Sandbox_9dzj1f ** 的“实例管理”页签下可看到沙箱实例已被 Agent 创建和使用。

   > **说明**

   > 本操作在第一步创建沙箱模板时，开启了“快照”功能，如果“实例管理”页签下无实例，可能是因为实例生命周期结束，可在“快照”页签下看到一个实例信息。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_516b6ea3377a70c47ccdcb3b3357a244.png)

## 常见问题排查

当遇到“跑不通”时，建议先按下面顺序排查：

* **环境变量是否缺失：** `AGENTKIT_TOOL_ID`、`VOLCENGINE_ACCESS_KEY`、`VOLCENGINE_SECRET_KEY`是否都已正确设置。

* **地域是否一致：** 追加沙箱模板信息时配置的`<tool_region>`需与实际创建沙箱模板时选择的地域保持一致。

* **AK/SK 是否有权限：** 确认 AK/SK 对应账号有权限访问 AgentKit 相关资源的权限。

* **沙箱模板状态是否可用：** 确认沙箱模板创建成功且未被删除；必要时可在控制台查看沙箱模板状态。
