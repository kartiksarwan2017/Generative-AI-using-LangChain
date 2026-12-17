from langchain_classic.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


# Initialize local open-source LLM
llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0.7
)

# Create a prompt template
prompt = PromptTemplate(
    template = 'Suggest a catchy blog title about {topic}',
    input_variables = ['topic']                                               # Defines what input is needed
)


# Create an LLMChain 
chain = LLMChain(llm = llm, prompt = prompt)

# Run the chain with a specific topic
topic = input("Enter a topic: ")
output = chain.invoke({"topic": topic})["text"]

# Print the output
print("Generated Blog Title:", output)



#  ************************************ Converting it to a Runnable (the next step in your lesson) ************************************

# When you transition this exact script to Runnables (RunnableSequence), you replace LLMChain with the pipe operator:
# python
# from langchain_core.output_parsers import StrOutputParser

# chain = prompt | llm | StrOutputParser()
# output = chain.invoke({"topic": topic})