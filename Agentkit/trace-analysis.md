Trace 分析用于查看需求执行过程中的链路明细，帮助您按流程、需求、节点、用户、模型或 Trace ID 等条件定位具体执行记录，并进一步查看单条 Trace 的耗时、Span、日志和用户反馈记录。

本文介绍空间管理员如何按 Trace 记录筛选和查看单链路详情的操作。

## 页面说明

“Trace 分析”用于按流程、需求、节点、Trace ID、Session ID、Turn ID、用户、AI Span 类型、模型名称和输入输出内容等条件检索执行记录，帮助您回查单次执行链路中的关键信息。

> **说明**

> 在页面右上角可执行“导出全部”、刷新和页面显示列配置等操作。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_ffe16a43452636e8771e5653dc012d3c.png)

|**筛选项** |**说明** |
|---|---|
|流程 |按需求流程筛选 Trace 记录，用于聚焦某条流程下的执行链路。 |
|需求名称 |按需求筛选 Trace 记录，用于定位单条需求的相关执行明细。 |
|节点名称 |按节点筛选，用于查看特定节点的执行记录。 |
|Trace ID |按唯一 Trace 标识精确定位目标记录。 |
|Session ID |按会话标识筛选，适合排查会话上下文中的执行情况。 |
|Turn ID |按单轮对话标识筛选，适合定位某次交互产生的执行记录。 |
|用户 |按触发用户筛选。 |
|AI Span 类型 |按 AI Span 的类型筛选记录。 |
|模型名称 |按模型名称筛选，便于分析不同模型的调用情况。 |
|搜索 Input / Output 内容 |按输入输出关键字搜索，快速定位包含指定内容的记录。 |

## 操作步骤

1. 在 DeliveryAI 用户端左侧导航树中，选择“观测中心 \> Trace 分析”。

2. 在页面顶部选择目标范围，查看筛选后的 Trace 列表。

3. 单击目标行中的 **Trace ID**，回看某次执行的完整链路详情，包括基础信息、Span 链路、完整日志和用户反馈记录。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_31cd9d9f454dfe1fb18819f7c18da88f.png)

4. 单击“Trace 详情”页签，查看当前 Trace 中各组件和 Span 的执行情况。

   ### ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_dada7a70682f7ddf1068ba4d15db734b.png)

   |模块 |说明 |
   |---|---|
   |基础信息区 |展示 Trace ID、Session ID、开始时间、总耗时、应用数、Span 数、开始接口和状态码等，用于快速确认该条链路的基本上下文。 |
   |视图切换 |支持在“列表”、“拓扑图”与“火焰图”之间切换，分别从层级列表、结构关系和耗时分布三个角度查看链路。 |
   |组件标签 |按 `react`、`llm`、`tool`、`agent` 等组件类型聚合 Span，便于快速筛选特定类型的执行片段。 |
   |Span 列表 |* 名称 / 类型：展示 Span 名称和类型。<br><br>* 耗时：展示单个 Span 的执行耗时，并通过图形条展示耗时占比。<br><br>* 服务 / 状态码：展示 Span 所属服务和状态码。 |

5. 单击“Trace 完整日志”页签，查看当前 Trace 关联的日志。

   * 按 `全部 / INFO / WARN / ERROR` 过滤日志级别。

   * 按 Span 类型筛选日志范围。

   * 通过“搜索日志 / Span ID”输入框检索目标内容。

   * 单击“下载日志”导出日志，或单击“展开详情”查看更多日志内容。

6. 单击“用户反馈记录”页签，查看当前 Trace 关联的用户反馈。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e76b9074a044c4a6fd4a3ac191059322.png)
