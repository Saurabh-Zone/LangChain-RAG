import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# response = client.models.generate_content(
#     model = "gemini-2.5-flash",
#     contents = "What is the capital of India",
#     config = types.GenerateContentConfig(
#         system_instruction="You are a helpful assistant.",
#     ),
# )

# print(response.text)


response = client.models.embed_content(
    model = "gemini-embedding-001",
    contents = "Your text string goes here"
)

print(response)

print((response.embeddings[0].values)) #3072 dim (text-embedding-3-large(openai sdk))