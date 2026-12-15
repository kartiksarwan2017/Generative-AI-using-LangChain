from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

model = ChatOllama(model="qwen2.5:1.5b")
parser = JsonOutputParser()

template = PromptTemplate(
    template='Give me the name, age and city of a fictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)



# prompt = template.format()
# result = model.invoke(prompt)
# final_result = parser.parse(result.content)

# print("final_result: ", final_result)
# print("data type of final_result: ", type(final_result))

# # Look for 'person'; if not found, use final_result itself
# person_data = final_result.get('person', final_result)

# print("person_data: ", person_data)

# name = person_data.get('name')
# age = person_data.get('age')
# city = person_data.get('city')

# print(f"Name: {name}, Age: {age}, City: {city}")


# USING CHAINS
chain = template | model | parser
result = chain.invoke({})

print("result: ", result)
print("data type of result: ", type(result))

# # Safely get the person dict (handles both nested {'person': {...}} and flat {...})
# person = result.get('person', result) if isinstance(result, dict) else {}

# print("Person dictionary:", person)
# print("Name:", person.get('name'))
# print("Age:", person.get('age'))
# print("City:", person.get('city'))



# ***************** Example 2 ******************* 
template1 = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

chain = template1 | model | parser
result = chain.invoke({'topic': 'Benefits of reciting Narsimha Kavacham'})
print(result)