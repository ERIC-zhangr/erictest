# Microsoft Foundry

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/

API Version:v1

## Service endpoints

URL:`{project_endpoint}`

You can copy your project endpoint from the Microsoft Foundry portal at ai.azure.com

Variables:

- `project_endpoint`
    - Microsoft Foundry project endpoint in the form "https://{foundry-resource-name}.services.ai.azure.com/api/projects/{project-name}"

## Authentication

### OAuth2Auth
`oauth2`

Scopes:`https://ai.azure.com/.default`

Flows:

Flow:`implicit`

Authorization URL:https://login.microsoftonline.com/common/oauth2/v2.0/authorize

## Operations

### Agent Conversations

 14 Operations 

- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-list-agent-conversations)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation)
- [delete/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-delete-agent-conversation)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/audio](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-audio)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/audio/content](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-audio-content)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/items](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-list-agent-conversation-items)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/items/{item\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-item)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/items/{item\_id}/audio](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-audio-item)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/items/{item\_id}/audio/content](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-audio-item-content)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/items/{item\_id}/audio/generated](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-generated-audio-item)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/items/{item\_id}/audio/generated/content](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-generated-audio-item-content)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/responses](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-list-agent-conversation-responses)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/responses/{response\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-get-agent-conversation-response)
- [get/agents/{agent\_name}/endpoint/protocols/voice/conversations/{conversation\_id}/responses/{response\_id}/items](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-conversations-list-agent-conversation-response-items)

### Agent Insight Monitors

 13 Operations 

- [get/agent\_insight\_monitors](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-list)
- [post/agent\_insight\_monitors](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-create)
- [get/agent\_insight\_monitors/{monitor\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-get)
- [delete/agent\_insight\_monitors/{monitor\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-delete)
- [patch/agent\_insight\_monitors/{monitor\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-update)
- [get/agent\_insight\_monitors/{monitor\_id}/insights](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-list-insights)
- [get/agent\_insight\_monitors/{monitor\_id}/insights/{insight\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-get-insight)
- [patch/agent\_insight\_monitors/{monitor\_id}/insights/{insight\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-update-insight)
- [get/agent\_insight\_monitors/{monitor\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-list-runs)
- [post/agent\_insight\_monitors/{monitor\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-create-run)
- [get/agent\_insight\_monitors/{monitor\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-get-run)
- [post/agent\_insight\_monitors/{monitor\_id}/runs/{run\_id}:cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-cancel-run)
- [post/agent\_insight\_monitors/{monitor\_id}:reset](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-insight-monitors-reset)

### Agent Invocations

 4 Operations 

- [post/agents/{agent\_name}/endpoint/protocols/invocations](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-invocations-create-agent-invocation)
- [get/agents/{agent\_name}/endpoint/protocols/invocations/docs/openapi.json](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-invocations-get-agent-invocation-open-api-spec)
- [get/agents/{agent\_name}/endpoint/protocols/invocations/{invocation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-invocations-get-agent-invocation)
- [post/agents/{agent\_name}/endpoint/protocols/invocations/{invocation\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-invocations-cancel-agent-invocation)

### Agent Invocations WebSocket

 1 Operation 

- [get/agents/{agent\_name}/endpoint/protocols/invocations\_ws](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-websocket-connect-endpoint-websocket)

### Agent Live Conversations

 9 Operations 

- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-list-live-agent-conversations)
- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-get-live-agent-conversation)
- [delete/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-delete-live-agent-conversation)
- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}/audio](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-get-live-agent-conversation-audio)
- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}/audio/content](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-get-live-agent-conversation-audio-content)
- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}/items](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-list-live-agent-conversation-items)
- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}/items/{item\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-get-live-agent-conversation-item)
- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}/items/{item\_id}/audio](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-get-live-agent-conversation-audio-item)
- [get/agents/{agent\_name}/endpoint/protocols/voice/live/conversations/{conversation\_id}/items/{item\_id}/audio/content](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-endpoint-live-conversations-get-live-agent-conversation-audio-item-content)

### Agent Microsoft 365 Publishing

 3 Operations 

- [post/agents/{agent\_name}/microsoft365/publish](https://learn.microsoft.com/en-us/azure/foundry/reference/microsoft365-publishing-publish-agent-to-microsoft365)
- [get/agents/{agent\_name}/microsoft365/publishdefaults](https://learn.microsoft.com/en-us/azure/foundry/reference/microsoft365-publishing-get-microsoft365-publish-defaults)
- [post/agents/{agent\_name}/microsoft365/zip](https://learn.microsoft.com/en-us/azure/foundry/reference/microsoft365-publishing-get-microsoft365-app-package)

### Agent Session Files

 4 Operations 

- [get/agents/{agent\_name}/endpoint/sessions/{agent\_session\_id}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-session-files-list-session-files)
- [delete/agents/{agent\_name}/endpoint/sessions/{agent\_session\_id}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-session-files-delete-session-file)
- [get/agents/{agent\_name}/endpoint/sessions/{agent\_session\_id}/files/content](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-session-files-download-session-file)
- [put/agents/{agent\_name}/endpoint/sessions/{agent\_session\_id}/files/content](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-session-files-upload-session-file)

### Agent Sessions

 6 Operations 

- [get/agents/{agent\_name}/endpoint/sessions](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-list-sessions)
- [post/agents/{agent\_name}/endpoint/sessions](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-create-session)
- [get/agents/{agent\_name}/endpoint/sessions/{session\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-get-session)
- [delete/agents/{agent\_name}/endpoint/sessions/{session\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-delete-session)
- [post/agents/{agent\_name}/endpoint/sessions/{session\_id}:stop](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-stop-session)
- [get/agents/{agent\_name}/versions/{agent\_version}/sessions/{session\_id}:logstream](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-get-session-log-stream)

### Agent Telephony

 16 Operations 

- [get/agents/{agent\_name}/telephony/bindings](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-list-telephony-bindings)
- [post/agents/{agent\_name}/telephony/bindings](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-create-telephony-binding)
- [get/agents/{agent\_name}/telephony/bindings/{binding\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-get-telephony-binding)
- [delete/agents/{agent\_name}/telephony/bindings/{binding\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-delete-telephony-binding)
- [patch/agents/{agent\_name}/telephony/bindings/{binding\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-update-telephony-binding)
- [get/agents/{agent\_name}/telephony/calls](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-list-telephony-calls)
- [get/agents/{agent\_name}/telephony/calls/{call\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-get-telephony-call)
- [post/agents/{agent\_name}/telephony/calls/{call\_id}:end](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-end-telephony-call)
- [post/agents/{agent\_name}/telephony/calls/{call\_id}:transfer](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-transfer-telephony-call)
- [get/agents/{agent\_name}/telephony/transfer\_targets](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-get-telephony-transfer-targets)
- [put/agents/{agent\_name}/telephony/transfer\_targets](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-replace-telephony-transfer-targets)
- [get/agents/{agent\_name}/telephony\_call\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-list-telephony-call-jobs)
- [post/agents/{agent\_name}/telephony\_call\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-create-telephony-call-job)
- [get/agents/{agent\_name}/telephony\_call\_jobs/{call\_job\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-get-telephony-call-job)
- [delete/agents/{agent\_name}/telephony\_call\_jobs/{call\_job\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-delete-telephony-call-job)
- [post/agents/{agent\_name}/telephony\_call\_jobs/{call\_job\_id}:cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-telephony-cancel-telephony-call-job)

### Agent Versions

 5 Operations 

- [get/agents/{agent\_name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-list-agent-versions)
- [post/agents/{agent\_name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-create-agent-version-agents-create-agent-version-from-code)
- [get/agents/{agent\_name}/versions/{agent\_version}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-get-agent-version)
- [delete/agents/{agent\_name}/versions/{agent\_version}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-delete-agent-version)
- [post/agents/{agent\_name}/versions:import](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-create-agent-version-from-manifest)

### Agent Voice Conversation Engine

 1 Operation 

- [get/agents/{agent\_name}/endpoint/protocols/voice\_conversation\_engine](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-voice-conversation-engine-connect-endpoint-voice-conversation-engine)

### AgentOptimizationJobs

 10 Operations 

- [get/agent\_optimization\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-jobs-list)
- [post/agent\_optimization\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-jobs-create)
- [get/agent\_optimization\_jobs/{jobId}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-jobs-get)
- [delete/agent\_optimization\_jobs/{jobId}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-jobs-delete)
- [get/agent\_optimization\_jobs/{jobId}/candidates](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-job-candidates-list-candidates)
- [get/agent\_optimization\_jobs/{jobId}/candidates/{candidateId}](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-job-candidates-get-candidate)
- [post/agent\_optimization\_jobs/{jobId}/candidates/{candidateId}:promote](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-job-candidates-promote-candidate)
- [get/agent\_optimization\_jobs/{jobId}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-jobs-download-file)
- [post/agent\_optimization\_jobs/{jobId}:cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-jobs-cancel)
- [post/agent\_optimization\_jobs:estimate](https://learn.microsoft.com/en-us/azure/foundry/reference/agent-optimization-jobs-estimate)

### Agents

 12 Operations 

- [get/agents](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-list-agents)
- [post/agents](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-create-agent-agents-create-agent-from-code)
- [get/agents/{agent\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-get-agent)
- [post/agents/{agent\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-update-agent-agents-update-agent-from-code)
- [delete/agents/{agent\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-delete-agent)
- [patch/agents/{agent\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-patch-agent-object)
- [get/agents/{agent\_name}/code:download](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-download-agent-code)
- [post/agents/{agent\_name}/import](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-update-agent-from-manifest)
- [post/agents/{agent\_name}:disable](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-disable-agent)
- [post/agents/{agent\_name}:enable](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-enable-agent)
- [post/agents:generate](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-generate-agent)
- [post/agents:import](https://learn.microsoft.com/en-us/azure/foundry/reference/agents-create-agent-from-manifest)

### Assistants

 23 Operations 

- [get/openai/v1/assistants](https://learn.microsoft.com/en-us/azure/foundry/reference/assistants-list-assistants)
- [post/openai/v1/assistants](https://learn.microsoft.com/en-us/azure/foundry/reference/assistants-create-assistant)
- [get/openai/v1/assistants/{assistant\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/assistants-get-assistant)
- [post/openai/v1/assistants/{assistant\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/assistants-modify-assistant)
- [delete/openai/v1/assistants/{assistant\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/assistants-delete-assistant)
- [post/openai/v1/threads](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-thread)
- [post/openai/v1/threads/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-thread-and-run)
- [get/openai/v1/threads/{thread\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-thread)
- [post/openai/v1/threads/{thread\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-modify-thread)
- [delete/openai/v1/threads/{thread\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-delete-thread)
- [get/openai/v1/threads/{thread\_id}/messages](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-list-messages)
- [post/openai/v1/threads/{thread\_id}/messages](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-message)
- [get/openai/v1/threads/{thread\_id}/messages/{message\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-message)
- [post/openai/v1/threads/{thread\_id}/messages/{message\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-modify-message)
- [delete/openai/v1/threads/{thread\_id}/messages/{message\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-delete-message)
- [get/openai/v1/threads/{thread\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-list-runs)
- [post/openai/v1/threads/{thread\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-run)
- [get/openai/v1/threads/{thread\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-run)
- [post/openai/v1/threads/{thread\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-modify-run)
- [post/openai/v1/threads/{thread\_id}/runs/{run\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-cancel-run)
- [get/openai/v1/threads/{thread\_id}/runs/{run\_id}/steps](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-list-run-steps)
- [get/openai/v1/threads/{thread\_id}/runs/{run\_id}/steps/{step\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-run-step)
- [post/openai/v1/threads/{thread\_id}/runs/{run\_id}/submit\_tool\_outputs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-submit-tool-ouputs-to-run)

### Audio

 3 Operations 

- [post/openai/v1/audio/speech](https://learn.microsoft.com/en-us/azure/foundry/reference/audio-create-speech)
- [post/openai/v1/audio/transcriptions](https://learn.microsoft.com/en-us/azure/foundry/reference/audio-create-transcription)
- [post/openai/v1/audio/translations](https://learn.microsoft.com/en-us/azure/foundry/reference/audio-create-translation)

### Batch

 4 Operations 

- [get/openai/v1/batches](https://learn.microsoft.com/en-us/azure/foundry/reference/batches-list-batches)
- [post/openai/v1/batches](https://learn.microsoft.com/en-us/azure/foundry/reference/batches-create-batch)
- [get/openai/v1/batches/{batch\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/batches-retrieve-batch)
- [post/openai/v1/batches/{batch\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/batches-cancel-batch)

### Chat

 6 Operations 

- [get/openai/v1/chat/completions](https://learn.microsoft.com/en-us/azure/foundry/reference/chat-generated-list-chat-completions)
- [post/openai/v1/chat/completions](https://learn.microsoft.com/en-us/azure/foundry/reference/chat-create-chat-completion)
- [get/openai/v1/chat/completions/{completion\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/chat-generated-get-chat-completion)
- [post/openai/v1/chat/completions/{completion\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/chat-generated-update-chat-completion)
- [delete/openai/v1/chat/completions/{completion\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/chat-generated-delete-chat-completion)
- [get/openai/v1/chat/completions/{completion\_id}/messages](https://learn.microsoft.com/en-us/azure/foundry/reference/chat-generated-get-chat-completion-messages)

### Checkpoints

 4 Operations 

- [post/fine\_tuning/sessions/{sessionId}/checkpoint](https://learn.microsoft.com/en-us/azure/foundry/reference/checkpoints-save)
- [post/fine\_tuning/sessions/{sessionId}/checkpoint\_sample](https://learn.microsoft.com/en-us/azure/foundry/reference/checkpoints-save-sampler-weights)
- [get/fine\_tuning/sessions/{sessionId}/checkpoints](https://learn.microsoft.com/en-us/azure/foundry/reference/checkpoints-list)
- [get/fine\_tuning/sessions/{sessionId}/checkpoints/{checkpointId}](https://learn.microsoft.com/en-us/azure/foundry/reference/checkpoints-get)

### Completions

 1 Operation 

- [post/openai/v1/completions](https://learn.microsoft.com/en-us/azure/foundry/reference/completions-create-completion)

### Connections

 3 Operations 

- [get/connections](https://learn.microsoft.com/en-us/azure/foundry/reference/connections-list)
- [get/connections/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/connections-get)
- [post/connections/{name}/getConnectionWithCredentials](https://learn.microsoft.com/en-us/azure/foundry/reference/connections-get-with-credentials)

### Containers

 9 Operations 

- [get/openai/v1/containers](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-list-containers)
- [post/openai/v1/containers](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-create-container)
- [get/openai/v1/containers/{container\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-retrieve-container)
- [delete/openai/v1/containers/{container\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-delete-container)
- [get/openai/v1/containers/{container\_id}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-list-container-files)
- [post/openai/v1/containers/{container\_id}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-create-container-file-multipart-containers-create-container-file-json)
- [get/openai/v1/containers/{container\_id}/files/{file\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-retrieve-container-file)
- [delete/openai/v1/containers/{container\_id}/files/{file\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-delete-container-file)
- [get/openai/v1/containers/{container\_id}/files/{file\_id}/content](https://learn.microsoft.com/en-us/azure/foundry/reference/containers-retrieve-container-file-content)

### Conversations

 9 Operations 

- [get/openai/v1/conversations](https://learn.microsoft.com/en-us/azure/foundry/reference/list-conversations)
- [post/openai/v1/conversations](https://learn.microsoft.com/en-us/azure/foundry/reference/create-conversation)
- [get/openai/v1/conversations/{conversation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-conversation)
- [post/openai/v1/conversations/{conversation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/update-conversation)
- [delete/openai/v1/conversations/{conversation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-conversation)
- [get/openai/v1/conversations/{conversation\_id}/items](https://learn.microsoft.com/en-us/azure/foundry/reference/list-conversation-items)
- [post/openai/v1/conversations/{conversation\_id}/items](https://learn.microsoft.com/en-us/azure/foundry/reference/create-conversation-items)
- [get/openai/v1/conversations/{conversation\_id}/items/{item\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-conversation-item)
- [delete/openai/v1/conversations/{conversation\_id}/items/{item\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-conversation-item)

### DataGenerationJobs

 5 Operations 

- [get/data\_generation\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/data-generation-jobs-list)
- [post/data\_generation\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/data-generation-jobs-create)
- [get/data\_generation\_jobs/{jobId}](https://learn.microsoft.com/en-us/azure/foundry/reference/data-generation-jobs-get)
- [delete/data\_generation\_jobs/{jobId}](https://learn.microsoft.com/en-us/azure/foundry/reference/data-generation-jobs-delete)
- [post/data\_generation\_jobs/{jobId}:cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/data-generation-jobs-cancel)

### Datasets

 7 Operations 

- [get/datasets](https://learn.microsoft.com/en-us/azure/foundry/reference/datasets-list-latest)
- [get/datasets/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/datasets-list-versions)
- [get/datasets/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/datasets-get-version)
- [delete/datasets/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/datasets-delete-version)
- [patch/datasets/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/datasets-create-or-update-version)
- [post/datasets/{name}/versions/{version}/credentials](https://learn.microsoft.com/en-us/azure/foundry/reference/datasets-get-credentials)
- [post/datasets/{name}/versions/{version}/startPendingUpload](https://learn.microsoft.com/en-us/azure/foundry/reference/datasets-start-pending-upload-version)

### Deployments

 2 Operations 

- [get/deployments](https://learn.microsoft.com/en-us/azure/foundry/reference/deployments-list)
- [get/deployments/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/deployments-get)

### Embeddings

 1 Operation 

- [post/openai/v1/embeddings](https://learn.microsoft.com/en-us/azure/foundry/reference/embeddings-create-embedding)

### Evals

 12 Operations 

- [get/openai/v1/evals](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-list-evals)
- [post/openai/v1/evals](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-create-eval)
- [get/openai/v1/evals/{eval\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-get-eval)
- [post/openai/v1/evals/{eval\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-update-eval)
- [delete/openai/v1/evals/{eval\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-delete-eval)
- [get/openai/v1/evals/{eval\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-list-runs)
- [post/openai/v1/evals/{eval\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-create-eval-run)
- [get/openai/v1/evals/{eval\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-get-eval-run)
- [post/openai/v1/evals/{eval\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-cancel-eval-run)
- [delete/openai/v1/evals/{eval\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-delete-eval-run)
- [get/openai/v1/evals/{eval\_id}/runs/{run\_id}/output\_items](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-get-eval-run-output-items)
- [get/openai/v1/evals/{eval\_id}/runs/{run\_id}/output\_items/{output\_item\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evals-get-eval-run-output-item)

### Evaluation Rules

 4 Operations 

- [get/evaluationrules](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-rules-list)
- [get/evaluationrules/{id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-rules-get)
- [put/evaluationrules/{id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-rules-create-or-update)
- [delete/evaluationrules/{id}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-rules-delete)

### Evaluation Taxonomies

 5 Operations 

- [get/evaluationtaxonomies](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-taxonomies-list)
- [get/evaluationtaxonomies/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-taxonomies-get)
- [put/evaluationtaxonomies/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-taxonomies-create)
- [delete/evaluationtaxonomies/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-taxonomies-delete)
- [patch/evaluationtaxonomies/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluation-taxonomies-update)

### EvaluatorGenerationJobs

 5 Operations 

- [get/evaluator\_generation\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluator-generation-jobs-list)
- [post/evaluator\_generation\_jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluator-generation-jobs-create)
- [get/evaluator\_generation\_jobs/{jobId}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluator-generation-jobs-get)
- [delete/evaluator\_generation\_jobs/{jobId}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluator-generation-jobs-delete)
- [post/evaluator\_generation\_jobs/{jobId}:cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluator-generation-jobs-cancel)

### Evaluators

 9 Operations 

- [get/evaluators](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-list-latest-versions)
- [get/evaluators/{name}/diagnostics](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-list-diagnostics)
- [get/evaluators/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-list-versions)
- [post/evaluators/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-create-version)
- [get/evaluators/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-get-version)
- [delete/evaluators/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-delete-version)
- [patch/evaluators/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-update-version)
- [post/evaluators/{name}/versions/{version}/credentials](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-get-credentials)
- [post/evaluators/{name}/versions/{version}/startPendingUpload](https://learn.microsoft.com/en-us/azure/foundry/reference/evaluators-start-pending-upload)

### Files

 5 Operations 

- [get/openai/v1/files](https://learn.microsoft.com/en-us/azure/foundry/reference/files-list-files)
- [post/openai/v1/files](https://learn.microsoft.com/en-us/azure/foundry/reference/files-create-file)
- [get/openai/v1/files/{file\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/files-retrieve-file)
- [delete/openai/v1/files/{file\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/files-delete-file)
- [get/openai/v1/files/{file\_id}/content](https://learn.microsoft.com/en-us/azure/foundry/reference/files-download-file)

### Fine-tuning

 13 Operations 

- [post/openai/v1/fine\_tuning/alpha/graders/run](https://learn.microsoft.com/en-us/azure/foundry/reference/graders-run-grader)
- [post/openai/v1/fine\_tuning/alpha/graders/validate](https://learn.microsoft.com/en-us/azure/foundry/reference/graders-validate-grader)
- [get/openai/v1/fine\_tuning/checkpoints/{fine\_tuned\_model\_checkpoint}/permissions](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-list-fine-tuning-checkpoint-permissions)
- [post/openai/v1/fine\_tuning/checkpoints/{fine\_tuned\_model\_checkpoint}/permissions](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-create-fine-tuning-checkpoint-permission)
- [delete/openai/v1/fine\_tuning/checkpoints/{fine\_tuned\_model\_checkpoint}/permissions/{permission\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-delete-fine-tuning-checkpoint-permission)
- [get/openai/v1/fine\_tuning/jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-list-paginated-fine-tuning-jobs)
- [post/openai/v1/fine\_tuning/jobs](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-create-fine-tuning-job)
- [get/openai/v1/fine\_tuning/jobs/{fine\_tuning\_job\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-retrieve-fine-tuning-job)
- [post/openai/v1/fine\_tuning/jobs/{fine\_tuning\_job\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-cancel-fine-tuning-job)
- [get/openai/v1/fine\_tuning/jobs/{fine\_tuning\_job\_id}/checkpoints](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-list-fine-tuning-job-checkpoints)
- [get/openai/v1/fine\_tuning/jobs/{fine\_tuning\_job\_id}/events](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-list-fine-tuning-events)
- [post/openai/v1/fine\_tuning/jobs/{fine\_tuning\_job\_id}/pause](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-pause-fine-tuning-job)
- [post/openai/v1/fine\_tuning/jobs/{fine\_tuning\_job\_id}/resume](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-resume-fine-tuning-job)

### FineTuningSessions

 6 Operations 

- [get/fine\_tuning/sessions](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-sessions-list)
- [post/fine\_tuning/sessions](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-sessions-create)
- [get/fine\_tuning/sessions/{sessionId}](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-sessions-get)
- [delete/fine\_tuning/sessions/{sessionId}](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-sessions-delete)
- [post/fine\_tuning/sessions/{sessionId}/complete](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-sessions-unload)
- [post/fine\_tuning/sessions/{sessionId}/heartbeat](https://learn.microsoft.com/en-us/azure/foundry/reference/fine-tuning-sessions-heartbeat)

### Images

 3 Operations 

- [post/openai/v1/images/edits](https://learn.microsoft.com/en-us/azure/foundry/reference/images-create-image-edit-multipart-images-create-image-edit-json)
- [post/openai/v1/images/generations](https://learn.microsoft.com/en-us/azure/foundry/reference/images-create-image)
- [post/openai/v1/images/variations](https://learn.microsoft.com/en-us/azure/foundry/reference/images-create-image-variation)

### Indexes

 5 Operations 

- [get/indexes](https://learn.microsoft.com/en-us/azure/foundry/reference/indexes-list-latest)
- [get/indexes/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/indexes-list-versions)
- [get/indexes/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/indexes-get-version)
- [delete/indexes/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/indexes-delete-version)
- [patch/indexes/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/indexes-create-or-update-version)

### Insights

 3 Operations 

- [get/insights](https://learn.microsoft.com/en-us/azure/foundry/reference/insights-list)
- [post/insights](https://learn.microsoft.com/en-us/azure/foundry/reference/insights-generate)
- [get/insights/{id}](https://learn.microsoft.com/en-us/azure/foundry/reference/insights-get)

### Memory Stores

 14 Operations 

- [get/memory\_stores](https://learn.microsoft.com/en-us/azure/foundry/reference/list-memory-stores)
- [post/memory\_stores](https://learn.microsoft.com/en-us/azure/foundry/reference/create-memory-store)
- [get/memory\_stores/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-memory-store)
- [post/memory\_stores/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/update-memory-store)
- [delete/memory\_stores/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-memory-store)
- [post/memory\_stores/{name}/items](https://learn.microsoft.com/en-us/azure/foundry/reference/create-memory)
- [get/memory\_stores/{name}/items/{memory\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-memory)
- [post/memory\_stores/{name}/items/{memory\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/update-memory)
- [delete/memory\_stores/{name}/items/{memory\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-memory)
- [post/memory\_stores/{name}/items:list](https://learn.microsoft.com/en-us/azure/foundry/reference/list-memories)
- [get/memory\_stores/{name}/updates/{update\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-update-result)
- [post/memory\_stores/{name}:delete\_scope](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-scope-memories)
- [post/memory\_stores/{name}:search\_memories](https://learn.microsoft.com/en-us/azure/foundry/reference/search-memories)
- [post/memory\_stores/{name}:update\_memories](https://learn.microsoft.com/en-us/azure/foundry/reference/update-memories)

### Models

 11 Operations 

- [get/models](https://learn.microsoft.com/en-us/azure/foundry/reference/models-list-latest)
- [get/models/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/models-list-versions)
- [get/models/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/models-get-version)
- [delete/models/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/models-delete-version)
- [patch/models/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/models-update-version)
- [post/models/{name}/versions/{version}/createAsync](https://learn.microsoft.com/en-us/azure/foundry/reference/models-create-async)
- [post/models/{name}/versions/{version}/credentials](https://learn.microsoft.com/en-us/azure/foundry/reference/models-get-credentials)
- [post/models/{name}/versions/{version}/startPendingUpload](https://learn.microsoft.com/en-us/azure/foundry/reference/models-start-pending-upload)
- [get/openai/v1/models](https://learn.microsoft.com/en-us/azure/foundry/reference/open-ai-models-list-models)
- [get/openai/v1/models/{model}](https://learn.microsoft.com/en-us/azure/foundry/reference/open-ai-models-retrieve-model)
- [delete/openai/v1/models/{model}](https://learn.microsoft.com/en-us/azure/foundry/reference/open-ai-models-delete-model)

### Moderations

 1 Operation 

- [post/openai/v1/moderations](https://learn.microsoft.com/en-us/azure/foundry/reference/moderations-create-moderation)

### Operations

 1 Operation 

- [get/fine\_tuning/sessions/{sessionId}/request/{requestId}](https://learn.microsoft.com/en-us/azure/foundry/reference/operations-get)

### Realtime

 9 Operations 

- [post/openai/v1/realtime/calls](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-create-realtime-call)
- [post/openai/v1/realtime/calls/{call\_id}/accept](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-accept-realtime-call)
- [post/openai/v1/realtime/calls/{call\_id}/hangup](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-hangup-realtime-call)
- [post/openai/v1/realtime/calls/{call\_id}/refer](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-refer-realtime-call)
- [post/openai/v1/realtime/calls/{call\_id}/reject](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-reject-realtime-call)
- [post/openai/v1/realtime/client\_secrets](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-create-realtime-client-secret)
- [post/openai/v1/realtime/sessions](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-create-realtime-session)
- [post/openai/v1/realtime/transcription\_sessions](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-create-realtime-transcription-session)
- [post/openai/v1/realtime/translations/client\_secrets](https://learn.microsoft.com/en-us/azure/foundry/reference/realtime-create-realtime-translation-client-secret)

### Redteams

 3 Operations 

- [get/redTeams/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/red-teams-list)
- [get/redTeams/runs/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/red-teams-get)
- [post/redTeams/runs:run](https://learn.microsoft.com/en-us/azure/foundry/reference/red-teams-create)

### Responses

 7 Operations 

- [get/openai/v1/responses](https://learn.microsoft.com/en-us/azure/foundry/reference/list-responses)
- [post/openai/v1/responses](https://learn.microsoft.com/en-us/azure/foundry/reference/create-response)
- [post/openai/v1/responses/compact](https://learn.microsoft.com/en-us/azure/foundry/reference/compactconversation)
- [get/openai/v1/responses/{response\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-response)
- [delete/openai/v1/responses/{response\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-response)
- [post/openai/v1/responses/{response\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/cancel-response)
- [get/openai/v1/responses/{response\_id}/input\_items](https://learn.microsoft.com/en-us/azure/foundry/reference/list-input-items)

### Routines

 8 Operations 

- [get/routines](https://learn.microsoft.com/en-us/azure/foundry/reference/list-routines)
- [get/routines/{routine\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-routine)
- [put/routines/{routine\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/create-or-update-routine)
- [delete/routines/{routine\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-routine)
- [get/routines/{routine\_name}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/list-routine-runs)
- [post/routines/{routine\_name}:disable](https://learn.microsoft.com/en-us/azure/foundry/reference/disable-routine)
- [post/routines/{routine\_name}:dispatch\_async](https://learn.microsoft.com/en-us/azure/foundry/reference/dispatch-routine-async)
- [post/routines/{routine\_name}:enable](https://learn.microsoft.com/en-us/azure/foundry/reference/enable-routine)

### Sampling

 1 Operation 

- [post/fine\_tuning/sessions/{sessionId}/sample](https://learn.microsoft.com/en-us/azure/foundry/reference/sampling-sample)

### Schedules

 6 Operations 

- [get/schedules](https://learn.microsoft.com/en-us/azure/foundry/reference/schedules-list)
- [get/schedules/{id}](https://learn.microsoft.com/en-us/azure/foundry/reference/schedules-get)
- [put/schedules/{id}](https://learn.microsoft.com/en-us/azure/foundry/reference/schedules-create-or-update)
- [delete/schedules/{id}](https://learn.microsoft.com/en-us/azure/foundry/reference/schedules-delete)
- [get/schedules/{id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/schedules-list-runs)
- [get/schedules/{schedule\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/schedules-get-run)

### Skills

 10 Operations 

- [get/skills](https://learn.microsoft.com/en-us/azure/foundry/reference/skills-list-skills)
- [get/skills/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/skills-get-skill)
- [post/skills/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/update-skill)
- [delete/skills/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/skills-delete-skill)
- [get/skills/{name}/content](https://learn.microsoft.com/en-us/azure/foundry/reference/get-skill-content)
- [get/skills/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/list-skill-versions)
- [post/skills/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/create-skill-version-create-skill-version-from-files)
- [get/skills/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-skill-version)
- [delete/skills/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-skill-version)
- [get/skills/{name}/versions/{version}/content](https://learn.microsoft.com/en-us/azure/foundry/reference/get-skill-version-content)

### TelephonyCampaigns

 7 Operations 

- [get/agents/{agent\_name}/telephony\_campaigns](https://learn.microsoft.com/en-us/azure/foundry/reference/telephony-campaigns-list)
- [get/agents/{agent\_name}/telephony\_campaigns/{campaign\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/telephony-campaigns-get)
- [put/agents/{agent\_name}/telephony\_campaigns/{campaign\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/telephony-campaigns-create)
- [delete/agents/{agent\_name}/telephony\_campaigns/{campaign\_name}](https://learn.microsoft.com/en-us/azure/foundry/reference/telephony-campaigns-delete)
- [get/agents/{agent\_name}/telephony\_campaigns/{campaign\_name}/operations/{operation\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/telephony-campaigns-get-operation)
- [get/agents/{agent\_name}/telephony\_campaigns/{campaign\_name}/validation\_errors](https://learn.microsoft.com/en-us/azure/foundry/reference/telephony-campaigns-list-validation-errors)
- [post/agents/{agent\_name}/telephony\_campaigns/{campaign\_name}:cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/telephony-campaigns-cancel)

### Threads

 18 Operations 

- [post/openai/v1/threads](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-thread)
- [post/openai/v1/threads/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-thread-and-run)
- [get/openai/v1/threads/{thread\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-thread)
- [post/openai/v1/threads/{thread\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-modify-thread)
- [delete/openai/v1/threads/{thread\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-delete-thread)
- [get/openai/v1/threads/{thread\_id}/messages](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-list-messages)
- [post/openai/v1/threads/{thread\_id}/messages](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-message)
- [get/openai/v1/threads/{thread\_id}/messages/{message\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-message)
- [post/openai/v1/threads/{thread\_id}/messages/{message\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-modify-message)
- [delete/openai/v1/threads/{thread\_id}/messages/{message\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-delete-message)
- [get/openai/v1/threads/{thread\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-list-runs)
- [post/openai/v1/threads/{thread\_id}/runs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-create-run)
- [get/openai/v1/threads/{thread\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-run)
- [post/openai/v1/threads/{thread\_id}/runs/{run\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-modify-run)
- [post/openai/v1/threads/{thread\_id}/runs/{run\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-cancel-run)
- [get/openai/v1/threads/{thread\_id}/runs/{run\_id}/steps](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-list-run-steps)
- [get/openai/v1/threads/{thread\_id}/runs/{run\_id}/steps/{step\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-get-run-step)
- [post/openai/v1/threads/{thread\_id}/runs/{run\_id}/submit\_tool\_outputs](https://learn.microsoft.com/en-us/azure/foundry/reference/threads-submit-tool-ouputs-to-run)

### Toolboxes

 9 Operations 

- [get/toolboxes](https://learn.microsoft.com/en-us/azure/foundry/reference/list-toolboxes)
- [get/toolboxes/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-toolbox)
- [delete/toolboxes/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-toolbox)
- [patch/toolboxes/{name}](https://learn.microsoft.com/en-us/azure/foundry/reference/update-toolbox)
- [get/toolboxes/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/list-toolbox-versions)
- [post/toolboxes/{name}/versions](https://learn.microsoft.com/en-us/azure/foundry/reference/create-toolbox-version)
- [get/toolboxes/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/get-toolbox-version)
- [delete/toolboxes/{name}/versions/{version}](https://learn.microsoft.com/en-us/azure/foundry/reference/delete-toolbox-version)
- [post/toolboxes/{name}:invoke\_mcp](https://learn.microsoft.com/en-us/azure/foundry/reference/invoke-latest-toolbox-mcp)

### Training

 3 Operations 

- [post/fine\_tuning/sessions/{sessionId}/forward](https://learn.microsoft.com/en-us/azure/foundry/reference/training-forward)
- [post/fine\_tuning/sessions/{sessionId}/forward\_backward](https://learn.microsoft.com/en-us/azure/foundry/reference/training-forward-backward)
- [post/fine\_tuning/sessions/{sessionId}/optim\_step](https://learn.microsoft.com/en-us/azure/foundry/reference/training-optimizer-step)

### Uploads

 4 Operations 

- [post/openai/v1/uploads](https://learn.microsoft.com/en-us/azure/foundry/reference/uploads-create-upload)
- [post/openai/v1/uploads/{upload\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/uploads-cancel-upload)
- [post/openai/v1/uploads/{upload\_id}/complete](https://learn.microsoft.com/en-us/azure/foundry/reference/uploads-complete-upload)
- [post/openai/v1/uploads/{upload\_id}/parts](https://learn.microsoft.com/en-us/azure/foundry/reference/uploads-add-upload-part)

### Vector stores

 16 Operations 

- [get/openai/v1/vector\_stores](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-list-vector-stores)
- [post/openai/v1/vector\_stores](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-create-vector-store)
- [get/openai/v1/vector\_stores/{vector\_store\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-get-vector-store)
- [post/openai/v1/vector\_stores/{vector\_store\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-modify-vector-store)
- [delete/openai/v1/vector\_stores/{vector\_store\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-delete-vector-store)
- [post/openai/v1/vector\_stores/{vector\_store\_id}/file\_batches](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-create-vector-store-file-batch)
- [get/openai/v1/vector\_stores/{vector\_store\_id}/file\_batches/{batch\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-get-vector-store-file-batch)
- [post/openai/v1/vector\_stores/{vector\_store\_id}/file\_batches/{batch\_id}/cancel](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-cancel-vector-store-file-batch)
- [get/openai/v1/vector\_stores/{vector\_store\_id}/file\_batches/{batch\_id}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-list-files-in-vector-store-batch)
- [get/openai/v1/vector\_stores/{vector\_store\_id}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-list-vector-store-files)
- [post/openai/v1/vector\_stores/{vector\_store\_id}/files](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-create-vector-store-file)
- [get/openai/v1/vector\_stores/{vector\_store\_id}/files/{file\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-get-vector-store-file)
- [post/openai/v1/vector\_stores/{vector\_store\_id}/files/{file\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-update-vector-store-file-attributes)
- [delete/openai/v1/vector\_stores/{vector\_store\_id}/files/{file\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-delete-vector-store-file)
- [get/openai/v1/vector\_stores/{vector\_store\_id}/files/{file\_id}/content](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-retrieve-vector-store-file-content)
- [post/openai/v1/vector\_stores/{vector\_store\_id}/search](https://learn.microsoft.com/en-us/azure/foundry/reference/vector-stores-search-vector-store)

### Videos

 10 Operations 

- [get/openai/v1/videos](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-list-videos)
- [post/openai/v1/videos](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-create-video)
- [post/openai/v1/videos/characters](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-create-video-character)
- [get/openai/v1/videos/characters/{character\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-get-video-character)
- [post/openai/v1/videos/edits](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-create-video-edit-multipart-video-generation-create-video-edit-json)
- [post/openai/v1/videos/extensions](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-create-video-extend-multipart-video-generation-create-video-extend-json)
- [get/openai/v1/videos/{video\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-get-video)
- [delete/openai/v1/videos/{video\_id}](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-delete-video)
- [get/openai/v1/videos/{video\_id}/content](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-retrieve-video-content)
- [post/openai/v1/videos/{video\_id}/remix](https://learn.microsoft.com/en-us/azure/foundry/reference/video-generation-create-video-remix)

### Voice Agent Live WebSocket

 1 Operation 

- [get/agents/{agent\_name}/endpoint/protocols/voice/live/sessions](https://learn.microsoft.com/en-us/azure/foundry/reference/voice-agent-live-web-socket-connect-live-voice-agent)

### Voice Agent WebSocket

 1 Operation 

- [get/agents/{agent\_name}/endpoint/protocols/voice](https://learn.microsoft.com/en-us/azure/foundry/reference/voice-agent-web-socket-connect-voice-agent)