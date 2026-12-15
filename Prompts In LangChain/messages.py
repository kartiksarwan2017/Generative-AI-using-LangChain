# from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv

# load_dotenv()

# model = ChatOpenAI()

# messages = [
#     SystemMessage(content='You are a helpful assistant'),
#     HumanMessage(content='Tell me about Langchain')
# ]

# result = model.invoke(messages)
# messages.append(AIMessage(content=result.content))

# print(messages)


from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_ollama import ChatOllama

# Initialize local open-source LLM
model = ChatOllama(
    model="qwen2.5:7b",
    base_url="http://localhost:11434",
    temperature=0.7
)

# Define conversation messages
messages = [
    SystemMessage(content="You are a helpful assistant"),
    HumanMessage(content="Tell me about LangChain")
]

# Get response from LLM
result = model.invoke(messages)

# Append AI response to conversation history
messages.append(AIMessage(content=result.content))

# Print conversation
print(messages)
