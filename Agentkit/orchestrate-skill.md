当技能空间中的多个技能之间存在明确的调用依赖关系，并且需要按固定顺序协同完成同一个任务时，您可以使用技能编排，将多个技能串联为一条可复用、顺序稳定、可视化管理的执行链路。

> **说明**

> 若技能之间相互独立、彼此无调用需求，则无需参与编排。

## 适用场景

* **多步骤业务流程**

   一个完整任务需要**多个技能按顺序处理**，例如先由信息检索技能收集资料，再由内容生成技能输出结果，最后由审核技能完成校验。

* **前置结果依赖**

   后一个技能需要使用前一个技能的输出作为输入，技能之间**存在明确的上下游依赖关系**。

* **统一管理调用链路**

   希望将多个独立技能组织为一条可复用的执行链路，避免每次手动串联，并降低后续维护和调整的成本。

* **可视化梳理依赖关系**

   需要直观查看技能之间的调用顺序和依赖结构，便于协作、问题排查。

## 操作步骤

1. 登录 [AgentKit 控制台](https://console.volcengine.com/agentkit)。

2. 在左侧导航树，选择“技能”。

3. 选择“技能空间”页签后，单击目标技能空间名称。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_c1b6edda4bf75a7e420ff45e2690370d.png)

4. 选择“技能编排”页签，进入技能编排页面。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2eb94ba3e797901cb72c5548ee4f3934.png)

5. 在页面右上角，单击“编辑”按钮，进入编辑状态。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_eb48113a90f6157a2eb607eafff5b74f.png)

6. 在左侧**通用技能**区域，找到需要参与编排的技能，将其拖拽至右侧**编排画布**，或单击技能右侧的![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9fc150830c659019aacdfb9a82578e6a.png)图标添加至编排画布。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_467db10d277c5bac446b755db1349562.png)

7. 在编排画布区域，从源节点右侧的**输出端口**（蓝色圆点）拖动至目标节点左侧的**输入端口**（蓝色圆点），即可建立依赖关系。按需重复此操作，完成其他依赖关系的配置。

   > 画布顶部会同步展示已编排的技能数量和连线数量，可辅助确认是否存在遗漏或多余的技能（节点）、连线。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4fc6f1d7363537b1b58366f6f7574600.png)

8. 完成编排后，单击“确认”按钮，保存当前配置。

   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8e5b6cb94c0d5a30fadeed91f7e365cb.png)

9. （可选）单击“查看 Prompt”按钮，查看当前编排对应的说明，主要用于：

   * **确认是否符合预期**：核对编排说明与业务预期是否一致。若不符合，若不符合预期，可参考 [相关操作](https://docs.volcengine.com/docs/agentkit/orchestrate-skill?lang=zh&TagIDs=2%2C484%2C400#oriCHQXL) 进行调整。

   * **获取编排结构与 Prompt 内容**：获取编排结构说明与 Prompt 原文，按需复制到其他场景，或将其加入智能体的系统提示词，让智能体依据这些规则调用技能。

## 相关操作

|功能 |操作 |
|---|---|
|移出画布 |若某技能在当前链路中已不再需要，或需调整编排结构，可将其从链路中移出。此操作不会删除技能，也不会将其移出技能空间。<br><br>> **注意**<br><br><br>> 移出后的技能将回到左侧**通用技能**区域，不再参与当前编排，编排链路会同步更新，原有连接关系随之调整。<br><br><br><br>1. 在编排画布区域，单击目标技能。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_a3e28297eb5a4e32d32bbd063cd7aace.png)<br><br>2. 单击“移出画布”按钮，即可将该技能从编排链路中移除。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_6f7e14a59c83a6d2acdbfc55e911e262.png) |
|删除连线 |当两个技能之间无需按先后顺序调用，或者您想重新调整它们的关系，可以把原来的连线删掉，再重新链接。<br><br>> 删除连线后，两个技能节点之间的调用顺序约束随之解除，彼此不再保留先后依赖关系。<br><br><br><br>1. 在编排画布区域，单击待删除连线。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9d9fb2cf4fe3f7fc59c12f7dc57f4b37.png)<br><br>2. 单击“删除连线”按钮，即可移除该连线所表示的依赖关系。<br><br>   ![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d4b2f3d3b2eab0288082afe9c00e8efe.png) |
