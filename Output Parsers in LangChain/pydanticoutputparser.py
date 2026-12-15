from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

# Define a Model
model = ChatOllama(model="qwen2.5:1.5b")

class Person(BaseModel): 
    name: str = Field(description='Name of the person')
    age: int = Field(description='Age of the person')
    city: str = Field(description='Name of the city the person belongs to')

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template='Generate the name, age and city of the fictional {place} person \n {format_instruction}',
    input_variables = ['place'],
    partial_variables= { 'format_instruction': parser.get_format_instructions() }
)

# prompt = template.invoke({'place': 'Indian'})
# print(prompt)

# result = model.invoke(prompt)

# final_result = parser.parse(result.content)
# print(final_result)


# USING CHAIN
chain = template | model | parser

final_result = chain.invoke({'place': 'Sri Lankan'})
print(final_result)