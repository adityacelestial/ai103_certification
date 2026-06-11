from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client=OpenAI(
    base_url="https://adityasaividiadaagent-resource.services.ai.azure.com/openai/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)

response1=client.responses.create(
    model="gpt-5.4-nano",
    input="what is a machine learning?"
)

print("first output")

print(response1.output_text)

print("second_output")


response2=client.responses.create(
    model="gpt-5.4-nano",
    input="Give me some examples"
)
print(response2.output_text)