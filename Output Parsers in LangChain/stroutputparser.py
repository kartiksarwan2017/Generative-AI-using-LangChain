# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate

# load_dotenv()

# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-2-2b-it",
#     task="text-generation"
# )

# model = ChatHuggingFace(llm = llm)


# # 1st prompt -> detailed report
# template1 = PromptTemplate(
#     template='Write a detailed report on {topic}',
#     input_variables=['topic']
# )


# # 2nd promp -> summary
# template2 = PromptTemplate(
#     template='Write a 5 line summary on the following text. /n {text}',
#     input_variables=['text']
# )


# prompt1 = template1.invoke({'topic': 'black hole'})
# result = model.invoke(prompt1)

# prompt2 = template2.invoke({'text': result.content})
# result1 = model.invoke(prompt2)

# print(result1.content)



# USING FREE LLM 
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

# Initialize local open-source LLM
model = ChatOllama(
    model="qwen2.5:1.5b"
)

# 1st prompt -> detailed report
template1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)

# 2nd prompt -> summary
template2 = PromptTemplate(
    template="Write a 5 line summary on the following text:\n{text}",
    input_variables=["text"]
)

# Generate detailed report
prompt1 = template1.invoke({"topic": "black hole"})
result = model.invoke(prompt1)

# Generate summary from the detailed report
prompt2 = template2.invoke({"text": result.content})
result1 = model.invoke(prompt2)

# Print final summary
print(result1.content)
