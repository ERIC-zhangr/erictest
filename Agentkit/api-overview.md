AgentKit 提供以下 API 接口。

## 智能体运行时 Runtime

|API 名称 |功能 |
|---|---|
|[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime) |创建一个智能体运行时。 |
|[UpdateRuntime](https://www.volcengine.com/docs/agentkit/updateruntime-modifies-runtime-configuration) |修改智能体运行时配置。 |
|[ReleaseRuntime](https://www.volcengine.com/docs/agentkit/releaseruntime-updates-runtime-version) |更新智能体运行时的版本。 |
|[DeleteRuntime](https://www.volcengine.com/docs/agentkit/deleteruntime-deletes-runtime) |删除一个智能体运行时。 |
|[GetRuntime](https://www.volcengine.com/docs/agentkit/getruntime-queries-runtime-details) |获取一个智能体运行时详情。 |
|[GetRuntimeVersion](https://www.volcengine.com/docs/agentkit/getruntimeversion-queries-details-of-a-specific-runtime-version) |查询智能体运行时某个版本的详情。 |
|[ListRuntimes](https://www.volcengine.com/docs/agentkit/listruntimes-batch-queries-runtime-details) |查询智能体运行时所有版本的详情。 |
|[ListRuntimeVersions](https://www.volcengine.com/docs/agentkit/listruntimeversions-queries-details-of-all-runtime-versions) |通过自定义筛选条件批量查询智能体运行时详情。 |
|[GetRuntimeInstanceLogs](https://www.volcengine.com/docs/agentkit/getruntimeinstancelogs-queries-runtime-logs) |查询运行时日志。 |
|[ListRuntimeInstances](https://www.volcengine.com/docs/agentkit/listruntimeinstances-queries-runtime-instance-information) |查询运行时实例信息。 |
|[UpdateRuntimeRelease](https://www.volcengine.com/docs/agentkit/update-runtime-release-updates-runtime-release) |更新运行时发布（更新发布流量占比）。 |
|[AbortRuntimeRelease](https://www.volcengine.com/docs/agentkit/abortruntimerelease-cancels-runtime-release) |取消运行时发布。 |
|[ListRuntimeReleaseRecords](https://www.volcengine.com/docs/agentkit/listruntimereleaserecords-batchqueriesruntimereleaserecorddetails) |通过自定义筛选条件批量查询运行时发布记录详情。 |
|[GetRuntimeReleaseStatus](https://www.volcengine.com/docs/agentkit/getruntimereleasestatus-queries-runtime-release-status) |查询运行时的发布状态。 |
|[GetRuntimeWebshellEndpoint](https://docs.volcengine.com/docs/agentkit/getruntimewebshellendpoint-obtains-webshell-url-of-a-runtime-instance) |获取运行时实例 Webshell 连接地址。 |

## 沙箱模板 Sandbox Tool

|API 名称 |功能 |
|---|---|
|[CreateTool](https://www.volcengine.com/docs/agentkit/createtool-creates-tool) |创建沙箱模板。 |
|[UpdateTool](https://www.volcengine.com/docs/agentkit/updatetool-modifies-tool-description) |修改沙箱模板的描述信息。 |
|[DeleteTool](https://www.volcengine.com/docs/agentkit/deletetool-deletes-tool) |删除沙箱模板。 |
|[GetTool](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details) |查询沙箱模板详情。 |
|[ListTools](https://www.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |通过自定义筛选条件批量查询沙箱模板详情。 |
|[InvokeTool](https://www.volcengine.com/docs/agentkit/invoketool-executes-command-in-a-tool) |在沙箱模板中执行命令。 |
|[AsyncExecCommand](https://www.volcengine.com/docs/agentkit/asyncexeccommand-asynchronously-executes-a-shell-command-in-a-tool) |在沙箱实例中异步执行一条Shell命令。 |
|[ViewAsyncCommand](https://www.volcengine.com/docs/agentkit/viewasynccommand-queries-the-execution-result-of-an-asynchronous-command) |查询异步命令执行结果。 |
|[CreateSession](https://www.volcengine.com/docs/agentkit/createsession-creates-tool-session-instance) |创建沙箱实例的会话实例。 |
|[DeleteSession](https://www.volcengine.com/docs/agentkit/deletesession-deletes-session-instances-of-a-tool) |删除沙箱实例的会话实例。 |
|[GetSession](https://www.volcengine.com/docs/agentkit/getsession-queries-tool-session-details) |查询沙箱实例的会话详情。 |
|[ListSessions](https://www.volcengine.com/docs/agentkit/listsessions-batch-queries-tool-session-details) |通过自定义筛选条件批量查询工具的会话详情。 |
|[SetSessionTtl](https://www.volcengine.com/docs/agentkit/setsessionttl-configures-ttl-for-session-instance) |配置会话实例的存活时长。 |
|[GetSessionLogs](https://www.volcengine.com/docs/agentkit/getsessionlogs-views-tool-session-logs) |查看会话日志。 |
|[PauseSession](https://docs.volcengine.com/docs/agentkit/pause-session?lang=zh) |暂停沙箱会话实例。 |
|[ResumeSession](https://docs.volcengine.com/docs/agentkit/resume-session?lang=zh) |恢复沙箱会话实例。 |
|[ListToolTypes](https://docs.volcengine.com/docs/agentkit/query-built-in-tool-types) |查询内置工具类型及镜像。 |
|[CreateSessionSnapshot](https://docs.volcengine.com/docs/agentkit/create-session-snapshot) | 手动创建会话快照 |
|[GetSessionSnapshot](https://docs.volcengine.com/docs/agentkit/get-session-snapshot-query-session-snapshot-detail) |查询会话快照详情 |
|[ListSessionSnapshots](https://docs.volcengine.com/docs/agentkit/list-session-snapshots-query-snapshot-details) |批量查询会话快照详情 |
|[CreateE2BAPIKey](https://docs.volcengine.com/docs/agentkit/create-e2b-api-key) |创建 E2B API Key |
|[DeleteE2BAPIKey](https://docs.volcengine.com/docs/agentkit/delete-e2b-api-key) |删除 E2B API Key |
|[ListE2BAPIKeys](https://docs.volcengine.com/docs/agentkit/list-e2b-api-keys-batch-query) |批量查询 E2B API Key 详情 |

## A2A 中心

|API 名称 |功能 |
|---|---|
|[CreateA2aSpace](https://www.volcengine.com/docs/agentkit/createa2aspace-creates-an-a2a-agent-space) |创建 A2A 智能体空间。 |
|[UpdateA2aSpace](https://www.volcengine.com/docs/agentkit/updatea2aspace-updates-an-a2a-agent-space) |更新 A2A 智能体空间。 |
|[ListA2aSpaces](https://www.volcengine.com/docs/agentkit/lista2aspaces-batch-queries-a2a-agent-spaces) |批量查询 A2A 智能体空间。 |
|[GetA2aSpace](https://www.volcengine.com/docs/agentkit/geta2aspace-queries-details-of-an-a2a-agent-space) |查询 A2A 智能体空间的详情。 |
|[DeleteA2aSpace](https://www.volcengine.com/docs/agentkit/deletea2aspace-deletes-an-a2a-agent-space) |删除 A2A 智能体空间。 |
|[CreateA2aAgent](https://www.volcengine.com/docs/agentkit/createa2aagent-creates-an-a2a-agent) |创建 A2A 智能体。 |
|[UpdateA2aAgent](https://www.volcengine.com/docs/agentkit/updatea2aagent-updates-an-a2a-agent) |更新 A2A 智能体。 |
|[ListA2aAgents](https://www.volcengine.com/docs/agentkit/lista2aagents-batch-queries-a2a-agents) |批量查询 A2A 智能体。 |
|[GetA2aAgent](https://www.volcengine.com/docs/agentkit/geta2aagent-queries-details-of-an-a2a-agent) |查询 A2A 智能体详情。 |
|[DeleteA2aAgent](https://www.volcengine.com/docs/agentkit/deletea2aagent-deletes-an-a2a-agent) |删除 A2A 智能体。 |
|[ListA2aAgentVersions](https://www.volcengine.com/docs/agentkit/lista2aagentversions-batch-queries-a2a-agent-versions) |批量查询 A2A 智能体版本。 |
|[GetA2aAgentVersion](https://www.volcengine.com/docs/agentkit/geta2aagentversion-queries-version-details-of-an-a2a-agent) |查询 A2A 智能体版本详情。 |
|[DeleteA2aAgentVersion](https://www.volcengine.com/docs/agentkit/deletea2aagentversion-deletes-an-a2a-agent-version) |删除 A2A 智能体版本。 |
|[SearchAgentCards](https://www.volcengine.com/docs/agentkit/searchagentcards-queries-agents-via-intent-recognition) |通过语义检索查询智能体。 |

## 会话管理 SessionStore

|API 名称 |功能 |
|---|---|
|[AddSessionStore](https://www.volcengine.com/docs/agentkit/addsessionstore-imports-session-resources) |导入会话资源。 |
|[DeleteSessionStore](https://www.volcengine.com/docs/agentkit/deletesessionstore-deletes-session-resources) |删除会话资源。 |
|[GetSessionStore](https://www.volcengine.com/docs/agentkit/getsessionstore-queries-session-resource-details) |查询一个会话资源详情。 |
|[ListSessionStores](https://www.volcengine.com/docs/agentkit/listsessionstores-batch-queries-session-resource-details) |通过自定义筛选条件批量查询会话资源详情。 |

## 记忆库 Memory

|API 名称 |功能 |
|---|---|
|[AddMemoryCollection](https://www.volcengine.com/docs/agentkit/addmemorycollection-imports-memories) |导入记忆库。 |
|[CreateMemoryCollection](https://www.volcengine.com/docs/agentkit/creatememorycollection-creates-memories) |创建记忆库。 |
|[UpdateMemoryCollection](https://www.volcengine.com/docs/agentkit/updatememory-modifies-memory-information) |修改记忆库的描述和策略信息。 |
|[DeleteMemoryCollection](https://www.volcengine.com/docs/agentkit/deletememorycollection-deletes-memory) |删除记忆库。 |
|[GetMemoryCollection](https://www.volcengine.com/docs/agentkit/getmemorycollection-queries-memory-details) |查询记忆库详情。 |
|[GetMemoryConnectionInfo](https://www.volcengine.com/docs/agentkit/getmemoryconnectioninfo-queries-memory-ltm-retrieval-strategy-details) |查询记忆库的长期记忆提取策略详情。 |
|[ListMemoryCollections](https://www.volcengine.com/docs/agentkit/listmemorycollections-batch-queries-memory-details) |通过自定义筛选条件批量查询记忆库详情。 |

## 知识库 Knowledge

|API 名称 |功能 |
|---|---|
|[AddKnowledgeBase](https://www.volcengine.com/docs/agentkit/addknowledgebase-imports-knowledge-bases) |导入知识库。 |
|[UpdateKnowledgeBase](https://www.volcengine.com/docs/agentkit/updateknowledgebase-updates-knowledge-base) |更新知识库。 |
|[DeleteKnowledgeBase](https://www.volcengine.com/docs/agentkit/deleteknowledgebase-deletes-knowledge-base) |删除知识库。 |
|[GetKnowledgeBase](https://www.volcengine.com/docs/agentkit/getknowledgebase-queries-knowledge-base-information) |查询知识库信息。 |
|[GetKnowledgeConnectionInfo](https://www.volcengine.com/docs/agentkit/getknowledgeconnectioninfo-queries-knowledge-details) |查询知识库详情。 |
|[ListKnowledgeBases](https://www.volcengine.com/docs/agentkit/listknowledgebases-batch-queries-knowledge-base-details) |通过自定义筛选条件批量查询知识库详情。 |

## 网关 MCP

|API名称 |功能 |
|---|---|
|[CreateMCPService](https://www.volcengine.com/docs/agentkit/createmcpservice-creates-mcp-services) |创建 MCP 服务。 |
|[UpdateMCPService](https://www.volcengine.com/docs/agentkit/updatemcpservice-modifies-mcp-service-configuration) |修改 MCP 服务配置。 |
|[UpdateMCPTools](https://www.volcengine.com/docs/agentkit/updatemcptools-modifies-api-information-associated-with-an-mcp-service) |修改 MCP 服务关联的 API 信息。 |
|[DeleteMCPService](https://www.volcengine.com/docs/agentkit/deletemcpservice-deletes-mcp-service) |删除 MCP 服务。 |
|[GetMCPService](https://www.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details) |查询 MCP 服务详情。 |
|[ListMCPServices](https://www.volcengine.com/docs/agentkit/listmcpservices-batch-queries-mcp-service-details) |批量查询 MCP 服务详情。 |
|[CreateMCPToolset](https://www.volcengine.com/docs/agentkit/createmcptoolset-creates-mcp-toolset) |创建 MCP 工具集。 |
|[UpdateMCPToolset](https://www.volcengine.com/docs/agentkit/updatemcptoolset-modifies-mcp-toolset-configuration) |修改 MCP 工具集配置。 |
|[DeleteMCPToolset](https://www.volcengine.com/docs/agentkit/deletemcptoolset-deletes-mcp-toolset) |删除 MCP 工具集。 |
|[GetMCPToolset](https://www.volcengine.com/docs/agentkit/getmcptoolset-queries-mcp-toolset-details) |通过自定义筛选条件批量查询 MCP 服务详情。 |
|[ListMCPToolsets](https://www.volcengine.com/docs/agentkit/listmcptoolsets-batch-queries-mcp-toolset-details) |通过自定义筛选条件批量查询 MCP 工具集详情。 |
|[ListMCPToolsetTools](https://www.volcengine.com/docs/agentkit/listmcptoolsettools-queries-tools-in-an-mcp-toolset) |查询 MCP 工具集中的工具。 |

## 网关 Skills

|API 名称 |功能 |
|---|---|
|[CreateSkill](https://www.volcengine.com/docs/agentkit/createskill-create-a-skill) |创建 Skills。 |
|[UpdateSkill](https://www.volcengine.com/docs/agentkit/updateskill-updates-skill) |更新 Skills。 |
|[PublishSkillToSkillSpace](https://www.volcengine.com/docs/agentkit/publishskilltoskillspace-publishes-skill-to-a-skills-space) |发布 Skills 到 Skills 空间。 |
|[RemoveSkillFromSkillSpace](https://www.volcengine.com/docs/agentkit/removeskillfromskillspace-removes-skill-from-a-skills-space) |从 Skills 空间移除 Skills。 |
|[GetSkill](https://www.volcengine.com/docs/agentkit/getskill-queries-skill-details) |查询 Skills 详情。 |
|[ListSkills](https://www.volcengine.com/docs/agentkit/listskills-batch-queries-details-of-multiple-skills) |批量查询 Skills 详情。 |
|[GetSkillVersion](https://www.volcengine.com/docs/agentkit/getskillversion-queries-details-of-a-skill-version) |查询 Skills 版本详情。 |
|[ListSkillVersions](https://www.volcengine.com/docs/agentkit/listskillversions-batch-queries-skill-version-information) |批量查询 Skills 版本信息。 |
|[GetSkillInfo](https://www.volcengine.com/docs/agentkit/getskillinfo-queries-the-version-details-of-a-skill-added-to-a-skills-space) |查询 Skills 在某空间的版本详情。 |
|[ListSkillSpacesBySkill](https://www.volcengine.com/docs/agentkit/listskillspacesbyskill-query-skill-spaces-that-a-skill-has-joined) |查询 Skills 已加入的 Skills 空间详情。 |
|[ListSkillsBySkillSpace](https://www.volcengine.com/docs/agentkit/listskillsbyskillspace-queries-version-details-of-a-skill-in-a-specific-space) |查询 Skills 空间已添加的 Skills 版本详情。 |
|[GetSharingSkill](https://www.volcengine.com/docs/agentkit/getsharingskill-queries-preset-skill-details) |查询预置 Skill 详情。 |
|[ListSharingSkills](https://www.volcengine.com/docs/agentkit/listsharingskills-batch-queries-shared-skill-details) |批量查询预置 Skill 详情。 |
|[GetSharingSkillVersion](https://www.volcengine.com/docs/agentkit/getsharingskillversion-queries-preset-skill-version-details) |查询预置 Skill 版本详情。 |
|[ListSharingSkillVersions](https://www.volcengine.com/docs/agentkit/listsharingskillversions-batch-queries-preset-skill-version-information) |批量查询预置 Skill 的版本信息。 |
|[ListSkillSpacesBySharingSkill](https://www.volcengine.com/docs/agentkit/listskillspacesbysharingskill-query-spaces-a-preset-skill-has-joined) |查询预置 Skill 已加入的 Skills 空间详情。 |
|[DeleteSkill](https://www.volcengine.com/docs/agentkit/deleteskill-deletes-a-skill) |删除 Skills。 |
|[CreateSkillSpace](https://www.volcengine.com/docs/agentkit/createskillspace-creates-a-skills-space) |创建 Skills 空间。 |
|[UpdateSkillSpace](https://www.volcengine.com/docs/agentkit/updateskillspace-updates-skills-space) |更新 Skills 空间。 |
|[GetSkillSpace](https://www.volcengine.com/docs/agentkit/getskillspace-queries-details-of-a-skills-space) |查询 Skills 空间详情。 |
|[ListSkillSpaces](https://www.volcengine.com/docs/agentkit/listskillspaces-batch-queries-skills-space-details) |批量查询 Skills 空间详情。 |
|[ListSkillsBySpaceId](https://www.volcengine.com/docs/agentkit/listskillsbyspaceid-query-basic-info-of-skills-in-a-skills-space) |通过 Skills 空间查询已添加的 Skills 基本信息。 |
|[DeleteSkillSpace](https://www.volcengine.com/docs/agentkit/deleteskillspace-deletes-skills-space) |删除 Skills 空间。 |

## 标签 Tag

|API 名称 |功能 |
|---|---|
|[TagResources](https://www.volcengine.com/docs/agentkit/tagresources-adds-user-tags) |添加用户标签。 |
|[UntagResources](https://www.volcengine.com/docs/agentkit/untagresources-deletes-user-tags) |删除用户标签。 |
|[ListTagsForResources](https://www.volcengine.com/docs/agentkit/listtagsforresources-queries-resources-with-tags) |查询已绑定标签的资源。 |
