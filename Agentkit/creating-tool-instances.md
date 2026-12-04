当您希望基于沙箱模版启动一个可实际使用的运行环境时，可以创建 AgentKit 沙箱实例，即为沙箱模板初始化一个用于跟踪状态、保存上下文的会话实例，支撑连贯的多轮操作。本文介绍如何创建 AgentKit 沙箱实例。

> **注意**

* > **方式说明**：本文介绍在控制台手动创建沙箱实例操作，如果您的 Agent 集成了沙箱模板，在使用沙箱处理任务时会自动创建并拉起沙箱实例。

* > **类型说明**：本文创建的是 AgentKit 沙箱实例，**暂不支持在控制台手动创建 E2B 沙箱实例**。如需创建 E2B 沙箱实例，您可 [创建 E2B API Key](https://docs.volcengine.com/docs/agentkit/create-manage-e2b-api-key?lang=zh)，并为沙箱模板开启 [E2B 协议兼容](https://docs.volcengine.com/docs/agentkit/update-e2b-config?lang=zh)，使用 E2B CLI 或 OpenAPI 创建。

* > **费用提醒**：创建沙箱实例后，系统将按实例实际运行时长收取 CPU 费和内存费，实例运行期间持续产生费用；如果同时产生公网下行流量，还将额外收取公网流量费。详细计费规则请参见 [**计费说明**](https://docs.volcengine.com/docs/agentkit/Billing_items?lang=zh#bXVZPstX)。

## 前提条件

已 [创建沙箱模板](https://www.volcengine.com/docs/86681/1847934)。

## 使用限制

单个沙箱实例的最大并发数量为 **5**。如需提升配额，请前往 [配额中心](https://console.volcengine.com/quota/ProductList/inParameterList?ProviderCode=ecs)申请。

## 操作步骤

### 创建沙箱实例

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“沙箱模板”。

3. 在“沙箱模板”列表，单击目标模板名称。

4. 在“实例管理 \> AgentKit 实例”区域，单击“创建实例”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_855661b8099cada8ca2216fd012c25a3.png)

5. 在弹出的对话框中，设置**执行时长、会话信息** **，添加 TOS 挂载（可选）、添加 EFS 挂载（可选）**  **。**

   |配置项 |说明 |
   |---|---|
   |执行时长 |沙箱实例的生命周期。<br><br><br>* 取值范围： 60 秒 ~ 86400 秒（24 小时）。<br><br>* 默认值： 1 小时（3600 秒）。<br><br><br>> **注意**<br><br><br>> 沙箱实例生命周期指的是沙箱实例从创建到自动销毁的存活时间，**在此期间根据沙箱实例的配置，持续收取费用**，详见 [**计费说明**](https://docs.volcengine.com/docs/agentkit/Billing_items?lang=zh#bXVZPstX)。<br> |
   |会话信息 |用户会话信息。 |
   |TOS 挂载（可选） |为沙箱实例添加 TOS 挂载点，作为访问 TOS 的配置入口。<br><br><br>* **沙箱模板状态**<br><br>   * **沙箱模板已启用 TOS 挂载**<br><br>      无需额外配置，创建实例时将自动继承工具的存储配置。如需单独指定 Bucket 子目录，可单击“添加 TOS 挂载点”，选择本地目录和配置 Bucket 子目录。<br><br>   * **沙箱模板未配置 TOS 挂载**<br><br>      * 如需挂载 TOS，请先为工具 [启用 TOS 挂载](https://www.volcengine.com/docs/86681/2205081) 功能，再在创建实例时添加 TOS 挂载。<br><br>* **配置参数**<br><br>   * **本地目录**：指定待挂载的沙箱模板实例本地目录（如`/home/app`），仅可选择沙箱模板已配置的本地目录。<br><br>   * **Bucket**：固定为本地目录下已有 Bucket。<br><br>   * **Bucket 子目录**：指定 Bucket 的子目录（如`tmp/abc`），若不指定或指定的子目录不存，系统将自动创建。 |
   |EFS 挂载（可选） |为沙箱实例添加 EFS 挂载点，作为沙箱实例访问 [弹性文件存储（EFS）](https://docs.volcengine.com/docs/elastic-file-storage/what-is-elastic-file-storage-efs?lang=zh)的配置入口。<br><br><br>* **配置参数**：<br><br>   * **文件空间名称**：持久化存储空间的唯一标识，建议有业务含义、便于辨认，例如`shentang-shared`、`user-a-workspace`。<br><br>   * **本地挂载路径**：指定在沙箱内的挂载路径（如 `/home/data`）及读写权限。<br><br>* **功能特点**<br><br>   * **持久化**：数据独立于沙箱实例生命周期保存，实例销毁/重建后数据不丢失。<br><br>   * **共享**：多个沙箱实例挂载同一文件系统，可并发读写同一份数据。<br><br>   * **标准文件语义**：兼容 POSIX，支持随机读写、目录结构和文件权限，现有代码无需改造。<br><br>   * **用户级隔离**：可通过独立文件系统或接入点（子目录+权限）为不同用户划分互不可见的存储空间。 |

6. 单击“确定”按钮，创建完成后可在实例管理页签查看实例信息。

   创建成功后，您可以单击 “Terminal ”，进入 Web Terminal 页面，实时查看实例运行日志、命令执行输出、程序运行状态、调试信息及业务相关实时数据。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d0ed8f1d89d74a38c94add7bca95c623.png)

### 人工调试沙箱实例

1. 在控制台沙箱模板详情页，单击**实例管理**标签页，在实例列表中找到目标实例。

   * **WebChat 地址**：单击 WebChat 地址链接，在新打开的沙箱页面，根据实际需求调试即可。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4eaa5b515a24b2797835ab8541b10501.png)

   * **公网访问地址**：单击**公网访问地址**列的复制图标，复制该实例的公网访问地址，在浏览器地址栏输入复制的公网访问地址并访问。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_fccabd09afa5278d3618bb6288e2be89.png)

2. （可选）仅 Code Sandbox、AIO Sandbox 沙箱实例支持。

   在顶部区域选择需要使用的沙箱类型，选择后对应面板将在页面中显示，根据实际需求调试即可。

   > **说明**

   * > Code Sandbox 沙箱实例支持的沙箱类型：Terminal、OpenCode、Codex、DSH（DeepSeek Harness）、VNC、Browser。

   * > AIO Sandbox 沙箱实例支持的沙箱类型：Terminal、OpenCode、VNC、Browser、Codex。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ecd2edce2e2d5a64fc62b3b3d9debe36.png)

## 相关文档

[Createsession](https://www.volcengine.com/docs/86681/1913800)
