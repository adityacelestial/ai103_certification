from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient



project_endpoint="https://adityasaividiadaagent-resource.services.ai.azure.com/api/projects/adityasaividiadaagent"


project_client=AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential()
)

# now we create a chat client witht he Azure project client

chat_client=project_client.get_openai_client()


responses=chat_client.responses.create(
    model="gpt-5.2",
    input="What is the capital of america?"
)
print(responses.output_text)
print(responses.id)
print(responses.usage.total_tokens)
print(responses.status)
print("The above is an normal call:")

print("\n")
print("Now we will give some instructions System prompt:")

response2=chat_client.responses.create(
    model="gpt-5.4-nano",
    instructions="you are a classifier evaluate the user input was tuth or not reply in yes or no",
    input="sun rises in the west",
    temperature=0.8,
    max_output_tokens=200
    
)
print(response2.output_text)

