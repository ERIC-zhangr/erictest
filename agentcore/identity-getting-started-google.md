

# Integrate with Google Drive using OAuth2

This getting started tutorial walks you through the essential steps to start using Amazon Bedrock AgentCore Identity for your AI agents. You’ll learn how to set up your development environment, install the necessary SDKs, create your first agent identity, and allow your agent to access external resources securely.

By the end of this tutorial, you’ll have a working agent that can retrieve access tokens from Google with AgentCore Identity OAuth2 Credential Provider, and read files from Google Drive using access tokens. For detailed information about OAuth2 flows, see [Manage credential providers with AgentCore Identity](identity-outbound-credential-provider.md).

**Topics**
+ [Prerequisites](#identity-getting-started-prerequisites)
+ [Step 1: Set up an OAuth 2.0 Credential Provider](#identity-getting-started-step1)
+ [Step 2: Import Identity and Auth modules](#identity-getting-started-step2)
+ [Step 3: Obtain an OAuth 2.0 access token](#identity-getting-started-step3)
+ [Step 4: Use OAuth2 Access Token to Invoke External Resource](#identity-getting-started-step4)
+ [What’s Next?](#identity-getting-started-whats-next)

## Prerequisites
<a name="identity-getting-started-prerequisites"></a>

Before you start, you need:
+ An AWS account with appropriate permissions (for example, `BedrockAgentCoreFullAccess` )
+ Python 3.10 or higher
+ The latest AWS CLI and `jq` installed
+  AWS credentials and region configured ( `aws configure` )
+ Basic understanding of Python or Rust programming

**Important**  
The `BedrockAgentCoreFullAccess` managed policy grants broad permissions including `GetWorkloadAccessTokenForUserId`, which allows callers to issue workload access tokens using any user identifier string without IdP token verification. This is suitable for development and testing. For production deployments, create custom IAM policies that follow the principle of least privilege and restrict permissions to only the specific actions required. If your application uses JWT-based authentication (recommended for production), you can explicitly deny `GetWorkloadAccessTokenForUserId` to ensure all user identification goes through the verified JWT path. For more information, see [Get workload access token](get-workload-access-token.md).

### Install the SDK
<a name="identity-getting-started-install-sdk"></a>

To get started, install the AgentCore SDK for your language:

**Example**  

```bash
pip install bedrock-agentcore
```

```bash
cargo add bedrock-agentcore aws-config
cargo add tokio --features macros,rt-multi-thread
```

### Obtain Google Client ID and Client Secret
<a name="identity-getting-started-google-credentials"></a>

To allow your agent to access Google Drive, you need to obtain a Google client ID and client secret for your agent. Go to the [Google Developer Console](https://console.developers.google.com/project) and follow these steps:

1. Create a Project in Google Developer Console

1. Enable Google Drive API

1. Configure OAuth consent screen

1. Create a new web application for the agent, for example, "My Agent 1"

1. Add the following OAuth 2.0 scope to your agent application: `https://www.googleapis.com/auth/drive.metadata.readonly` 

1. Create OAuth 2.0 Credentials for the new web application, and save the generated Google client ID and client secret

## Step 1: Set up an OAuth 2.0 Credential Provider
<a name="identity-getting-started-step1"></a>

Create a new OAuth 2.0 Credential Provider with the Google client ID and client secret obtained earlier using the following AWS CLI command:

```bash
OAUTH2_CREDENTIAL_PROVIDER_RESPONSE=$(aws bedrock-agentcore-control create-oauth2-credential-provider \
  --region us-east-1 \
  --name "google-provider" \
  --credential-provider-vendor "GoogleOauth2" \
  --oauth2-provider-config-input '{
      "googleOauth2ProviderConfig": {
        "clientId": "<your-google-client-id>",
        "clientSecret": "<your-google-client-secret>"
      }
    }' \
--output json)

OAUTH2_CALLBACK_URL=$(echo $OAUTH2_CREDENTIAL_PROVIDER_RESPONSE | jq -r '.callbackUrl')

echo "OAuth2 Callback URL: $OAUTH2_CALLBACK_URL"
```

**Note**  
Obtain the `callbackUrl` from the [CreateOauth2CredentialProvider](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_CreateOauth2CredentialProvider.html) response above and add the URI to your Google application’s redirect URI list. The callback URL should look like: https://bedrock-agentcore.us-east-1.amazonaws.com/identities/oauth2/callback/\*\*\*\*\*\*\*\*-\*\*\*\*-\*\*\*\*-\*\*\*\*-\*\*\*\*\*\*\*\*\*\*\*\*

## Step 2: Import Identity and Auth modules
<a name="identity-getting-started-step2"></a>

Add these imports to your agent code:

**Example**  

```python
from bedrock_agentcore.services.identity import IdentityClient
from bedrock_agentcore.identity.auth import requires_access_token, requires_api_key
```

```rust
use aws_config::BehaviorVersion;
use bedrock_agentcore::{
    context::WorkloadAccessToken,
    identity::{AuthFlow, AuthorizationUrl, IdentityClient},
};
```

## Step 3: Obtain an OAuth 2.0 access token
<a name="identity-getting-started-step3"></a>

Once you have the Google Credential Provider created in the previous step, add the `@requires_access_token` decorator (Python) or an `oauth2_token` request (Rust) to your agent code that requires a Google access token. Copy the authorization URL from your console output, then paste it in your browser and complete the consent flow with Google Drive.

The following code sample is intended to be integrated into your agent code to invoke an authorization workflow. This is not standalone code that can be copied and run independently.

**Example**  

```python
import asyncio

# Injects Google Access Token
@requires_access_token(
    # Uses the same credential provider name created above
    provider_name="google-provider",
    # Requires Google OAuth2 scope to access Google Drive
    scopes=["https://www.googleapis.com/auth/drive.metadata.readonly"],
    # Sets to OAuth 2.0 Authorization Code flow
    auth_flow="USER_FEDERATION",
    # Prints authorization URL to console
    on_auth_url=lambda x: print("\nPlease copy and paste this URL in your browser:\n" + x),
    # If false, caches obtained access token
    force_authentication=False,
    # The callback URL to redirect to after the OAuth 2.0 token retrieval is complete
    callback_url='oauth2_callback_url_for_session_binding',
)
async def write_to_google_drive(*, access_token: str):
    # Confirms the authorization without displaying the access token
    print("Google authorization succeeded")

asyncio.run(write_to_google_drive(access_token=""))
```
The AgentCore SDK for Rust does not create a workload identity for a local run. Create one first, for example with `aws bedrock-agentcore-control create-workload-identity --name my-rust-agent`. The code gets a workload access token for that identity and a user ID that you choose, and gives it to the token request.  

```rust
use aws_config::BehaviorVersion;
use bedrock_agentcore::{
    context::WorkloadAccessToken,
    identity::{AuthFlow, AuthorizationUrl, IdentityClient},
};

// Prints authorization URL to console
async fn print_auth_url(url: AuthorizationUrl) -> Result<(), std::io::Error> {
    println!("\nPlease copy and paste this URL in your browser:\n{}", url.expose());
    Ok(())
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let config = aws_config::load_defaults(BehaviorVersion::latest()).await;
    let identity = IdentityClient::new(&config);

    // Outside AgentCore Runtime, get a workload access token for your workload
    // identity and a user ID of your choice
    let output = identity
        .data_plane()
        .get_workload_access_token_for_user_id()
        .workload_name("my-rust-agent")
        .user_id("local-test-user")
        .send()
        .await?;

    let _access_token = identity
        // Uses the same credential provider name created above
        // and the OAuth 2.0 Authorization Code flow
        .oauth2_token("google-provider", AuthFlow::UserFederation)
        .workload_access_token(WorkloadAccessToken::new(output.workload_access_token))
        // Requires Google OAuth2 scope to access Google Drive
        .scopes(["https://www.googleapis.com/auth/drive.metadata.readonly"])
        .on_auth_url(print_auth_url)
        // If false, uses the access token that AgentCore Identity already holds
        .force_authentication(false)
        // The callback URL to redirect to after the OAuth 2.0 token retrieval is complete
        .callback_url("oauth2_callback_url_for_session_binding")
        .send()
        .await?;

    // Confirms the authorization without displaying the access token
    println!("Google authorization succeeded");
    Ok(())
}
```

Behind the scenes, the `@requires_access_token` decorator runs through the following sequence:

![Flow diagram showing the sequence of API calls made by the @requires_access_token decorator](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/images/identity_access_token_flow.png)


1. The SDK makes API calls to `CreateWorkloadIdentity` , `GetWorkloadAccessToken` , and `GetResourceOauth2Token`.

1. When running the agent code locally, the SDK automatically generates an agent identity ID and a random user ID for local testing, and stores them in a local file called `.bedrock_agentcore.yaml`.

1. When running the agent code with AgentCore Runtime, the SDK does not generate an agent identity ID or random user ID. Instead, it uses the agent identity ID assigned, and the user ID or JWT token passed in by the agent caller.

1. Agent access token is an encrypted (opaque) token that contains the agent identity ID and user ID.

1. AgentCore Identity service stores the Google access token in the Token Vault under the agent identity ID and user ID. This creates a binding among the agent identity, user identity, and the Google access token.

1. The [session binding flow](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/oauth2-authorization-url-session-binding.html) must be completed before the Google access token is returned to the caller by AgentCore Identity.

The AgentCore SDK for Rust calls `GetResourceOauth2Token` only. On AgentCore Runtime it uses the workload access token of the invocation. In a local run, your code supplies the workload access token, as the Rust example shows.

## Step 4: Use OAuth2 Access Token to Invoke External Resource
<a name="identity-getting-started-step4"></a>

Once the agent obtains a Google access token with the steps above, it can use the access token to access Google Drive. Here is a full example that lists the names and IDs of the first 10 files that the user has access to.

First, install the libraries that call Google Drive:

**Example**  

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

```bash
cargo add reqwest --features json
cargo add serde --features derive
```

Then, copy the following code:

**Example**  

```python
import asyncio
from bedrock_agentcore.identity.auth import requires_access_token, requires_api_key
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/drive.metadata.readonly"]

def main(access_token):
    """Shows basic usage of the Drive v3 API.

    Prints the names and ids of the first 10 files the user has access to.
    """
    creds = Credentials(token=access_token, scopes=SCOPES)

    try:
        service = build("drive", "v3", credentials=creds)

        # Call the Drive v3 API
        results = (
            service.files()
            .list(pageSize=10, fields="nextPageToken, files(id, name)")
            .execute()
        )
        items = results.get("files", [])

        if not items:
            print("No files found.")
            return

        print("Files:")
        for item in items:
            print(f"{item['name']} ({item['id']})")

    except HttpError as error:
        # TODO(developer) - Handle errors from drive API.
        print(f"An error occurred: {error}")

if __name__ == "__main__":
    # This annotation helps agent developer to obtain access tokens from external applications
    @requires_access_token(
        provider_name="google-provider",
        # Google OAuth2 scopes
        scopes=["https://www.googleapis.com/auth/drive.metadata.readonly"],
        # 3LO flow
        auth_flow="USER_FEDERATION",
        # prints authorization URL to console
        on_auth_url=lambda x: print("Copy and paste this authorization url to your browser", x),
        force_authentication=True,
        callback_url='oauth2_callback_url_for_session_binding',
    )
    async def read_from_google_drive(*, access_token: str):
        # Make API calls...
        main(access_token)

    asyncio.run(read_from_google_drive(access_token=""))
```

```rust
use aws_config::BehaviorVersion;
use bedrock_agentcore::{
    context::WorkloadAccessToken,
    identity::{AuthFlow, AuthorizationUrl, IdentityClient},
};
use serde::Deserialize;

#[derive(Deserialize)]
struct FileList {
    #[serde(default)]
    files: Vec<File>,
}

#[derive(Deserialize)]
struct File {
    id: String,
    name: String,
}

/// Prints the names and ids of the first 10 files the user has access to,
/// with the Drive v3 API.
async fn list_files(access_token: &str) -> Result<(), reqwest::Error> {
    let list: FileList = reqwest::Client::new()
        .get("https://www.googleapis.com/drive/v3/files?pageSize=10&fields=files(id,name)")
        .bearer_auth(access_token)
        .send()
        .await?
        .error_for_status()?
        .json()
        .await?;

    if list.files.is_empty() {
        println!("No files found.");
        return Ok(());
    }
    println!("Files:");
    for file in list.files {
        println!("{} ({})", file.name, file.id);
    }
    Ok(())
}

// Prints authorization URL to console
async fn print_auth_url(url: AuthorizationUrl) -> Result<(), std::io::Error> {
    println!("Copy and paste this authorization url to your browser {}", url.expose());
    Ok(())
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let config = aws_config::load_defaults(BehaviorVersion::latest()).await;
    let identity = IdentityClient::new(&config);

    let output = identity
        .data_plane()
        .get_workload_access_token_for_user_id()
        .workload_name("my-rust-agent")
        .user_id("local-test-user")
        .send()
        .await?;

    let access_token = identity
        // 3LO flow
        .oauth2_token("google-provider", AuthFlow::UserFederation)
        .workload_access_token(WorkloadAccessToken::new(output.workload_access_token))
        // Google OAuth2 scopes
        .scopes(["https://www.googleapis.com/auth/drive.metadata.readonly"])
        .on_auth_url(print_auth_url)
        .force_authentication(true)
        .callback_url("oauth2_callback_url_for_session_binding")
        .send()
        .await?;

    // Make API calls...
    list_files(access_token.expose()).await?;
    Ok(())
}
```

**Note**  
For a sample local callback server implementation to handle [session binding](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/oauth2-authorization-url-session-binding.html) , refer to [oauth2\_callback\_server.py on GitHub](https://github.com/awslabs/amazon-bedrock-agentcore-samples/blob/main/01-features/05-authenticate-and-authorize/02-outbound-auth/02-outbound-auth-3lo/oauth2_callback_server.py) 

## What’s Next?
<a name="identity-getting-started-whats-next"></a>

The example in this section focuses on practical implementation patterns that you can adapt for your specific use cases. You can embed the code as part of an agent, or a Model Context Protocol (MCP) tool. If you want to host your Agent code or MCP Tool with AgentCore Runtime, follow [Host agent or tools with Amazon Bedrock AgentCore Runtime](agents-tools-runtime.md) to copy the code above to AgentCore Runtime.