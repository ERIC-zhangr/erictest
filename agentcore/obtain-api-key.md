

# Obtain API key

Once you have stored your API keys in the AgentCore Identity vault, you can retrieve them directly in your agent using the AgentCore SDK in your language of choice. In Python, use the `@requires_api_key` annotation. For example, the code below will retrieve the API key from the "your-service-name" API key provider so that you can use it in the `need_api_key` function.

**Example**  

```
import asyncio
from bedrock_agentcore.identity.auth import requires_api_key

@requires_api_key(
    provider_name= "your-service-name" # replace with your own credential provider name
)
async def need_api_key(*, api_key: str):
    # Use the API key
    pass

# To invoke:
# asyncio.run(need_api_key())
```

```rust
use bedrock_agentcore::identity::IdentityClient;

async fn need_api_key(identity: &IdentityClient) -> Result<(), bedrock_agentcore::Error> {
    let api_key = identity
        .api_key("your-service-name") // replace with your own credential provider name
        .send()
        .await?;
    // Use the API key. Read its value with api_key.expose().
    Ok(())
}
```

In Rust, create one `IdentityClient` when your agent starts and call `api_key` on it. Inside an invocation on AgentCore Runtime, the request uses the workload access token of that invocation.