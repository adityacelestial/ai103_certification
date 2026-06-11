from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

project_client=AIProjectClient(
    endpoint="https://adityasaividiadaagent-resource.services.ai.azure.com/api/projects/adityasaividiadaagent",
    credential=DefaultAzureCredential()
)


openai_client=project_client.get_openai_client()



last_response_id=None

while True:
    inp=input("YOU: ")
    if inp=="quit":
        print("Exited")
        break
    if last_response_id != None:
        response=openai_client.responses.create(
            model="gpt-5.4-nano",
            input=inp,
            instructions='you are a helpful assistant reply in detail',
            previous_response_id=last_response_id,
            stream=True
        )
        
                
    else:
        response=openai_client.responses.create(
            model="gpt-5.4-nano",
            input=inp,
            instructions='you are a helpful assistant reply in detail',
        )
        print(f"Assistant: {response.output_text}")
        last_response_id=response.id
    
    for event in response:
            print(event)
