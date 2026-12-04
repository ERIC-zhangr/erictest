视频创作精灵是一款依托火山引擎 AgentKit 打造的绘本故事视频创作智能体，当您提供一个故事或情节时，生成绘本插画与分镜视频。该系统集成了 websearch 检索、豆包 Seedream 4.0 模型的图片生成、豆包 Seedance 视频生成、MCP 工具等多种功能，能提供专业、高效的视频创作体验。

## 场景案例

本智能体模版可在以下场景开发并应用。

* 动漫 IP 与儿童故事：文本童话快速变成动画故事，用于早教与陪伴。

* 电商与直播带货：批量生成商品讲解短视频，提升转化与种草效率。

* 在线教育与知识付费：文稿自动成微课视频，快速生产成体系课程内容。

* 品牌营销与短视频广告：下将活动脚本秒变多版本创意视频，用于投放与种子传播。

## 技术架构与功能模块

本智能体模版使用的 AgentKit 的核心技术架构和功能如下图所示：

### ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1b5bbd9dcaa1129b52eb5c8997de1985.png)

### 关联模型及云产品

|**相关服务** |**描述** |**计费说明** |**注意事项** |
|---|---|---|---|
|[方舟模型服务](https://www.volcengine.com/docs/82379/1099455) |涉及3个模型（deepseek\-v3\-1\-terminus、doubao\-seedream\-4\-0\-250828、 doubao\-seedance\-1\-0\-pro\-250528），需要开通方舟模型服务后使用。 |根据模型推理时消耗的token数量进行后付费，详情请参见[模型服务计费说明](https://www.volcengine.com/docs/82379/1544681)。 |\-\- |
|[AgentKit](https://www.volcengine.com/docs/86681/1844823) |提供 Agent Native 基础服务，提供 Agent 全生命周期能力。 |[产品计费](https://www.volcengine.com/docs/86681/2175039) |体验完成后请及时对资源进行清理，以免产生非必要费用。请参见[删除运行时](https://docs.volcengine.com/docs/agentkit/deleting-runtimes)。 |
|[对象存储](https://www.volcengine.com/docs/6349/74820) |提供海量、安全、低成本、易用、可托管生成图片、提供下载链接的分布式云存储服务。 |根据每小时实际用量计费，详情请参见[计费说明](https://www.volcengine.com/docs/6349/78455)。 |体验完成后请及时对资源进行清理，以免产生非必要费用。请参见[删除存储至TOS的视频](https://docs.volcengine.com/docs/86681/2222242#VTW8Jio9)。 |
|[日志服务](https://www.volcengine.com/docs/6470/73638) |火山引擎提供的全托管的数据服务平台，可帮助企业和组织轻松管理云原生架构中的日志和Trace类数据。开启观测服务后，可检索分析您访问Agent运行时过程中产生的访问日志。 |根据实际用量进行计费，详情请参见[计费说明](https://www.volcengine.com/docs/6470/105179)。 |日志数据会保留30天，超出存储时长的日志数据不再计入存储量，日志服务会在下一个整点时间删除过期数据。 |
|[应用性能监控全链路版](https://www.volcengine.com/docs/6431/69088) |火山引擎提供的针对应用服务品质、性能、自定义埋点的 APM 服务。开启观测服务后，可全方位观测AgentKit中的运行时、Memory，以及 AI Agent 相关数据，方便查看 AgentKit 和 AI Agent 的健康状态，快速定位故障。 |根据实际上报的调用链数和指标量进行计费，详情请参见[计费说明](https://www.volcengine.com/docs/6431/69089)。 |\-\- |

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树中，选择“应用广场”。

3. 在搜索框中输入“绘影故事视频精灵”，然后将鼠标移至应用卡片上，并单击“一键部署”按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_bd53467cc0f4eaf671667a30c2ec8207.png)

4. 在“Agent 应用部署”页面，配置 **IAM 角色**后，单击“创建”按钮，创建 Agent 应用。

   > 部署模版已经做了默认配置，本案例直接采用默认配置，您也可以根据自身的要求对内容进行修改。详细参数说明，请参见[创建运行时（控制台）](https://www.volcengine.com/docs/86681/1844831)。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f6accd8355842f6c3f2182aca1c149fd.png)

5. 在弹出的对话框中，确认已了解使用**绘影故事视频精灵**应用所涉及的云产品及其计费方式。单击“我已知悉，确认创建”按钮，完成智能体创建。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1eaa9094a114de513fbd80f073e46043.png)

6. 单击“前往智能体运行时（Runtime）调试”。

   > Agent 部署大概需要2～3分钟，请耐心等待。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4dfbd7420c5ef67cde72b66fe96b0116.png)

7. 进入智能体运行时界面后，确认 Agent 的状态为**运行中**。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8453723d6e0fdda1c2612ebdb5c4742c.png)

8. 单击页面右上角的“在线测试”按钮，在“在线测试”面板与智能体进行对话生成绘本插画与分镜视频。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_937deacc0eb73c507bf6938d8aa39384.png)

   本文以“帮我生成凡人修仙传虚天殿大战故事视频，3D动漫风”为例，展示 Agent 的工作流程。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_629bc661e256b87fed893a700313c363.png)

   * **执行过程**

      单击“执行过程”，您可以查看到智能体：

      * 调用 web_search 进行了网络信息的查询，获得了凡人修仙传虚天殿大战情节的故事内容。

      * 调用 image_generate 进行图片的生成。

      * 调用 video_generate 进行视频的生成。

      * 调用 file_download 实现文件的下载与本地存储。

      * 调用 mergeVideos 对生成的视频进行整合和基础格式适配。

      * 调用 upload_file_to_toe 将生成的视频存储至 TOS。您也可以将视频下载至本地。

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_01d4148bf5ed65717239d5518661f652.png)

   * **生成结果**

      ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b07e9a0c5d48daf2796a544b5d56b83c.png)

## 资源清理

体验完成后，如后续不在使用，请及时对以下资源进行清理，以免产生非必要费用。

日志存储数据不支持手动删除，日志数据会保留30天，超出存储时长的日志数据不再计入存储量，日志服务会在下一个整点时间删除过期数据。

### 删除存储至 TOS 的视频

1. 在**执行：upload_file_to_toe ** 中获取视频名称、桶名称（`agentkit-platform- {{accountId}}/{{sandboxToolId}}`）和视频所在目录（如`upload/`）。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e7a6299792f630601bf321e650eb6c85.png)

2. 进入 [TOS 控制台](https://console.volcengine.com/tos/bucket/?)，单击左侧导航栏的**桶列表**，在**桶列表**页面单击目标桶名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7abf937e6a8bd79a5dc6f0f949ebfbd7.png)

3. 在**文件列表**页面，单击目标目录（如`upload/`）。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d85154600690d42d81d3a90f25f4f91d.png)

4. 单击目标文件操作列的 **“··· \> 彻底删除”** 按钮。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dba99723b3404c1f276e215ce3d3c9c7.png)

5. 在系统弹出的对话框中，输入**彻底删除**后，单击“彻底删除”按钮，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_97b08c3a3c691b495328c6c2bb8308fb.png)

6. （可选）删除存储桶。详情请参见[删除存储桶](https://www.volcengine.com/docs/6349/75026)。

   > 删除存储桶前，必须确保桶内资源已清空，否则无法删除存储桶。

### 删除智能体运行时

1. 进入[智能体运行时页面](https://console.volcengine.com/agentkit/region:agentkit+cn-beijing/runtime?pageSize=10&currentPage=1)，单击目标智能体运行操作列的 **“更多 \> 删除”。**

    **![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1244c490060a3b6273ccff953083935b.png)**

2. 在系统弹出的对话框中，单击 **“删除”** ，完成操作。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c04b8b4de7065e4afad5a96d39e88c5a.png)
