智能旅行助理是一款基于火山引擎VeADK&AgentKit构建的智能旅行规划智能体。

本智能体集成高德MCP第三方服务，可获取LBS地理位置信息并规划行程路线；内置基于VikingDB构建的专属知识库，提供旅行安全建议与小众景点推荐；同时接入Web Search联网搜索能力，支持实时信息查询与更新；并通过记忆库记录用户偏好，为用户提供更精准、个性化的旅行服务体验。

## 场景案例

本智能体模版可在以下场景开发并应用。

* 旅行行程规划：依托地理信息服务规划精准路线，融合实时互联网信息与景点知识库生成专属行程。

* 个性化推荐服务：基于用户偏好标签，结合景点知识库，输出定制化目的地及特色景点建议。

* 出行实时信息查询：快速检索并同步景点开闭馆状态、实时天气等关键出行信息，保障行程顺畅。

* 动态行程优化服务：联动地理信息与实时数据，根据天气、路况等突发情况，动态调整既定行程方案。

## 技术架构与功能模块

本智能体模版使用的AgentKit的核心技术架构和功能如下图所示：

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_61c51ad8e9024da92994bf9e1c8f6300.png)

### 关联模型及云产品

|**相关服务** |**描述** |**计费说明** |**注意事项** |
|---|---|---|---|
|[Viking知识库-标准版](https://www.volcengine.com/docs/84313/2117716) |火山引擎自研的检索增强生成（RAG）服务，能够支持各种模态的数据解析与精准检索。 |将根据资源的实际用量和模型调用产生的tokens进行计费。详情请参见[计费说明](https://www.volcengine.com/docs/84313/1414457)。 |体验完成请及时对资源进行清理，以免产生非必要费用。详情请参见[删除知识库实例](https://docs.volcengine.com/docs/86681/2222247#Yx1NdATu)。 |
|[Viking记忆库-标准版](https://www.volcengine.com/docs/84313/1860687) |火山引擎自研长期记忆产品，核心目标是为AI应用提供 长期记忆能力。 |将根据资源的实际用量和模型调用产生的tokens进行计费。详情请参见[计费说明](https://www.volcengine.com/docs/84313/1790797)。 |体验完成请及时对资源进行清理，以免产生非必要费用。详情请参见[删除记忆库实例](https://docs.volcengine.com/docs/86681/2222247#Z5bRjzKl)。 |
|[方舟模型服务](https://www.volcengine.com/docs/82379/1099455) |火山引擎模型服务提供的deepseek\-v3\-1\-terminus模型。如果未开通该模型，平台将自动为您开通。 |根据模型推理时消耗的token数量进行计费，详情请参见[模型服务计费说明](https://www.volcengine.com/docs/82379/1544681)。 |\-\- |
|[AgentKit](https://www.volcengine.com/docs/86681/1844823) |火山引擎提供的Agent Native基础服务，提供Agent的全生命周期能力 |[产品计费](https://www.volcengine.com/docs/86681/2175039) |\-\- |
|[对象存储](https://www.volcengine.com/docs/6349/74820) |火山引擎提供的海量、安全、低成本、易用、可托管生成图片、提供下载链接的分布式云存储服务。 |根据每小时实际用量计费，详情请参见[计费说明](https://www.volcengine.com/docs/6349/78455)。 |体验完成后请及时对资源进行清理，以免产生非必要费用。请参见[删除存储至TOS的视频](https://docs.volcengine.com/docs/86681/2222247#F4Mv6gsu)。 |
|[日志服务](https://www.volcengine.com/docs/6470/73638) |火山引擎提供的全托管的数据服务平台，可帮助企业和组织轻松管理云原生架构中的日志和Trace类数据。开启观测服务后，可检索分析您访问Agent运行时过程中产生的访问日志。 |根据实际用量进行计费，详情请参见[计费说明](https://www.volcengine.com/docs/6470/105179)。 |日志数据会保留30天，超出存储时长的日志数据不再计入存储量，日志服务会在下一个整点时间删除过期数据。 |
|[应用性能监控全链路版](https://www.volcengine.com/docs/6431/69088) |火山引擎提供的针对应用服务品质、性能、自定义埋点的APM服务。开启观测服务后，可全方位观测AgentKit中的运行时、Memory，以及AI Agent相关数据，方便查看AgentKit和AI Agent的健康状态，快速定位故障。 |根据实际上报的调用链数和指标量进行计费，详情请参见[计费说明](https://www.volcengine.com/docs/6431/69089)。 |\-\- |

## 操作步骤

1. 登录[AgentKit控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“应用广场”。

3. 在搜索框中输入“智能旅行助理”，然后将鼠标移至应用卡片上，并单击“一键部署”。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d043eb915385f160ab428b9e56df2d1b.png)

4. 在“Agent应用部署”页面，配置以下参数。

   > 部署模版已经做了默认配置，本案例直接采用默认配置，您也可以根据自身的要求对内容进行修改。详细参数说明，请参见[创建运行时（控制台）](https://www.volcengine.com/docs/86681/1844831)。

   |参数 |说明 |
   |---|---|
   |**权限与访问控制** ||
   |IAM 角色 |选择“新建角色”，平台将自动赋予访问火山其他云服务资源的权限。 |
   |入站身份认证 |选择“API Key”访问智能体运行时托管资源。 |
   |**关联组件** ||
   |创建方式 |选择“新建关联组件”，使用平台自动生成的知识库名称和记忆库名称 **。**  |
   |**高级配置** ||
   |环境变量 |输入高德地图的MCP API Key。例如`32799278e024b5f09023****`<br><br>如果还没有高德MCP API Key，请单击“高德地图”前往官方网站申请，高德平台为开发者提供一定额度的免费调用量。 |

   5. 单击“创建”按钮，创建Agent应用。

   6. 单击“前往智能体运行时（Runtime）调试”。

   > Agent部署大概需要2～3分钟，请耐心等待。

7. 进入智能体运行时详情页面后，确认Agent的状态为**运行中**。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_84ca8aa2a26b37b8049c7e52a1149d0b.png)

8. 单击页面右上角的“在线测试”，在“在线测试”面板与智能体进行对话。

   Prompt：我计划去哈尔滨旅行，帮我规划下5天4晚的行程，既能兼顾冰雪大世界、中央大街等热门景点，又能体验东北特色美食。

   * **执行过程**

      单击“执行过程”，您可以查看到智能体：

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_75b04e32cc9ba4772ee7bf4d3901f104.png)

      * 调用load_knowledgebase加载知识库，为行程规划、景点介绍、美食推荐等提供基础数据支撑。

      * 调用load_memory加载用户会话记忆，查询用户出行偏好（如饮食禁忌、住宿需求等），实现个性化行程定制，若未查询到用户偏好，则按通用优质标准规划行程。

      * 调用maps_text_search搜索哈尔滨核心景点（如冰雪大世界、圣索菲亚教堂、中央大街等）、特色餐厅（张包铺、老厨家等）及酒店的具体地址、POI等地理信息。

      * 调用maps_weather查询了哈尔滨近期天气信息（含气温范围、天气状况）。

      * 调用web_search进行联网检索，获取哈尔滨热门景点（含冰雪大世界实时开放信息、圣索菲亚教堂活动详情、太阳岛雪博会活动等）、特色美食、高性价比酒店（如哈尔滨中央大街智选假日酒店）的最新价格、用户评价及预订信息。

   * **生成结果**

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6c82751dd07adaf3d89a85c1f1c5bbea.png)

## 资源清理

体验完成后，如后续不在使用，请及时对以下资源进行清理，以免产生非必要费用。

日志存储数据不支持手动删除，日志数据会保留30天，超出存储时长的日志数据不再计入存储量，日志服务会在下一个整点时间删除过期数据。

### 删除TOS桶数据

1. 进入[智能体运行时页面](https://console.volcengine.com/agentkit/region:agentkit+cn-beijing/runtime?pageSize=10&currentPage=1)，单击目标智能体运行时名称。

2. 在**环境变量**区域，单击`DATABASE_TOS_BUCKET`操作列的**复制KV**，获取智能体所使用存储桶名称`agentkit-platform-****`。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ecbce09cefeb1e2f697b0861e2ead90c.png)

3. 进入[TOS控制台](https://console.volcengine.com/tos/bucket/?)，单击左侧导航栏的**桶列表**，在**桶列表**页面的搜索框中输入获取的存储桶名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_07766cdcfdfe911f80edc4ad6bfe00f3.png)

4. 单击目标桶名称，进入文件列表页面，删除TOS Object资源。详情请参见[删除文件](https://www.volcengine.com/docs/6349/75036)。

5. 删除TOS Bucket资源。详情请参见[删除存储桶](https://www.volcengine.com/docs/6349/75026)。

   > 删除存储桶前，必须确保桶内资源已清空，否则无法删除存储桶。

### 删除记忆库实例

1. 进入[智能体运行时页面](https://console.volcengine.com/agentkit/region:agentkit+cn-beijing/runtime?pageSize=10&currentPage=1)，单击目标智能体运行时名称。

2. 选择“关联组件”页签。

3. 获取记忆库（如vikingdb_mqfr1xg）名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e5b63c02e15a7a3b39dd77e6c1c7f35e.png)

4. 解绑记忆库与智能体运行时的关联关系。

   1. 单击**记忆库**旁的“编辑”。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e2e4cb079d570a362d8cf9ae8f1f0441.png)

   2. 在系统弹出的对话框中，删除记忆库，单击“确定”，完成操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a3e62355c7d7a93386ee4e24e4c9d002.png)

5. 删除记忆库。

   1. 在左侧导航树中，选择“记忆库”。

   2. 单击目标记忆库（如vikingdb_mqfr1xg）操作列的“删除”。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_110dfdf7b7d8649712513ed4df0563dc.png)

   3. 在系统弹出的对话框中，单击“删除”，完成操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_96d786676aa55a7c624ea3dc7a5f1f42.png)

### 删除知识库实例

1. 进入[智能体运行时页面](https://console.volcengine.com/agentkit/region:agentkit+cn-beijing/runtime?pageSize=10&currentPage=1)，单击目标智能体运行时名称。

2. 选择“关联组件”页签。

3. 获取知识库（如vikingdb_psnzbea）名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9e50efa35b47140ebd7712f725048952.png)

4. 解绑知识库与运行时的关联关系。

   1. 单击**知识库**旁的“编辑”。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_38f33482bfa0c5a6695100a1f44854fe.png)

   2. 在系统弹出的对话框中，删除知识库，单击“确定”，完成操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ca7ee2702e3541a9848afa544910339e.png)

5. 删除知识库。

   1. 在左侧导航树中，选择“知识库”。

   2. 单击导入知识库，在系统弹出的对话框中，检索目标知识库并单击知识库名称，跳转至该知识库的详情页。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2bff37c6c536ec1ff9521c7652cd82c5.png)

   3. 单击页面右上角的“… \> 删除”。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dcf4b031d716065000c01ca4fbd02ab4.png)

   4. 在系统弹出的对话框中，输入“删除”，单击“删除”，完成操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7fce4ccd0c0474b8f430de1e2eaee86a.png)

   5. 返回AgentKit知识库页面，单击目标知识库（如vikingdb_psnzbea）操作列的“删除”。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bcd60721df5a22c4c53abc6b6e694ec4.png)

   6. 在系统弹出的对话框中，单击“确定”，完成操作。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c38d999d83c96f0aa49575c6765becd8.png)

### 删除智能体运行时

1. 进入[智能体运行时页面](https://console.volcengine.com/agentkit/region:agentkit+cn-beijing/runtime?pageSize=10&currentPage=1)，单击目标智能体运行操作列的 **“更多 \> 删除”。**

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2b489f2507b11d447b0b08d63f16db67.png)

2. 在系统弹出的对话框中，单击 **“删除”** ，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c04b8b4de7065e4afad5a96d39e88c5a.png)
