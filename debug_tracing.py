import os
from dotenv import load_dotenv

# Clear any existing env vars in memory to force reload from .env
for key in ["LANGCHAIN_TRACING_V2", "LANGCHAIN_API_KEY", "LANGCHAIN_PROJECT"]:
    if key in os.environ:
        del os.environ[key]

load_dotenv()

print("--- LangChain Env Check ---")
print(f"LANGCHAIN_TRACING_V2: {os.getenv('LANGCHAIN_TRACING_V2')}")
print(f"LANGCHAIN_API_KEY: {os.getenv('LANGCHAIN_API_KEY')[:10]}...")
print(f"LANGCHAIN_PROJECT: {os.getenv('LANGCHAIN_PROJECT')}")
print("---------------------------")

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

print("\nAttempting a test call with tracing...")
try:
    llm = ChatOpenAI(model="gpt-4o-mini")
    response = llm.invoke([HumanMessage(content="Hello, this is a tracing test.")])
    print("✅ Call successful!")
    print(f"Response: {response.content}")
    print("\nCheck LangSmith now. Look for 'personal-chef' under 'Projects'.")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
