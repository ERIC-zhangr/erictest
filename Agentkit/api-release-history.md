本文将为您介绍 AgentKit API 的更新动态。

## 2026年11月30日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Tool |[CreateTool](https://docs.volcengine.com/docs/agentkit/createtool-creates-tool) |新增请求参数：<br><br><br>* AuthorizerConfiguration.CustomJwtAuthorizer.AccessToken<br><br>* AuthorizerConfiguration.CustomJwtAuthorizer.AllowedClients.N<br><br>* AuthorizerConfiguration.CustomJwtAuthorizer.DiscoveryUrl<br><br>* ClientToken<br><br>* EnableE2B<br><br>* EnableMcp<br><br>* IdleInstance<br><br>* MaxInstance<br><br>* TosMountConfig.CredentialType |
||[UpdateTool](https://docs.volcengine.com/docs/agentkit/updatetool-modifies-tool-description?) |新增请求参数：<br><br><br>* EnableE2B<br><br>* EnableMcp<br><br>* IdleInstance<br><br>* MaxInstance<br><br>* TosMountConfig.CredentialType |
||[GetTool](https://docs.volcengine.com/docs/agentkit/gettool-queries-tool-details) |新增返回数据：<br><br><br>* E2BTemplateId<br><br>* EnableE2B<br><br>* EnableMcp<br><br>* ErrorCode<br><br>* IdleInstance<br><br>* MaxInstance<br><br>* StatusMessage |
||[ListTools](https://docs.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |新增返回数据：<br><br><br>* AuthorizerConfiguration 结构<br><br>* ApiKeys 结构<br><br>* CpuMilli<br><br>* E2BTemplateId<br><br>* EnableE2B<br><br>* EnableMcp<br><br>* IdleInstance<br><br>* MemoryMb<br><br>* EndpointType<br><br>* DiskMB |
||[CreateSession](https://www.volcengine.com/docs/agentkit/createsession-creates-tool-session-instance) |新增请求参数：<br><br><br>* EfsMountConfigs.N.FilespaceName<br><br>* EfsMountConfigs.N.LocalMountPath<br><br>* EfsMountConfigs.N.ReadOnly |
||[GetSession](https://www.volcengine.com/docs/agentkit/getsession-queries-tool-session-details) |* 新增返回数据：<br><br>   * E2BSandboxId<br><br>   * EfsMountConfigs结构<br><br>* 删除返回数据：Name |
||[ListSessions](https://www.volcengine.com/docs/agentkit/listsessions-batch-queries-tool-session-details) |* 新增请求参数：<br><br>   * Metadata.N.Type<br><br>   * Source<br><br>* 新增返回数据：<br><br>   * SessionInfos[].AssignStatus<br><br>   * SessionInfos[].E2BSandboxId<br><br>   * SessionInfos[].Source<br><br>   * EfsMountConfigs 结构 |
||* [ListToolTypes](https://docs.volcengine.com/docs/agentkit/query-built-in-tool-types)<br><br>* [CreateSessionSnapshot](https://docs.volcengine.com/docs/agentkit/create-session-snapshot)<br><br>* [GetSessionSnapshot](https://docs.volcengine.com/docs/agentkit/get-session-snapshot-query-session-snapshot-detail)<br><br>* [ListSessionSnapshots](https://docs.volcengine.com/docs/agentkit/list-session-snapshots-query-snapshot-details)<br><br>* [CreateE2BAPIKey](https://docs.volcengine.com/docs/agentkit/create-e2b-api-key)<br><br>* [DeleteE2BAPIKey](https://docs.volcengine.com/docs/agentkit/delete-e2b-api-key)<br><br>* [ListE2BAPIKeys](https://docs.volcengine.com/docs/agentkit/list-e2b-api-keys-batch-query) |新增 API。 |

## 2026年10月21日

|模块 |接口名称 |变更记录 |
|---|---|---|
|沙箱实例 |[PauseSession](https://docs.volcengine.com/docs/agentkit/pause-session?lang=zh) |新增 API。 |
||[ResumeSession](https://docs.volcengine.com/docs/agentkit/resume-session?lang=zh) ||

## 2026年09月14日

|模块 |接口名称 |变更记录 |
|---|---|---|
|MCP |[ListMCPToolsets](https://docs.volcengine.com/docs/agentkit/listmcptoolsets-batch-queries-mcp-toolset-details) |* 新增请求参数：GatewayInstanceId<br><br>* 新增返回数据：EnableSharedInternetAccess、GatewayMode |
||[GetMCPService](https://docs.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details) |新增返回数据<br><br><br>* EnableSharedInternetAccess<br><br>* GatewayInstanceName<br><br>* BackendAccessType<br><br>* GatewayMode |
||[ListMCPServices](https://docs.volcengine.com/docs/agentkit/listmcpservices-batch-queries-mcp-service-details) |* 新增请求参数：GatewayInstanceId<br><br>* 新增返回数据：EnableSharedInternetAccess、CanDelete、GatewayMode、InboundAuthorizerConfiguration结构 |
||[CreateMCPService](https://docs.volcengine.com/docs/agentkit/createmcpservice-creates-mcp-services) |* 新增请求参数：GatewayInstanceId、BackendAccessType、GatewayMode<br><br>* 更新全量错误码信息 |
||[UpdateMCPToolset](https://docs.volcengine.com/docs/agentkit/updatemcptoolset-modifies-mcp-toolset-configuration) |新增错误码：<br><br>InvalidParameter.MCPServices、LimitExceeded.MaximumApiKeys、LimitExceeded.MinimumApiKeys、MissingParameter.ApiKeyLocation、MissingParameter.AuthorizerType、MissingParameter.DiscoveryUrl、MissingParameter.IsAllTools、MissingParameter.MCPServiceId、MissingParameter.MCPToolsetId、MissingParameter.Name、InvalidMCPService.NotFound |
||[DeleteMCPService](https://docs.volcengine.com/docs/agentkit/deletemcpservice-deletes-mcp-service) |新增错误码：<br><br>InvalidResource.NotFound、OperationDenied.ResourceLocked |
||[UpdateMCPTools](https://docs.volcengine.com/docs/agentkit/updatemcptools-modifies-api-information-associated-with-an-mcp-service) |* 新增请求参数：MCPToolsetId<br><br>* 错误码：<br><br>   * 更新：MissingParameter.MCPToolsetId<br><br>   * 新增：MissingParameter.Tools |
||[GetMCPToolset](https://docs.volcengine.com/docs/agentkit/getmcptoolset-queries-mcp-toolset-details) |新增返回数据：<br><br><br>* EnableSharedInternetAccess<br><br>* GatewayInstanceName<br><br>* GatewayInstanceId<br><br>* GatewayMode  |
||[DeleteMCPToolset](https://docs.volcengine.com/docs/agentkit/deletemcptoolset-deletes-mcp-toolset) |新增错误码：InvalidResource.NotFound |
||[CreateMCPToolset](https://docs.volcengine.com/docs/agentkit/createmcptoolset-creates-mcp-toolset) |* 新增请求参数：GatewayInstanceId、GatewayMode<br><br>* 错误码：<br><br>   * 新增：InvalidMCPService.NotFound、InternalError<br><br>   * 更新：InvalidParameter.MCPServices、LimitExceeded.MaximumApiKeys、LimitExceeded.MinimumMCPServiceIds、LimitExceeded.MinimumSubnetIds、MissingParameter.ApiKeyLocation、MissingParameter.ApiKeys、MissingParameter.AuthorizerType、MissingParameter.DiscoveryUrl、MissingParameter.IsAllTools、MissingParameter.Key、MissingParameter.MCPServiceId、MissingParameter.MCPServiceIds、MissingParameter.Mode、MissingParameter.Name、MissingParameter.NetworkConfiguration、MissingParameter.NetworkConfigurations、MissingParameter.NetworkType、MissingParameter.Path、MissingParameter.VpcId |

## 2026年09月09日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime) |新增请求参数：<br><br><br>* GatewayMode<br><br>* Gatewayinstanceld |
||[GetRuntime](https://docs.volcengine.com/docs/agentkit/getruntime-queries-runtime-details) |新增返回参数：<br><br><br>* GatewayMode<br><br>* Gatewayinstanceld |
||[ListRuntimes](https://docs.volcengine.com/docs/agentkit/listruntimes-batch-queries-runtime-details) |新增返回参数：<br><br><br>* GatewayMode<br><br>* Gatewayinstanceld<br><br>* RequestModifierConfig结构<br><br>* TosMountConfig结构 |

## 2026年07月17日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime)<br><br>[UpdateRuntime](https://www.volcengine.com/docs/agentkit/updateruntime-modifies-runtime-configuration) |新增请求参数：<br><br><br>* RequestModifierConfig.FunctionId<br><br>* RequestModifierConfig.Path<br><br>* TosMountConfig.Credentials.AccessKeyId<br><br>* TosMountConfig.Credentials.SecretAccessKey<br><br>* TosMountConfig.EnableTos<br><br>* TosMountConfig.MountPoints.N.BucketName<br><br>* TosMountConfig.MountPoints.N.BucketPath<br><br>* TosMountConfig.MountPoints.N.Endpoint<br><br>* TosMountConfig.MountPoints.N.LocalMountPath<br><br>* TosMountConfig.MountPoints.N.ReadOnly |
||[GetRuntime](https://docs.volcengine.com/docs/agentkit/getruntime-queries-runtime-details) |新增返回参数：RequestModifierConfig结构、TosMountConfig结构。 |
||[ListRuntimeVersions](https://docs.volcengine.com/docs/agentkit/listruntimeversions-queries-details-of-all-runtime-versions) |新增返回参数：TosMountConfig结构。 |
||[GetRuntimeReleaseStatus](https://docs.volcengine.com/docs/agentkit/getruntimereleasestatus-queries-runtime-release-status) |新增错误码：InvalidResourceStatus。 |
||[GetRuntimeVersion](https://docs.volcengine.com/docs/agentkit/getruntimeversion-queries-details-of-a-specific-runtime-version) |新增返回参数：TosMountConfig结构。 |
||[GetRuntimeWebshellEndpoint](https://docs.volcengine.com/docs/agentkit/getruntimewebshellendpoint-obtains-webshell-url-of-a-runtime-instance) |新增接口。 |
|Tool |[CreateTool](https://docs.volcengine.com/docs/agentkit/createtool-creates-tool)<br><br>[UpdateTool](https://docs.volcengine.com/docs/agentkit/updatetool-modifies-tool-description?)<br><br>[GetTool](https://docs.volcengine.com/docs/agentkit/gettool-queries-tool-details) |新增请求参数：EnableSnapshot。 |
||[ListTools](https://docs.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |新增返回数据：EnableSnapshot。 |
||[CreateSession](https://www.volcengine.com/docs/agentkit/createsession-creates-tool-session-instance) |新增请求参数：<br><br><br>* Envs.N.Key<br><br>* Envs.N.Value<br><br>* ImageInfo.Command<br><br>* ImageInfo.Image<br><br>* ImageInfo.Port<br><br>* Metadata.N.Key<br><br>* Metadata.N.Type<br><br>* Metadata.N.Value |
||[DeleteSession](https://www.volcengine.com/docs/agentkit/deletesession-deletes-session-instances-of-a-tool) |新增错误码：MissingParameter.ToolId、<br><br>InvalidResource.NotFound |
||[GetSession](https://www.volcengine.com/docs/agentkit/getsession-queries-tool-session-details) |新增返回数据：Metadata结构。 |
||[ListSessions](https://www.volcengine.com/docs/agentkit/listsessions-batch-queries-tool-session-details) |* 新增请求参数：Metadata.N.Key、Metadata.N.Value。<br><br>* 新增返回数据：Metadata结构。 |

## 2026年07月10日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Tool |[CreateTool](https://docs.volcengine.com/docs/agentkit/createtool-creates-tool)<br><br>[UpdateTool](https://docs.volcengine.com/docs/agentkit/updatetool-modifies-tool-description?) |变更请求参数：ToolType新增取值CodeEnv。 |
||[GetTool](https://docs.volcengine.com/docs/agentkit/gettool-queries-tool-details)<br><br>[ListTools](https://docs.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |变更返回参数：ToolType新增取值CodeEnv。 |

## 2026年03月06日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime)<br><br>[UpdateRuntime](https://www.volcengine.com/docs/agentkit/updateruntime-modifies-runtime-configuration) |新增请求参数：AgentSpaceId。 |
||[GetRuntime](https://www.volcengine.com/docs/agentkit/getruntime-queries-runtime-details)<br><br>[ListRuntimes](https://www.volcengine.com/docs/agentkit/listruntimes-batch-queries-runtime-details) |新增返回参数：AgentSpaceId。 |
|A2A |[全部](https://www.volcengine.com/docs/agentkit/a2a) |新增全部接口，用于管理A2A智能体和A2A智能体空间。 |

## 2026年02月28日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[ListRuntimeReleaseRecords](https://www.volcengine.com/docs/agentkit/listruntimereleaserecords-batchqueriesruntimereleaserecorddetails) |变更请求参数：OrderBy.Key取值CreateTime变更为CreationTime。 |
|Tool |[CreateTool](https://www.volcengine.com/docs/agentkit/createtool-creates-tool) |新增请求参数：CpuMilli。 |
||[GetTool](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details) |变更返回参数：ToolType新增取值VibeSkill。 |
||[UpdateTool](https://www.volcengine.com/docs/agentkit/updatetool-modifies-tool-description) |* 新增请求参数：CpuMilli、MemoryMb。<br><br>* 变更请求参数：ToolType新增取值VibeSkill。 |
||[ListTool](https://www.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |变更返回参数：ToolType新增取值VibeSkill。 |
||[GetSession](https://www.volcengine.com/docs/agentkit/getsession-queries-tool-session-details) |变更请求参数：ToolType新增取值VibeSkill。 |
||[ListSessions](https://www.volcengine.com/docs/agentkit/listsessions-batch-queries-tool-session-details) |变更返回参数：ToolType新增取值VibeSkill。 |
|SessionStore |[ListSessionStores](https://www.volcengine.com/docs/agentkit/listsessionstores-batch-queries-session-resource-details)<br><br>[GetSessionStore](https://www.volcengine.com/docs/agentkit/getsessionstore-queries-session-resource-details)<br><br>[DeleteSessionStore](https://www.volcengine.com/docs/agentkit/getsessionstore-queries-session-resource-details) |返回参数描述更新：Status、ProviderType。 |
||[AddSessionStore](https://www.volcengine.com/docs/agentkit/addsessionstore-imports-session-resources) |* 请求参数描述更新：ProviderType。<br><br>* 返回参数描述更新：Status、ProviderType。 |

## 2026年02月11日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime) |* 新增请求参数：LlmshieldAppId、SessionStoreId、Tags.N.Type。<br><br>* 请求参数描述更新：RoleName、Tags.N.Value、Tags.N.Key。<br><br>* 更新错误码：InvalidDescription.Malformed。 |
||[UpdateRuntime](https://www.volcengine.com/docs/agentkit/updateruntime-modifies-runtime-configuration) |* 新增请求参数：LlmshieldAppId、LlmshieldStatus、SessionStoreId、Tags.结构：Type。<br><br>* 错误码描述更新：InvalidDescription.Malformed |
||[ReleaseRuntime](https://www.volcengine.com/docs/agentkit/releaseruntime-updates-runtime-version) |新增请求参数：Description、RollingStep、TargetTrafficWeight。 |
||[GetRuntime](https://www.volcengine.com/docs/agentkit/getruntime-queries-runtime-details) |新增返回参数：LlmshieldAppId、SessionStoreId、Tags.结构：Type。 |
||[GetRuntimeVersion](https://www.volcengine.com/docs/agentkit/getruntimeversion-queries-details-of-a-specific-runtime-version) |新增返回参数：LlmshieldAppId、LlmshieldStatus、Tags.结构：Type、LinkedResources结构。 |
||[ListRuntimes](https://www.volcengine.com/docs/agentkit/listruntimes-batch-queries-runtime-details) |新增返回参数：SessionStoreId、Tags.结构：Type。 |
||[UpdateRuntimeRelease](https://www.volcengine.com/docs/agentkit/update-runtime-release-updates-runtime-release)<br><br>[ListRuntimeReleaseRecords](https://www.volcengine.com/docs/agentkit/listruntimereleaserecords-batchqueriesruntimereleaserecorddetails)<br><br>[AbortRuntimeRelease](https://www.volcengine.com/docs/agentkit/abortruntimerelease-cancels-runtime-release)<br><br>[GetRuntimeReleaseStatus](https://www.volcengine.com/docs/agentkit/getruntimereleasestatus-queries-runtime-release-status) |新增接口。 |
|Tool |[CreateTool](https://www.volcengine.com/docs/agentkit/createtool-creates-tool) |* 新增请求参数：ModelAgentName、SkillSpaceId、Tags.N.Type。<br><br>* 新增错误码：InvalidModelAgentName.Malformed。<br><br>* 错误码描述更新：InvalidDescription.Malformed。 |
||[UpdateTool](https://www.volcengine.com/docs/agentkit/updatetool-modifies-tool-description) |* 新增请求参数：ModelAgentName。<br><br>* 请求参数描述更新：TosMountConfig.EnableTos。<br><br>* 新增错误码：InvalidModelAgentName.Malformed、InvalidParameter.Port、InvalidParameter.ToolType、MissingParameter.ImageUrl。<br><br>* 错误码描述更新：InvalidDescription.Malformed。 |
||[GetTool](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details) |* 新增返回参数：ModelAgentName、SkillSpaceId、Tags.结构：Type。<br><br>* 返回参数描述更新：ReadOnly、EnableTos。 |
||[ListTools](https://www.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |新增返回参数：ModelAgentName、Tags.结构：Type。 |
||[CreateSession](https://www.volcengine.com/docs/agentkit/createsession-creates-tool-session-instance) |新增请求参数：TosMountPoints.N.结构。 |
||[GetSession](https://www.volcengine.com/docs/agentkit/getsession-queries-tool-session-details) |* 新增返回参数：TosMountPoints结构、SessionMeta结构。<br><br>* 新增错误码：InvalidResource.NotFound。 |
||[ListSessions](https://www.volcengine.com/docs/agentkit/listsessions-batch-queries-tool-session-details) ||
|SessionStore |[AddSessionStore](https://www.volcengine.com/docs/agentkit/addsessionstore-imports-session-resources)<br><br>[DeleteSessionStore](https://www.volcengine.com/docs/agentkit/deletesessionstore-deletes-session-resources)<br><br>[GetSessionStore](https://www.volcengine.com/docs/agentkit/getsessionstore-queries-session-resource-details)<br><br>[ListSessionStores](https://www.volcengine.com/docs/agentkit/listsessionstores-batch-queries-session-resource-details) |新增接口。 |
|Memory |[AddMemoryCollection](https://www.volcengine.com/docs/agentkit/addmemorycollection-imports-memories) |更新错误码描述：InvalidDescription.Malformed。 |
||[CreateMemoryCollection](https://www.volcengine.com/docs/agentkit/creatememorycollection-creates-memories) |* 新增请求参数：Tags.N.Type。<br><br>* 新增错误码：MissingParameter.StrategyName、MissingParameter.Strategies、InvalidParameter.UnsupportedStrategyType、InvalidParameter.StrategyName、InvalidParameter.MemoryCollectionName、InvalidParameter.InvalidSubnets、InvalidParameter.RedundantSubnet、QuotaExceeded.VikingMemories、InternalError。<br><br>* 更新错误码描述：InvalidDescription.Malformed。 |
||[UpdateMemoryCollection](https://www.volcengine.com/docs/agentkit/updatememory-modifies-memory-information) |* 更新错误码描述：InvalidDescription.Malformed。<br><br>* 新增错误码：InvalidParameter.InvalidSubnets、InvalidParameter.Mem0VpcConfig、InvalidParameter.UpdateVpcNotAllowed、OperationDenied.TooManyVpcUpdates、InvalidResource.NotFound。 |
||[GetMemoryCollection](https://www.volcengine.com/docs/agentkit/getmemorycollection-queries-memory-details) |* 新增返回参数：Tags.结构：Type。<br><br>* 新增错误码：InvalidResource.NotFound。 |
||[ListMemoryCollections](https://www.volcengine.com/docs/agentkit/listmemorycollections-batch-queries-memory-details) |新增返回参数：Tags.结构：Type。 |
|KnowledgeBase |[AddKnowledgeBase](https://www.volcengine.com/docs/agentkit/addknowledgebase-imports-knowledge-bases)<br><br>[UpdateKnowledgeBase](https://www.volcengine.com/docs/agentkit/updateknowledgebase-updates-knowledge-base) |更新错误码描述：InvalidDescription.Malformed。 |
|MCP |[CreateMCPService](https://www.volcengine.com/docs/agentkit/createmcpservice-creates-mcp-services) |新增请求参数：RoleName、Tags.N.Type。 |
||[ListMCPServices](https://www.volcengine.com/docs/agentkit/listmcpservices-batch-queries-mcp-service-details) |新增返回参数：Tags.结构：Type。 |
||[GetMCPService](https://www.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details) |新增返回参数：AssociatedMCPToolsets、RoleName、Tags.结构：Type。 |
||[CreateMCPToolset](https://www.volcengine.com/docs/agentkit/createmcptoolset-creates-mcp-toolset) |* 新增请求参数：MCPServices.N.IsAllTools、MCPServices.N.MCPServiceId、MCPServices.N.MCPTools.N.Description、MCPServices.N.MCPTools.N.Name、MCPServices.N.MCPTools.N.Tags.N、Mode、Tags.N.Type。<br><br>* 新增错误码：MissingParameter.MCPServiceId、MissingParameter.IsAllTools、MissingParameter.MCPServices、MissingParameter.Mode。 |
||[ListMCPToolsets](https://www.volcengine.com/docs/agentkit/listmcptoolsets-batch-queries-mcp-toolset-details) |新增返回参数：IsAllTools、Mode、Tags.结构：Type。 |
||[GetMCPToolset](https://www.volcengine.com/docs/agentkit/getmcptoolset-queries-mcp-toolset-details) |新增返回参数：IsAllTools、Mode、Tags.结构：Type。 |
||[UpdateMCPToolset](https://www.volcengine.com/docs/agentkit/updatemcptoolset-modifies-mcp-toolset-configuration) |* 新增请求参数：MCPServices.N.IsAllTools、MCPServices.N.MCPServiceId、MCPServices.N.MCPTools.N.Description、MCPServices.N.MCPTools.N.Name、MCPServices.N.MCPTools.N.Tags.N、Mode。<br><br>* 新增错误码：MissingParameter.IsAllTools、MissingParameter.MCPServiceId。 |
||[ListMCPToolsetTools](https://www.volcengine.com/docs/agentkit/listmcptoolsettools-queries-tools-in-an-mcp-toolset) |新增接口，用于查询MCP工具集中的工具。 |
|Skill |[GetSharingSkill](https://www.volcengine.com/docs/agentkit/getsharingskill-queries-preset-skill-details)<br><br>[ListSharingSkills](https://www.volcengine.com/docs/agentkit/listsharingskills-batch-queries-shared-skill-details)<br><br>[GetSharingSkillVersion](https://www.volcengine.com/docs/agentkit/getsharingskillversion-queries-preset-skill-version-details)<br><br>[ListSharingSkillVersions](https://www.volcengine.com/docs/agentkit/listsharingskillversions-batch-queries-preset-skill-version-information)<br><br>[ListSkillSpacesBySharingSkill](https://www.volcengine.com/docs/agentkit/listskillspacesbysharingskill-query-spaces-a-preset-skill-has-joined) |新增接口，用于查询预置Skill。 |
|Tags |[TagResources](https://www.volcengine.com/docs/agentkit/tagresources-adds-user-tags) |新增请求参数：Tags.N.Type。 |

## 2026年02月05日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Tool |[AsyncExecCommand](https://www.volcengine.com/docs/agentkit/asyncexeccommand-asynchronously-executes-a-shell-command-in-a-tool) |新增接口，用于在工具的沙箱环境中异步执行一条Shell命令。 |
||[ViewAsyncCommand](https://www.volcengine.com/docs/agentkit/viewasynccommand-queries-the-execution-result-of-an-asynchronous-command) |新增接口，用于查询异步命令执行结果，包括执行状态、输出和退出码。 |

## 2026年01月28日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime) |新增请求参数：NetworkConfiguration.VpcConfiguration.EnableSharedInternetAccess。 |
||[GetRuntime](https://www.volcengine.com/docs/agentkit/getruntime-queries-runtime-details)<br><br>[ListRuntimes](https://www.volcengine.com/docs/agentkit/listruntimes-batch-queries-runtime-details) |新增返回参数：NetworkConfigurations.VpcConfiguration.EnableSharedInternetAccess。 |
|Tool |[CreateTool](https://www.volcengine.com/docs/agentkit/createtool-creates-tool) |新增请求参数：NetworkConfiguration.VpcConfiguration.EnableSharedInternetAccess。 |
||[CreateTool](https://www.volcengine.com/docs/agentkit/createtool-creates-tool)<br><br>[UpdateTool](https://www.volcengine.com/docs/agentkit/updatetool-modifies-tool-description) |新增请求参数：<br><br><br>* TosMountConfig.结构：<br><br>   * EnableTos。<br><br>   * Credentials结构：AccessKeyId、SecretAccessKey。<br><br>   * MountPoints.N结构：BucketName、BucketPath、Endpoint、LocalMountPath、ReadOnly。 |
||[GetTool](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details)<br><br>[ListTools](https://www.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |新增返回参数：NetworkConfigurations.VpcConfiguration.EnableSharedInternetAccess。 |
||[GetTool](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details) |新增返回参数：<br><br><br>* TosMountConfig.结构：<br><br>   * EnableTos。<br><br>   * Credentials结构：AccessKeyId、SecretAccessKey。<br><br>   * MountPoints.N结构：BucketName、BucketPath、Endpoint、LocalMountPath、ReadOnly。 |

## 2026年01月21日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Skill |[CreateSkill](https://www.volcengine.com/docs/agentkit/createskill-create-a-skill)<br><br>[CreateSkillSpace](https://www.volcengine.com/docs/agentkit/createskillspace-creates-a-skills-space) |新增请求和返回参数：Tags结构。 |
||[GetSkill](https://www.volcengine.com/docs/agentkit/getskill-queries-skill-details)<br><br>[GetSkillSpace](https://www.volcengine.com/docs/agentkit/getskillspace-queries-details-of-a-skills-space) |新增返回参数：Tags结构。 |
||[ListSkills](https://www.volcengine.com/docs/agentkit/listskills-batch-queries-details-of-multiple-skills)<br><br>[ListSkillSpaces](https://www.volcengine.com/docs/agentkit/listskillspaces-batch-queries-skills-space-details) |* 新增请求参数：TagFilters结构。<br><br>* 新增返回参数：Tags结构。 |

## 2026年01月16日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime) |新增错误码：InvalidParameter.RoleName。 |
||[GetRuntimeInstanceLogs](https://www.volcengine.com/docs/agentkit/getruntimeinstancelogs-queries-runtime-logs)<br><br>[ListRuntimeInstances](https://www.volcengine.com/docs/agentkit/listruntimeinstances-queries-runtime-instance-information) |新增接口。 |
|Tool |[CreateSession](https://www.volcengine.com/docs/agentkit/createsession-creates-tool-session-instance) |新增错误码：InvalidParameter.DuplicateUserSessionId、InvalidParameter.Ttl、InvalidResourceStatus、InvalidResource.NotFound。 |
|MCP |[CreateMCPService](https://www.volcengine.com/docs/agentkit/createmcpservice-creates-mcp-services)<br><br>[UpdateMCPService](https://www.volcengine.com/docs/agentkit/updatemcpservice-modifies-mcp-service-configuration) |* 新增请求参数：<br><br>   * BackendConfiguration.EcsConfiguration.Instances.结构：N.InstanceId、N.Ip、N.Port。<br><br>   * BackendConfiguration.VkeConfiguration结构：ClusterId、Namespace、Port、ServiceName。<br><br>   * OutboundAuthorizerConfiguration.Authorizer.IdentityAuthorizer结构：CredentialProviderName、ProviderType。<br><br>* 变更请求参数：<br><br>   * BackendType新增取值：ECS、VKE。<br><br>   * OutboundAuthorizerConfiguration.AuthorizerType新增取值：Identity。<br><br>* 新增错误码：LimitExceeded.MaximumPort、LimitExceeded.MinimumPort。 |
||[GetMCPService](https://www.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details) |* 新增返回参数：<br><br>   * MCPService结构：EcsConfiguration、VkeConfiguration。<br><br>   * OutboundAuthorizerConfiguration结构：IdentityAuthorizer。<br><br>* 变更返回参数：<br><br>   * BackendType新增取值：ECS、VKE。<br><br>   * OutboundAuthorizerConfiguration.AuthorizerType新增取值：Identity。 |
|Skills |全部 |新增全部接口，用于管理Skills和Skills空间。 |

## 2026年01月08日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Tool |[InvokeTool](https://www.volcengine.com/docs/agentkit/invoketool-executes-command-in-a-tool) |新增接口。 |
|MCP |[GetMCPService](https://www.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details) |新增响应参数：FailedLogFileUrl。 |
||[GetMCPService](https://www.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details)<br><br>[ListMCPServices](https://www.volcengine.com/docs/agentkit/listmcpservices-batch-queries-mcp-service-details)<br><br>[GetMCPToolset](https://www.volcengine.com/docs/agentkit/getmcptoolset-queries-mcp-toolset-details)<br><br>[ListMCPToolsets](https://www.volcengine.com/docs/agentkit/listmcptoolsets-batch-queries-mcp-toolset-details) |变更请求参数：Status新增取值Error。 |

## 2025年12月15日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime) |* 新增请求参数：CpuMilli、MaxConcurrency、MaxInstance、MemoryMb、MinInstance。<br><br>* 新增错误码：MissingParameter.EnableLog、InvalidKey.Malformed。 |
||[UpdateRuntime](https://www.volcengine.com/docs/agentkit/updateruntime-modifies-runtime-configuration) |* 新增请求参数：CpuMilli、MaxConcurrency、MaxInstance、MemoryMb、MinInstance。<br><br>* 变更请求参数：Envs.N.Value变更为可选。<br><br>* 新增错误码：InvalidKey.Malformed。 |
||[GetRuntimeVersion](https://www.volcengine.com/docs/agentkit/getruntimeversion-queries-details-of-a-specific-runtime-version) |新增响应参数：MaxConcurrency。 |
||[GetRuntime](https://www.volcengine.com/docs/agentkit/getruntime-queries-runtime-details) |新增响应参数：MaxConcurrency、MaxInstance、MinInstance。 |
|Tool |[CreateTool](https://www.volcengine.com/docs/agentkit/createtool-creates-tool) |* 新增请求参数：ApmplusEnable、Command、Envs.N.Key、Envs.N.Value、ImageUrl、Port。<br><br>* 变更请求参数：ToolType新增取值Skill、Private。<br><br>* 新增错误码：MissingParameter.EnableLog、InvalidKey.Malformed。 |
||[UpdateTool](https://www.volcengine.com/docs/agentkit/updatetool-modifies-tool-description) |* 新增请求参数：ApmplusEnable、Command、Envs.N.Key、Envs.N.Value、ImageUrl、Port、ToolType。<br><br>* 变更请求参数：ToolType新增取值Skill、Private。<br><br>* 新增错误码：InvalidKey.Malformed、MissingParameter.Key、InvalidResourceStatus、InvalidResource.NotFound。 |
||[GetTool](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details) |* 变更请求参数：ToolId变更为必选。<br><br>* 新增响应参数：ApmplusEnable、Command、Envs、ImageUrl、Port。<br><br>* 变更响应参数：ToolType新增取值Skill、Private，Status新增取值Updating。<br><br>* 新增错误码：MissingParameter.ToolId。 |
||[ListTools](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details) |* 变更请求参数：Filters.N.Values.N的过滤字段Status新增取值Updating。<br><br>* 新增响应参数：ApmplusEnable、Command、Envs、ImageUrl、Port。<br><br>* 变更响应参数：ToolType新增取值Skill、Private，Status新增取值Updating。 |
||[ListSessions](https://www.volcengine.com/docs/agentkit/listsessions-batch-queries-tool-session-details) |变更响应参数：ToolType新增取值Skill、Private。 |
||[GetSession](https://www.volcengine.com/docs/agentkit/getsession-queries-tool-session-details) |* 变更响应参数：ToolType新增取值Skill、Private。<br><br>* 新增响应参数：UserSessionId。 |
|MCP |[CreateMCPService](https://www.volcengine.com/docs/agentkit/createmcpservice-creates-mcp-services) |新增请求参数：BackendConfiguration.CustomMcpConfiguration.EnableApmplus、BackendConfiguration.CustomConfiguration.TlsSettings.TlsMode。 |
||[UpdateMCPService](https://www.volcengine.com/docs/agentkit/updatemcpservice-modifies-mcp-service-configuration) |* 新增请求参数：BackendConfiguration.CustomMcpConfiguration.EnableApmplus、BackendConfiguration.CustomConfiguration.TlsSettings.TlsMode、InboundAuthorizerConfiguration.Authorizer.CustomJwtAuthorizer.AllowedClients.N、InboundAuthorizerConfiguration.Authorizer.CustomJwtAuthorizer.DiscoveryUrl。<br><br>* 变更请求参数：InboundAuthorizerConfiguration.AuthorizerType新增取值CustomJWT。<br><br>* 新增错误码：InvalidArgument。 |
||[GetMCPService](https://www.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details) |新增响应参数：EnableApmplus。 |

## 2025年11月30日

|模块 |接口名称 |变更记录 |
|---|---|---|
|Runtime |[CreateRuntime](https://www.volcengine.com/docs/agentkit/createruntime-creates-a-runtime) |* 请求参数ArtifactType新增取值：public_image。<br><br>* 新增请求参数：<br><br>   * KnowledgeId、MCPToolsetId、MemoryId、ToolId、ModelAgentName、ProjectName、RoleName、Tags.N.Key、Tags.N.Value。<br><br>   * AuthorizerConfiguration结构：<br><br>      * CustomJwtAuthorizer.DiscoveryUrl、CustomJwtAuthorizer.AllowedClients.N。<br><br>   * NetworkConfiguration结构：<br><br>      * EnablePrivateNetwork、EnablePublicNetwork、VpcConfiguration.SubnetIds.N、VpcConfiguration.VpcId。<br><br>* 新增错误码：LimitExceeded.MaximumSubnetIds、LimitExceeded.MinimumSubnetIds、MissingParameter.NetworkConfiguration、MissingParameter.VpcId、InvalidParameter.ArtifactType、InvalidParameter.ArtifactUrl、QuotaExceeded.Runtime、InvalidParameter.DuplicateName。 |
||[UpdateRuntime](https://www.volcengine.com/docs/agentkit/updateruntime-modifies-runtime-configuration) |* 新增请求参数：<br><br>   * ArtifactType、KnowledgeId、MCPToolsetId、MemoryId、ToolId、ModelAgentName、Tags.N.Key、Tags.N.Value。<br><br>* 新增错误码：InvalidAgentKitRuntime.NotFound。 |
||[ListRuntimes](https://www.volcengine.com/docs/agentkit/listruntimes-batch-queries-runtime-details) |* 新增请求参数：ProjectName、TagFilters.N.Key、TagFilters.N.Values.N。<br><br>* 返回参数ArtifactType新增取值：public_image。<br><br>* 新增返回参数：KnowledgeId、MCPToolsetId、MemoryId、ToolId、NetworkConfigurations、CustomJwtAuthorizer、ProjectName。 |
||[ListRuntimeVersions](https://www.volcengine.com/docs/agentkit/listruntimeversions-queries-details-of-all-runtime-versions) |* 新增返回参数：CustomJwtAuthorizer。<br><br>* 返回参数ArtifactType新增取值：public_image。 |
||[GetRuntime](https://www.volcengine.com/docs/agentkit/listruntimeversions-queries-details-of-all-runtime-versions) |新增返回参数：FailedLogFileUrl、KnowledgeId、MCPToolsetId、MemoryId、ToolId、ModelAgentName、NetworkConfigurations、ToolId、CustomJwtAuthorizer、ProjectName、Tags。 |
||[GetRuntimeVersion](https://www.volcengine.com/docs/agentkit/getruntimeversion-queries-details-of-a-specific-runtime-version) |新增返回参数：CustomJwtAuthorizer、MemoryMb、ModelAgentName、Tags。 |
|Tool |[CreateTool](https://www.volcengine.com/docs/agentkit/createtool-creates-tool) |* 新增请求参数：<br><br>   * ProjectName、RoleName、Tags.N.Key、Tags.N.Value。<br><br>   * AuthorizerConfiguration结构：<br><br>      * KeyAuth.ApiKey、KeyAuth.ApiKeyLocation、KeyAuth.ApiKeyName。<br><br>   * NetworkConfiguration结构：<br><br>      * EnablePrivateNetwork、EnablePublicNetwork、VpcConfiguration.SubnetIds.N、VpcConfiguration.VpcId、SecurityGroupIds.N。<br><br>* 新增错误码：LimitExceeded.MinimumSubnetIds、LimitExceeded.MaximumSubnetIds、MissingParameter.AuthorizerConfiguration、MissingParameter.NetworkConfiguration、MissingParameter.VpcId。 |
||[GetTool](https://www.volcengine.com/docs/agentkit/gettool-queries-tool-details) |* 新增响应参数：AssociatedRuntimes、AuthorizerConfiguration、NetworkConfigurations、ProjectName、RoleName、Tags。<br><br>* 新增错误码：InvalidResource.NotFound。 |
||[ListTools](https://www.volcengine.com/docs/agentkit/listtools-batch-queries-tool-details) |* 新增请求参数：ProjectName、TagFilters.N.Key、TagFilters.N.Values.N。<br><br>* 新增返回参数：Tools、Tags、NetworkConfigurations、ProjectName、RoleName。<br><br>* 新增错误码：LimitExceeded.MaximumFilters、InvalidTagFilterKey.Malformed。 |
||[CreateSession](https://www.volcengine.com/docs/agentkit/createsession-creates-tool-session-instance) |* 新增请求参数：TtlUnit、UserSessionId。<br><br>* 新增响应参数：UserSessionId。 |
||[ListSessions](https://www.volcengine.com/docs/agentkit/listsessions-batch-queries-tool-session-details) |* 新增返回参数：SessionInfos。<br><br>* 新增错误码LimitExceeded.MaximumFilters、InvalidResource.NotFound。 |
||[SetSessionTtl](https://www.volcengine.com/docs/agentkit/setsessionttl-configures-ttl-for-session-instance) |* 新增请求参数：TtlUnit。<br><br>* 新增错误码 *：* InvalidParameter.Ttl、InvalidResource.NotFound。 |
||[GetSessionLogs](https://www.volcengine.com/docs/agentkit/getsessionlogs-views-tool-session-logs) |新增接口。 |
|Knowledge |[ListKnowledgeBases](https://www.volcengine.com/docs/agentkit/listknowledgebases-batch-queries-knowledge-base-details) |* 新增请求参数：ProjectName。<br><br>* 新增响应参数：AssociatedRuntimes、NetworkConfiguration、ProjectName、Region。 |
||[GetKnowledgeConnectionInfo](https://www.volcengine.com/docs/agentkit/getknowledgeconnectioninfo-queries-knowledge-details) |* 新增响应参数：AddrType、Status、VpcId、VpcName。<br><br>* 新增错误码：InvalidResource.NotFound。 |
||[UpdateKnowledgeBase](https://www.volcengine.com/docs/agentkit/updateknowledgebase-updates-knowledge-base)<br><br>[GetKnowledgeBase](https://www.volcengine.com/docs/agentkit/getknowledgebase-queries-knowledge-base-information) |新增接口。 |
|Memory |[AddMemoryCollection](https://www.volcengine.com/docs/agentkit/getmemorycollection-queries-memory-details) |* 新增请求参数：Collections.N.ProjectName。<br><br>* 新增错误码；InvalidProjectName.Malformed、InvalidRegion.Malformed、LimitExceeded.MaximumCollections。 |
||[CreateMemoryCollection](https://www.volcengine.com/docs/agentkit/creatememorycollection-creates-memories) |* 新增请求参数：ProjectName、Tags.N.Key、Tags.N.Value、VpcConfig.SubnetIds.N、VpcConfig.VpcId。<br><br>* 新增错误码：InvalidProjectName.Malformed、LimitExceeded.MaximumTags、LimitExceeded.MinimumSubnetIds、MissingParameter.Key、MissingParameter.VpcId。 |
||[GetMemoryCollection](https://www.volcengine.com/docs/agentkit/getmemorycollection-queries-memory-details) |新增响应参数：AssociatedRuntimes、VpcConfig、ProjectName、Region、Tags。 |
||[GetMemoryConnectionInfo](https://www.volcengine.com/docs/agentkit/getmemoryconnectioninfo-queries-memory-ltm-retrieval-strategy-details) |新增响应参数：AddrType、Status、VpcId。 |
||[ListMemoryCollections](https://www.volcengine.com/docs/agentkit/listmemorycollections-batch-queries-memory-details) |* 新增请求参数：ProjectName、TagFilters.N.Key、TagFilters.N.Values.N。<br><br>* 新增响应参数：AssociatedRuntimes、NetworkConfiguration、ProjectName、Region、Tags。<br><br>* 新增错误码：InvalidProjectName.Malformed、LimitExceeded.MaximumFilters。 |
||[UpdateMemoryCollection](https://www.volcengine.com/docs/agentkit/updatememory-modifies-memory-information) |* 新增请求参数：VpcConfig.SubnetIds.N、VpcConfig.VpcId。<br><br>* 新增错误码：LimitExceeded.MinimumSubnetIds、MissingParameter.VpcId。 |
|MCP |[CreateMCPService](https://www.volcengine.com/docs/agentkit/createmcpservice-creates-mcp-services) |* 新增请求参数：<br><br>   * ProjectName、Tags.N.Key、Tags.N.Value。<br><br>   * BackendConfiguration结构：<br><br>      * CustomMcpConfiguration.FunctionId、CustomMcpConfiguration.FunctionName、CustomMcpConfiguration.PrivatePackage.Command、CustomMcpConfiguration.PrivatePackage.Envs.N.Key、CustomMcpConfiguration.PrivatePackage.Envs.N.Value、CustomMcpConfiguration.PrivatePackage.ImageUrl、CustomMcpConfiguration.PublicPackage.McpType、CustomMcpConfiguration.PublicPackage.PackageManagerType、CustomMcpConfiguration.PublicPackage.RawConfig。<br><br>   * InboundAuthorizerConfiguration结构：<br><br>      * Authorizer.CustomJwtAuthorizer.DiscoveryUrl、Authorizer.CustomJwtAuthorizer.AllowedClients.N。<br><br>   * NetworkConfiguration结构：<br><br>      * EnablePrivateNetwork、EnablePublicNetwork、VpcConfiguration.SecurityGroupIds.N、VpcConfiguration.SubnetIds.N、VpcConfiguration.VpcId。<br><br>* 请求参数BackendType新增取值：CustomPublic、CustomPrivate。<br><br>* 新增错误码：InvalidMcpType.Malformed、InvalidPackageManagerType.Malformed、LimitExceeded.MaximumSubnetIds、LimitExceeded.MinimumSubnetIds、MissingParameter.Key、MissingParameter.NetworkConfiguration、MissingParameter.VpcId、MissingParameter.Domain。 |
||[CreateMCPToolset](https://www.volcengine.com/docs/agentkit/createmcptoolset-creates-mcp-toolset) |* 新增请求参数：<br><br>   * ProjectName、Tags.N.Key、Tags.N.Value。<br><br>   * AuthorizerConfiguration结构：<br><br>      * Authorizer.CustomJwtAuthorizer.AllowedClients.N、Authorizer.CustomJwtAuthorizer.DiscoveryUrl。<br><br>   * NetworkConfiguration结构：<br><br>      * EnablePrivateNetwork、EnablePublicNetwork、VpcConfiguration.SecurityGroupIds.N、VpcConfiguration.SubnetIds.N、VpcConfiguration.VpcId。<br><br>* 新增错误码；LimitExceeded.MaximumSubnetIds、MissingParameter.Key、MissingParameter.NetworkConfiguration、LimitExceeded.MinimumSubnetIds、MissingParameter.VpcId、InvalidMCPService.NotFound。 |
||[GetMCPService](https://www.volcengine.com/docs/agentkit/getmcpservice-queries-mcp-service-details) |* 新增返回参数：CustomMcpConfiguration、CustomJwtAuthorizer、VpcConfiguration、ProjectName、Status、Tags。<br><br>* 返回参数NetworkType新增取值Private。<br><br>* 新增错误码：InvalidResource.NotFound。 |
||[GetMCPToolset](https://www.volcengine.com/docs/agentkit/getmcptoolset-queries-mcp-toolset-details) |* 新增返回参数：AssociatedRuntimes、CustomJwtAuthorizer、VpcConfiguration、ProjectName、Tags。<br><br>* 返回参数NetworkType新增取值Private。<br><br>* 新增错误码：InvalidResource.NotFound。 |
||[ListMCPServices](https://www.volcengine.com/docs/agentkit/listmcpservices-batch-queries-mcp-service-details) |* 新增请求参数：ProjectName、TagFilters.N.Key、TagFilters.N.Values.N。<br><br>* 新增返回参数：VpcConfiguration、ProjectName、Tags。<br><br>* 返回参数NetworkType新增取值Private。 |
||[ListMCPToolsets](https://www.volcengine.com/docs/agentkit/listmcptoolsets-batch-queries-mcp-toolset-details) |* 新增请求参数：ProjectName、TagFilters.N.Key、TagFilters.N.Values.N。<br><br>* 新增返回参数：VpcConfiguration、ProjectName、Tags。<br><br>* 返回参数NetworkType新增取值Private。 |
||[UpdateMCPService](https://www.volcengine.com/docs/agentkit/updatemcpservice-modifies-mcp-service-configuration) |* 新增请求参数：<br><br>   * BackendConfiguration结构：<br><br>      * CustomMcpConfiguration.FunctionId、CustomMcpConfiguration.FunctionName、CustomMcpConfiguration.PrivatePackage.Command、CustomMcpConfiguration.PrivatePackage.Envs.N.Key、CustomMcpConfiguration.PrivatePackage.Envs.N.Value、CustomMcpConfiguration.PrivatePackage.ImageUrl、CustomMcpConfiguration.PublicPackage.McpType、CustomMcpConfiguration.PublicPackage.PackageManagerType、CustomMcpConfiguration.PublicPackage.RawConfig。<br><br>   * InboundAuthorizerConfiguration结构：<br><br>      * Authorizer.CustomJwtAuthorizer.DiscoveryUrl、Authorizer.CustomJwtAuthorizer.AllowedClients.N。<br><br>* 新增错误码：InvalidMcpType.Malformed、InvalidPackageManagerType.Malformed、MissingParameter.BackendType、MissingParameter.Domain。 |
|标签 |[TagResources](https://www.volcengine.com/docs/agentkit/tagresources-adds-user-tags)<br><br>[UntagResources](https://www.volcengine.com/docs/agentkit/untagresources-deletes-user-tags)<br><br>[ListTagsForResources](https://www.volcengine.com/docs/agentkit/listtagsforresources-queries-resources-with-tags) |新增接口。 |

## 2025年10月30日

|模块 |接口名称 |变更记录 |
|---|---|---|
|AgentKit |全量 |首次开放OpenAPI，支持通过调用OpenAPI创建、修改、删除资源。 |
