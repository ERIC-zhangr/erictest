

# Stream agent responses

The following examples show how an AgentCore Runtime agent can stream a response back to a client. Both examples use Strands Agents. The Rust example sends each text delta of the agent as a Server-Sent Event.

**Example**  

```
from strands import Agent
from bedrock_agentcore import BedrockAgentCoreApp

app = BedrockAgentCoreApp()
agent = Agent()

@app.entrypoint
async def agent_invocation(payload):
    """Handler for agent invocation"""
    user_message = payload.get("prompt", "")
    if not isinstance(user_message, str) or not user_message.strip():
        yield {"error": "Invalid input: 'prompt' must be a non-empty string"}
        return
    stream = agent.stream_async(user_message)
    async for event in stream:
        print(event)
        yield (event)

if __name__ == "__main__":
    app.run()
```

```rust
use bedrock_agentcore::runtime::{BedrockAgentCoreApp, Response};
use futures::StreamExt;
use serde::Deserialize;
use serde_json::json;
use strands::models::bedrock::BedrockModel;
use strands::{Agent, AgentStreamEvent};

#[derive(Deserialize)]
struct Request {
    #[serde(default)]
    prompt: String,
}

#[tokio::main]
async fn main() -> Result<(), bedrock_agentcore::Error> {
    // One model for all invocations.
    let model = BedrockModel::builder().model_id("global.anthropic.claude-sonnet-4-6").max_tokens(4096).build();

    // Handler for agent invocation
    let invoke = move |request: Request| {
        let model = model.clone();
        async move {
            if request.prompt.trim().is_empty() {
                return Ok(Response::json(json!({
                    "error": "Invalid input: 'prompt' must be a non-empty string"
                })));
            }
            let mut agent = Agent::builder().model(model).printer(false).build()?;

            // The stream runs after the handler returns, so it owns the agent.
            // Each text delta from the agent is sent to the client as one event.
            Ok::<_, strands::Error>(Response::stream(async_stream::try_stream! {
                {
                    let mut events = agent.stream(request.prompt);
                    while let Some(event) = events.next().await {
                        if let AgentStreamEvent::ModelStreamUpdate(update) = event? {
                            if let Some(text) = update.text_delta() {
                                yield json!({ "text": text });
                            }
                        }
                    }
                }
                agent.shutdown().await?;
            }.map(|event: strands::Result<_>| event)))
        }
    };

    BedrockAgentCoreApp::builder().invocation(invoke).build()?.run().await
}
```