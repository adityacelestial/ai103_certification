from azure.identity import DefaultAzureCredential
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

openai_client=OpenAI(
    base_url="https://adityasaividiadaagent-resource.services.ai.azure.com/openai/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)

response=openai_client.responses.create(
    model="gpt-5.4-nano",
    input="What is capital of america?"
)
print(response)

print("calling microsoft Phi model:")


response2=openai_client.responses.create(
    model="Phi-4-mini-instruct",
    input="What is the capital of america?"
    
)

print(response2.output_text)