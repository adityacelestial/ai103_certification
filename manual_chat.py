from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient


project_client=AIProjectClient(
    endpoint="https://adityasaividiadaagent-resource.services.ai.azure.com/api/projects/adityasaividiadaagent",
    credential=DefaultAzureCredential()
)


client=project_client.get_openai_client()
conversation_messages=[
    {
        "role": "system",
        "content": "You are a helpful AI assistant that answers questions and provides information."
    }
]

while True:


    
    inp=input("enter the input:")
    if inp=="quit":
        print("exiting")
        break
    conversation_messages.append({"role":"user","content":inp})
    response=client.chat.completions.create(
        model="gpt-5.4-nano",
        messages=conversation_messages
    )
    conversation_messages.append({"role":"assistant","content":response.choices[0].message.content})
    print(conversation_messages)
    print(response.choices[0].message.content)