#using websearch_tool

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

project_client=AIProjectClient(
    endpoint="https://adityasaividiadaagent-resource.services.ai.azure.com/api/projects/adityasaividiadaagent",
    credential=DefaultAzureCredential()
)

client=project_client.get_openai_client()

# response=client.responses.create(
#     model='gpt-5.2',
#     input="New developements in IRAN US war?",
#     tools=[
#         {
#             "type":"web_search"
#         }
#     ]
# )

# print(response.output_text)


# for the file_search tools it helps model to retrive from the trusted private documents and ans

vector_store=client.vector_stores.create(name="pdf-policy")
client.vector_stores.files.upload_and_poll(
    vector_store_id=vector_store.id,
    file=open("./sbi_insurance.pdf","rb")
)

response=client.responses.create(
    model="gpt-5.2",
    instructions="You are an insurance Agent answer as per the document policy",
    input="process to claim hospitalization?",
    tools=[
        {
            "type":"file_search",
            "vector_store_ids":[vector_store.id]
        }
    ]
)


print(response.output_text)