from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

#****************** SIMPLE CHAIN EXAMPLE ******************

# Initialize local open-source LLM
model = ChatOllama(
    model="qwen2.5:1.5b"
)

prompt = PromptTemplate(
    template='Generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

# Langchain Expression Language (LCEL)
chain = prompt | model | parser

result = chain.invoke({'topic': 'Cricket'})

print(result)

chain.get_graph().print_ascii()