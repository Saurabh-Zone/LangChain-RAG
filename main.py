from importlib.metadata import version
from dotenv import load_dotenv
load_dotenv()

import langchain_google_genai
print(f"langchain_google_genai version: {langchain_google_genai.__version__}")

core_version = version("langchain-core")
lg_version= version("langgraph")
from langchain_google_genai import ChatGoogleGenerativeAI

print(f"langchain-core version: {core_version}")
print(f"langgraph version: {lg_version}")
# print(f"langchain_google_genai version: {ChatGoogleGenerativeAI.__version__}")





def main():
    
    #Testing Gemini
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature = 0)
    response = llm.invoke("Say,'setup complete !' in one word")
    print(response)
    
    print("Setup complete")
    
if __name__ == "__main__":
    main()