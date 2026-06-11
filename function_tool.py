from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
import time

project_client = AIProjectClient(
    endpoint="https://adityasaividiadaagent-resource.services.ai.azure.com/api/projects/adityasaividiadaagent",
    credential=DefaultAzureCredential()
)

client = project_client.get_openai_client()


def get_time():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


tools = [
    {
        "type": "function",
        "name": "get_time",
        "description": "Get the current date and time",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]

response = client.responses.create(
    model="gpt-5.2",
    instructions="You are a helpful assistant.",
    input="What is the date and time now?",
    tools=tools
)

# Process tool calls
for item in response.output:

    if item.type == "function_call" and item.name == "get_time":

        tool_result = get_time()

        response = client.responses.create(
            model="gpt-5.2",
            previous_response_id=response.id,
            input=[
                {
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": tool_result
                }
            ]
        )

        break

print(response.output_text)