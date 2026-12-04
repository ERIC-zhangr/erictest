

# Handle asynchronous and long running agents with Amazon Bedrock AgentCore Runtime

Amazon Bedrock AgentCore Runtime can handle asynchronous processing and long running agents. Asynchronous tasks allow your agent to continue processing after responding to the client and handle long-running operations without blocking responses. With async processing, your agent can:
+ Start a task that might take minutes or hours
+ Immediately respond to the user saying "I’ve started working on this"
+ Continue processing in the background
+ Allow the user to check back later for results

## Key concepts
<a name="runtime-long-run-key-concepts"></a>

### Asynchronous processing model
<a name="runtime-long-run-async-model"></a>

The Amazon Bedrock AgentCore SDK supports both synchronous and asynchronous processing through a unified API. This creates a flexible implementation pattern for both clients and agent developers. Agent clients can work with the same API without differentiating between synchronous and asynchronous on the client side. With the ability to invoke the same session across invocations, agent developers can reuse context and build upon this context incrementally without implementing complex task management logic.

### Runtime session lifecycle management
<a name="runtime-long-run-session-lifecycle"></a>

Agent code communicates its processing status using the "/ping" endpoint health status. The `/ping` endpoint must return an HTTP 200 response with the following JSON payload:

```json
{"status": "HealthyBusy"}
```

The response contains a required field and an optional field:
+  `status` (required) — either `"Healthy"` (idle, waiting for requests) or `"HealthyBusy"` (processing background tasks). The platform uses this field to determine whether the session is still active.
+  `time_of_last_update` (optional) — Unix timestamp in seconds of when the `status` last changed. Set it only on an actual status change, not on every ping.

A session in idle state (`"Healthy"`) for 15 minutes gets automatically terminated. A session returning `"HealthyBusy"` remains alive beyond the idle timeout.

**Warning**  
If you include `time_of_last_update`, do not set it to the current time on every ping. A timestamp that advances on every ping signals a continuous status change, which prevents the idle session timeout from ever firing — sessions then persist until `MaxLifetime` and can exhaust your session quota. Omit the field (the platform tracks status changes on its own) or update it only when the status actually changes. If you use the Bedrock AgentCore SDK, this is handled for you.

## Implementing asynchronous tasks
<a name="runtime-long-run-implementing"></a>

To get started, install the AgentCore SDK for your language:

**Example**  

```
pip install bedrock-agentcore
```

```
cargo add bedrock-agentcore
cargo add tokio --features macros,rt-multi-thread,time
cargo add serde --features derive
cargo add serde_json
```

AgentCore SDK provides following options for integration asynchronous processing.

**Example**  

1. To build interactive agents that perform asynchronous tasks, you need to call `add_async_task` when starting a task and `complete_async_task` when the task completes. The SDK handles task tracking and manages Ping status automatically. In Rust, call `track` on the task registry of the request context and move the returned guard into the task. The task is complete when the guard is dropped.

    **Python** 

   ```
   # Start tracking a task manually
   task_id = app.add_async_task("data_processing")
   
   # Do work...
   
   # Mark task as complete
   app.complete_async_task(task_id)
   ```

    **Rust** 

   ```rust
   // Start tracking a task. It stays active until the guard is dropped.
   let guard = ctx.tasks().track("data_processing");
   
   tokio::spawn(async move {
       let _guard = guard;
       // Do work...
   });
   ```

1. You can implement your own custom ping handler to manage the Runtime Session’s state. Your agent’s health is reported through the /ping endpoint:

    **Python** 

   ```
   @app.ping
   def custom_status():
       if system_busy():
           return PingStatus.HEALTHY_BUSY
       return PingStatus.HEALTHY
   ```

    **Rust** 

   ```rust
   BedrockAgentCoreApp::builder()
       .invocation(handle)
       .ping(|| if system_busy() { PingStatus::HealthyBusy } else { PingStatus::Healthy })
       .build()?
       .run()
       .await
   ```

   Status values:
   + "Healthy": Ready for new work
   + "HealthyBusy": Processing background task

**Important**  
Ensure the invocation handler (`@app.entrypoint` in Python, the function given to `invocation` in Rust) does not perform blocking operations, as this might also block the /ping health check endpoint. Use separate threads or async methods for blocking operations.

## Complete example
<a name="runtime-long-run-complete-example"></a>

**Example**  
First, install the required package:  

```
pip install strands-agents
```
Then, create a Python file with the following code:  

```
import threading
import time
from strands import Agent, tool
from bedrock_agentcore.runtime import BedrockAgentCoreApp

# Initialize app with debug mode for task management
app = BedrockAgentCoreApp()

@tool
def start_background_task(duration: int = 5) -> str:
    """Start a simple background task that runs for specified duration."""
    # Start tracking the async task
    task_id = app.add_async_task("background_processing", {"duration": duration})

    # Run task in background thread
    def background_work():
        time.sleep(duration)  # Simulate work
        app.complete_async_task(task_id)  # Mark as complete

    threading.Thread(target=background_work, daemon=True).start()
    return f"Started background task (ID: {task_id}) for {duration} seconds. Agent status is now BUSY."

# Create agent with the tool
agent = Agent(tools=[start_background_task])

@app.entrypoint
def main(payload):
    """Main entrypoint - handles user messages."""
    user_message = str(payload.get("prompt", "Try: start_background_task(3)"))
    return {"message": agent(user_message).message}

if __name__ == "__main__":
    print("🚀 Simple Async Strands Example")
    print("Test: curl -X POST http://localhost:8080/invocations -H 'Content-Type: application/json' -d '{\"prompt\": \"start a 3 second task\"}'")
    app.run()
```
First, add the required crates:  

```bash
cargo add bedrock-agentcore strands serde_json
cargo add tokio --features macros,rt-multi-thread,time
cargo add serde --features derive
```
Then, create a Rust binary with the following code:  

```rust
use std::sync::Arc;
use std::time::Duration;

use bedrock_agentcore::{RequestContext, runtime::BedrockAgentCoreApp};
use serde::Deserialize;
use serde_json::{Value, json};
use strands::models::bedrock::BedrockModel;
use strands::{Agent, ToolError, tools};

#[derive(Deserialize)]
struct Request {
    #[serde(default = "default_prompt")]
    prompt: String,
}

fn default_prompt() -> String {
    "Start a 3 second background task".to_owned()
}

// The tools of one invocation. They carry the request context of the invocation.
struct Background {
    ctx: RequestContext,
}

#[tools]
impl Background {
    /// Start a simple background task that runs for the specified duration.
    #[tool]
    async fn start_background_task(
        &self,
        /// How long the task runs, in seconds.
        duration: u64,
    ) -> Result<String, ToolError> {
        // Start tracking the async task. The agent reports HealthyBusy while the guard exists.
        let guard = self.ctx.tasks().track("background_processing");
        let task_id = guard.id();

        // Run the task in the background and move the guard into it.
        tokio::spawn(async move {
            let _guard = guard;
            tokio::time::sleep(Duration::from_secs(duration)).await; // Simulate work
            // The guard is dropped here, which marks the task as complete.
        });
        Ok(format!("Started background task (ID: {task_id}) for {duration} seconds. Agent status is now BUSY."))
    }
}

#[tokio::main]
async fn main() -> Result<(), bedrock_agentcore::Error> {
    // One model for all invocations.
    let model = BedrockModel::builder().model_id("global.anthropic.claude-sonnet-4-6").max_tokens(4096).build();

    // Main entrypoint - handles user messages.
    let invoke = move |request: Request, ctx: RequestContext| {
        let model = model.clone();
        async move {
            // Create agent with the tool
            let background = Arc::new(Background { ctx });
            let mut agent = Agent::builder().model(model).tools(background.tools()).printer(false).build()?;
            let result = agent.invoke(request.prompt).await?;
            agent.shutdown().await?;
            Ok::<Value, strands::Error>(json!({ "message": result.to_string() }))
        }
    };

    println!("Simple Async Strands Example");
    println!("Test: curl -X POST http://localhost:8080/invocations -H 'Content-Type: application/json' -H 'X-Amzn-Bedrock-AgentCore-Runtime-Session-Id: local-session' -d '{{\"prompt\": \"start a 3 second task\"}}'");
    BedrockAgentCoreApp::builder().invocation(invoke).build()?.run().await
}
```

This example demonstrates:
+ Creating a background task that runs asynchronously
+ Tracking the task’s status with `add_async_task` and `complete_async_task` in Python, or with a task guard in Rust
+ Responding immediately to the user while processing continues
+ Managing the agent’s health status automatically

## Common issues and solutions
<a name="runtime-long-run-common-issues"></a>

### Long-running agent gets terminated after 15 minutes
<a name="runtime-long-run-issue-terminated"></a>

This can happen when the application is single threaded and the ping thread is blocked.
+ Check that blocking calls in the invocation path are in a separate thread or async non-blocking
+ Run async agent server locally and simulate scenarios while checking for ping status.