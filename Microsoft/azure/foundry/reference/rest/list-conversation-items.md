# List conversation items | Microsoft Learn

来源：https://learn.microsoft.com/en-us/azure/foundry/reference/rest/list-conversation-items

microsoft-foundry.rest.security.o-auth2-auth 

Conversations

# List conversation items

GET/openai/v1/conversations/{conversation\_id}/items

Returns the items belonging to the specified conversation.

## Path parameters

conversation\_idstringrequired

The id of the conversation on which the items needs to be listed.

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

item\_typestring | enum

Filter by item type. If provided, only items of the specified type will be returned.

 Any of the following: 

string

enum

messageoutput\_messagefile\_search\_callcomputer\_callcomputer\_call\_outputweb\_search\_callfunction\_callfunction\_call\_outputtool\_search\_calltool\_search\_outputadditional\_toolsconfiguration\_updatereasoningcompactionimage\_generation\_callcode\_interpreter\_calllocal\_shell\_calllocal\_shell\_call\_outputshell\_callshell\_call\_outputapply\_patch\_callapply\_patch\_call\_outputmcp\_list\_toolsmcp\_approval\_requestmcp\_approval\_responsemcp\_callcustom\_tool\_call\_outputcustom\_tool\_callstructured\_outputsoauth\_consent\_requestmemory\_search\_callmemory\_command\_preview\_callmemory\_command\_preview\_call\_outputworkflow\_actiona2a\_preview\_calla2a\_preview\_call\_outputbing\_grounding\_callbing\_grounding\_call\_outputsharepoint\_grounding\_preview\_callsharepoint\_grounding\_preview\_call\_outputazure\_ai\_search\_callazure\_ai\_search\_call\_outputbing\_custom\_search\_preview\_callbing\_custom\_search\_preview\_call\_outputopenapi\_callopenapi\_call\_outputbrowser\_automation\_preview\_callbrowser\_automation\_preview\_call\_outputfabric\_dataagent\_preview\_callfabric\_dataagent\_preview\_call\_outputazure\_function\_callazure\_function\_call\_output

## Header parameters

x-ms-user-identitystring

Opaque per-user identity string used to scope endpoint-scoped data to a specific end user. The caller must have the `agents/endpoints/UserIdentityImpersonation/action` RBAC permission.

## Responses

The request has succeeded.

### Body

Content-Type: application/json

dataOpenAI.OutputItem[]required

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
curl "https://api.openai.com/v1/conversations/conv_123/items?limit=10" \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

```javascript
import OpenAI from "openai";
const client = new OpenAI();

const items = await client.conversations.items.list("conv_123", { limit: 10 });
console.log(items.data);
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),  # This is the default and can be omitted
)
page = client.conversations.items.list(
    conversation_id="conv_123",
)
page = page.data[0]
print(page)
```

```csharp
using System;
using OpenAI.Conversations;

OpenAIConversationClient client = new(
    apiKey: Environment.GetEnvironmentVariable("OPENAI_API_KEY")
);

ConversationItemList items = client.ConversationItems.List(
    conversationId: "conv_123",
    new ListConversationItemsOptions { Limit = 10 }
);
Console.WriteLine(items.Data.Count);
```

```nodejs
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env['OPENAI_API_KEY'], // This is the default and can be omitted
});

// Automatically fetches more pages as needed.
for await (const conversationItem of client.conversations.items.list('conv_123')) {
  console.log(conversationItem);
}
```

```go
package main

import (
    "context"
    "fmt"

    "github.com/openai/openai-go"
    "github.com/openai/openai-go/conversations"
    "github.com/openai/openai-go/option"
)

func main() {
    client := openai.NewClient(
        option.WithAPIKey("My API Key"),
    )
    page, err := client.Conversations.Items.List(
        context.TODO(),
        "conv_123",
        conversations.ItemListParams{},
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
import com.openai.models.conversations.items.ItemListPage;
import com.openai.models.conversations.items.ItemListParams;

public final class Main {
    private Main() {}

    public static void main(String[] args) {
        OpenAIClient client = OpenAIOkHttpClient.fromEnv();

        ItemListPage page = client.conversations().items().list("conv_123");
    }
}
```

```ruby
require "openai"

openai = OpenAI::Client.new(api_key: "My API Key")

page = openai.conversations.items.list("conv_123")

puts(page)
```

## Response

```json
{
  "object": "list",
  "data": [
    {
      "type": "message",
      "id": "msg_abc",
      "status": "completed",
      "role": "user",
      "content": [
        {"type": "input_text", "text": "Hello!"}
      ]
    }
  ],
  "first_id": "msg_abc",
  "last_id": "msg_abc",
  "has_more": false
}
```