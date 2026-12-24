from anthropic import Anthropic
from decouple import config

client = Anthropic(
    api_key=config("ANTHROPIC_API_KEY"),
    default_headers={
        "anthropic-workspace-id": config("ANTHROPIC_WORKSPACE_ID"),
    },
)

message = client.messages.create(
    model=config("ANTHROPIC_MODEL"),
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)

print(message.content[0].text)