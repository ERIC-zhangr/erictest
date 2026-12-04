

# Troubleshooting direct code deployment

Common issues and solutions when getting started with Amazon Bedrock AgentCore direct code deployment. For more troubleshooting information, see [Troubleshoot Amazon Bedrock AgentCore Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-troubleshooting.html).

## AccessDenied: Insufficient S3 permissions
<a name="permission-issues-s3"></a>

 **When this occurs:** During agent creation or update with zipped artifact in S3 via console, SDK, or CLI

 **Why this happens:** The role used to call Create/UpdateAgentRuntime does not have s3:GetObject permissions on S3 uri passed in the API input.

 **Solution:** Add s3:GetObject permission in role used to call the Agentcore Runtime create/update API.

```json
{
"Version": "2012-10-17",		 	 	 
  "Statement": [
    {
        "Effect": "Allow",
        "Action": "s3:GetObject",
        "Resource": "arn:aws:s3:::your-bucket-name/*"
    }
  ]
}
```

## AccessDenied: CMK encrypted S3 object access
<a name="permission-issues-cmk"></a>

 **When this occurs:** During agent creation with CMK-encrypted S3 objects when the execution role lacks KMS decrypt permissions.

 **Why this happens:** The role used to call Create/UpdateAgentRuntime does not have kms:Decrypt permissions on the CMK used to encrypt the S3 object containing the agent code.

 **Solution:** Add kms:Decrypt permission to the role for the specific CMK:

```json
{
"Version": "2012-10-17",		 	 	 
  "Statement": [
    {
        "Effect": "Allow",
        "Action": [
            "s3:GetObject",
            "kms:Decrypt"
        ],
        "Resource": [
            "arn:aws:s3:::your-bucket-name/*",
            "arn:aws:kms:us-west-2:your-account:key/your-cmk-key-id"
        ]
    }
  ]
}
```

## CREATE\_FAILED: Code package compatibility
<a name="code-package-compatibility"></a>

 **When this occurs:** During agent creation or update with incompatible code packages (wrong architecture, language version, or package format).

 **Why this happens:** The uploaded ZIP file contains binaries compiled for the wrong architecture, incompatible language version, or incorrect package structure that doesn’t match AgentCore Runtime requirements.

 **Solution:** 

To resolve this issue:

1. Ensure code is compiled for the CPU architecture of your agent runtime. Agent runtimes use ARM64 by default. On platform version V2, you can choose x86\_64 by setting `cpuConfigurations` when you create the runtime. For more information, see [CPU architecture](runtime-how-it-works.md#runtime-cpu-architecture).

1. Use compatible language version (check AgentCore Runtime supported versions).

1. Verify ZIP structure contains proper entry points and dependencies.

1. Rebuild packages on compatible runtime environment.

 **Error indicators:** 
+ Agent status: CREATE\_FAILED or runtime errors
+ Import errors or "cannot execute binary file" messages in cloudwatch logs
+ Architecture mismatch errors when you do getAgentRuntimeEndpoint.

## Binary architecture incompatibility
<a name="binary-architecture-incompatibility"></a>

 **When this occurs:** During agent creation when your ZIP contains native binaries compiled for a different architecture than your agent runtime’s CPU configuration.

 **Why this happens:** AgentCore Runtime validates that native binaries in your deployment package match the agent runtime’s CPU architecture. The service scans all native binary files — `.so` files for Python and both `.so` and `.node` files for Node.js — and validates their ELF headers. If any binary doesn’t match the target architecture (for example, x86\_64 binaries in an ARM64 runtime or ARM64 binaries in an x86\_64 runtime), validation fails. Agent runtimes use ARM64 by default. On platform version V2, you can choose x86\_64. For more information, see [CPU architecture](runtime-how-it-works.md#runtime-cpu-architecture).

 **Solution:** 

For ARM64 runtimes (default), use the following approaches:
+  **Python:** Use `uv pip install --python-platform aarch64-manylinux2014 --only-binary=:all:` to download arm64-compatible wheels.
+  **Node.js:** Install native modules on an arm64 machine or use `npm install --arch=arm64 --platform=linux`.
+ Alternatively, build your dependencies on an AWS Graviton-based Amazon EC2 instance to ensure arm64 compatibility.

For x86\_64 runtimes on platform version V2, use the following approaches:
+  **Python:** Use `uv pip install --python-platform x86_64-manylinux2014 --only-binary=:all:` to download x86\_64-compatible wheels.
+  **Node.js:** Install native modules on an x86\_64 machine or use `npm install --arch=x64 --platform=linux`.
+ Alternatively, build your dependencies on an x86\_64-based Amazon EC2 instance to ensure x86\_64 compatibility.

 **Error indicator:** `"Your artifact contains binary files that are incompatible with Linux ARM64."` or `"Your artifact contains binary files that are incompatible with Linux X86_64."` 

## Missing Entry Point
<a name="missing-entry-point"></a>

 **When this occurs:** During agent creation when the specified entry point file does not exist in your ZIP.

 **Why this happens:** The entry point file path you specified in the `entryPoint` configuration does not match any file in the deployment package. This can happen if the file was not included in the ZIP, the path is misspelled, or the ZIP structure differs from what you expected.

 **Solution:** 
+ Verify the entry point file exists in your ZIP: `unzip -l deployment_package.zip | grep app.js` 
+ Ensure the path in `entryPoint` matches the file path within the ZIP (including any subdirectories like `src/app.js` or `dist/index.js` )
+ For Python agents, the entry point must end with `.py` ; for Node.js agents, it must end with `.js` 

 **Error indicator:** `"The specified entrypoint could not be found or accessed in your artifact."` 

## Node.js Incompatible engines.node Declaration
<a name="node-incompatible-engines"></a>

 **When this occurs:** During Node.js agent creation when your `package.json` or a common dependency declares an `engines.node` range that excludes the target Node.js version.

 **Why this happens:** AgentCore Runtime checks the `engines.node` field in your root `package.json` and in common dependencies. If the version range excludes the target Node.js version (for example, `<18` or `>=14 <18` when deploying to Node.js 22), the agent creation fails.

 **Solution:** 
+ Update the `engines.node` field in your `package.json` to include the target Node.js version (for example, `">=18"` )
+ Update any incompatible dependencies to a version that supports the target Node.js version
+ Remove the `engines` field if it is not required

 **Error indicator:** `"Your artifact contains dependencies with engines.node declarations incompatible with the target Node.js version."` 

## Node.js Missing OTEL Package
<a name="node-missing-otel-package"></a>

 **When this occurs:** During Node.js agent creation when you specify `opentelemetry-instrument` in the entry point but the ADOT package is not included in the ZIP.

 **Why this happens:** When you use `"entryPoint": ["opentelemetry-instrument", "app.js"]` , AgentCore Runtime expects the `@aws/aws-distro-opentelemetry-node-autoinstrumentation` npm package to be present in `node_modules/` within your deployment package.

 **Solution:** 

Install the ADOT package before packaging your ZIP:

```
npm install @aws/aws-distro-opentelemetry-node-autoinstrumentation
zip -r deployment_package.zip app.js node_modules/ package.json
```

Alternatively, remove the `opentelemetry-instrument` prefix from your entry point if you don’t need auto-instrumentation.

 **Error indicator:** `"OpenTelemetry instrumentation executable not found. The ZIP file requires open-telemetry dependencies, but none are present."` 