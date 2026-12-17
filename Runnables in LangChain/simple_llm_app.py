from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

# Initialize local open-source LLM
llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

# Create a prompt template
prompt = PromptTemplate(
    template="Suggest a catchy blog title about {topic}",
    input_variables=["topic"]
)

# Define the input
topic = input("Enter a topic: ")

# Format the prompt manually using PromptTemplate
formatted_prompt = prompt.format(topic=topic)

# Call the chat model and extract the string response
response = llm.invoke(formatted_prompt)
blog_title = response.content

# Print the output
print("Generated Blog Title:", blog_title)