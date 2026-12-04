# List input items for a response | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/list-input-items

microsoft-foundry.rest.security.o-auth2-auth 

Responses

# List input items for a response

GET/openai/v1/responses/{response\_id}/input\_items

Retrieves the input items associated with the specified response.

## Path parameters

response\_idstringrequired

The response id path parameter.

## Query parameters

limitinteger

A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.

orderenum

Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and`desc` for descending order.

ascdesc

afterstring

A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj\_foo, your subsequent call can include after=obj\_foo in order to fetch the next page of the list.

beforestring

A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj\_foo, your subsequent call can include before=obj\_foo in order to fetch the previous page of the list.

## Header parameters

x-ms-user-identitystring

Opaque per-user identity string used to scope endpoint-scoped data to a specific end user. The caller must have the `agents/endpoints/UserIdentityImpersonation/action` RBAC permission.

## Responses

The request has succeeded.

### Headers

x-agent-session-idstring

Session ID for this request. Only present for hosted agent responses. Returns the provided session ID or an auto-generated one if not provided in the request.

### Body

Content-Type: application/json

dataOpenAI.ItemResource[]required

The requested list of items.

first\_idstring

The first ID represented in this list.

last\_idstring

The last ID represented in this list.

has\_morebooleanrequired

A value indicating whether there are additional values available not captured in this list.

Client error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

Server error

### Body

Content-Type: application/json

errorOpenAI.Errorrequired

codestring | nullrequired

messagestringrequired

paramstring | null

typestring

misalignmentOpenAI.MisalignmentErrorDetailsResource

review\_targetstring | null

error\_typestring | enum

 Any of the following: 

string

enum

potentially\_unintended\_data\_transferpotentially\_unintended\_data\_accesspotentially\_unintended\_destructive\_activityother

detailed\_explanationstring

The public explanation for this block.

steerOpenAI.\_MisalignmentSteer

messagestringrequired

The public continuation instruction.

detailsOpenAI.Error[]

Additional errors that contributed to this failure.

additionalInfoobject

Additional structured information about the failure.

debugInfoobject

Diagnostic information supplied by the service for troubleshooting.

## Request

```curl
curl https://api.openai.com/v1/responses/resp_abc123/input_items \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

```javascript
import OpenAI from "openai";
const client = new OpenAI();

const response = await client.responses.inputItems.list("resp_123");
console.log(response.data);
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
page = client.responses.input_items.list(
    response_id="response_id",
)
page = page.data[0]
print(page)
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

// Automatically fetches more pages as needed.
for await (const responseItem of client.responses.inputItems.list('response_id')) {
  console.log(responseItem);
}
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/option"
    "github.com/openai/openai-go/responses"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    page, err := client.Responses.InputItems.List(
        context.TODO(),
        "response_id",
        responses.InputItemListParams{},
    )
    if err != nil {
        panic(err.Error())
    }
    fmt.Printf("%+v
", page)
}
```

```java
package com.openai.example;

import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.responses.inputitems.InputItemListPage;
import com.openai.models.responses.inputitems.InputItemListParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        InputItemListPage page = client.responses().inputItems().list("response_id");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

page = openai.responses.input_items.list("response_id")

puts(page)
```

## Response

```json
{
  "object": "list",
  "data": [
    {
      "id": "msg_abc123",
      "type": "message",
      "role": "user",
      "content": [
        {
          "type": "input_text",
          "text": "Tell me a three sentence bedtime story about a unicorn."
        }
      ]
    }
  ],
  "first_id": "msg_abc123",
  "last_id": "msg_abc123",
  "has_more": false
}
```