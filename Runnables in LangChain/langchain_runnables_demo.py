# import random

# #  ***************************** Problems with Creating lot of chain as per use case *****************************

# # the chain classes are not flexible e.g if we have to make 2 LLM calls where firstly we generate a joke and then ask again the LLM 
# # the meaning of the joke. With this chain we can't make 2 LLM calls. 

# # Is it possible to handle multiple calls by an LLM ?
# # Its difficult. That's why its not flexible here to create any kind of workflows. 

# # Main problem is: The way we are interacting is to interact with NakliLLM we use predict() and NakliPromptTemplate we are using format()
# # Solution: we have to standardized the classes. Then only we can create flexible chains.
# # Creating Standardized components with the help of Runnables and chaining together standardized components.

# class NakliLLM:
#     def __init__(self):
#         print("LLM Created")

#     def predict(self, prompt):

#         response_list = [
#             'Delhi is the capital of India',
#             'IPL is the cricket tournament in India',
#             'AI stands for Artificial Intelligence'
#         ]

#         return {'response': random.choice(response_list)}
    

# # llm = NakliLLM()
# # print(llm)
# # print(llm.predict('What is the capital of India ?'))


# class NakliPromptTemplate: 

#     def __init__(self, template, input_variables):
#         self.template = template
#         self.input_variables = input_variables

#     def format(self, input_dict):
#         return self.template.format(**input_dict)

# template = NakliPromptTemplate(
#     template = 'Write a {length} poem about {topic}',
#     input_variables = ['length', 'topic']
# )    

# prompt = template.format({'length': 'short', 'topic': 'India'})

# # llm = NakliLLM()
# # result = llm.predict(prompt)


# # Creating NakliLLMChain to connect prompt template and NakliLLM components
# class NakliLLMChain:

#     def __init__(self, llm, prompt):
#         self.llm = llm
#         self.prompt = prompt

#     def run(self, input_dict):
#         final_prompt = self.prompt.format(input_dict)
#         result = self.llm.predict(final_prompt)
#         return result['response']


# template = NakliPromptTemplate(
#     template = 'Write a {length} poem about {topic}',       
#     input_variables = ['length', 'topic']
# )

# llm = NakliLLM()
# chain = NakliLLMChain(llm, prompt)
# result = chain.run({'length': 'short', 'topic': 'India'})
# print(result)



# ***************************** Creating Standardized Component *****************************
import random
from abc import ABC, abstractmethod

class Runnable(ABC):
        
    @abstractmethod
    def invoke(input_data):
        pass


class NakliLLM(Runnable):
    def __init__(self):
        print("LLM Created")

    def invoke(self, prompt): 
        response_list = [
            'Delhi is the capital of India',
            'IPL is the cricket tournament in India',
            'AI stands for Artificial Intelligence'
        ]

        return {'response': random.choice(response_list)}

    # we can add warning while sending the message to users since the old users are using this method. we can tell them this method is deprecated and will be removed soon rather that directly removing it.
    def predict(self, prompt):

        response_list = [
            'Delhi is the capital of India',
            'IPL is the cricket tournament in India',
            'AI stands for Artificial Intelligence'
        ]

        return {'response': random.choice(response_list)}
    

class NakliPromptTemplate(Runnable): 

    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables

    def invoke(self, input_dict):
        return self.template.format(**input_dict)

    # we can add warning while sending the message to users since the old users are using this method. we can tell them this method is deprecated and will be removed soon rather that directly removing it.
    def format(self, input_dict):
        return self.template.format(**input_dict)
    

# Creating NakliLLMChain to connect prompt template and NakliLLM components
class NakliLLMChain:

    def __init__(self, llm, prompt):
        self.llm = llm
        self.prompt = prompt

    def run(self, input_dict):
        final_prompt = self.prompt.format(input_dict)
        result = self.llm.predict(final_prompt)
        return result['response']


class NakliStrOutputParser(Runnable):

    def __init__(self):
        pass

    def invoke(self, input_data):
        return input_data['response']


class RunnableConnector(Runnable): 

    def __init__(self, runnable_list):
        self.runnable_list = runnable_list          

    def invoke(self, input_data):

        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)

        return input_data



template = NakliPromptTemplate(
    template = 'Write a {length} poem about {topic}',
    input_variables = ['length', 'topic']
)    

# llm = NakliLLM()
# parser = NakliStrOutputParser()

# chain = RunnableConnector([template, llm, parser])

# result = chain.invoke({'length': 'long', 'topic': 'India'})
# print(result)


# ******************************** Connecting Multiple Runnables and Forming Chains, Connecting Multiple Chains and create bigger chains ********************************

# Chain 1: Joke Generator: user will send the prompt on the topic and this chain will generate the joke as an output.
# Chain 2: This will get the input as joke and will generate the explanation
# Connecting Chain 1 and Chain 2

template1 = NakliPromptTemplate(
    template = 'Write a joke about {topic}',
    input_variables=['topic']
)

template2 = NakliPromptTemplate(
    template = 'Explain the following joke: {response}',
    input_variables=['response'] 
)

llm = NakliLLM()
parser = NakliStrOutputParser()

chain1 = RunnableConnector([template1, llm])
chain2 = RunnableConnector([template2, llm, parser])

final_chain = RunnableConnector([chain1, chain2])

result = final_chain.invoke({'topic': 'Cricket'})
print(result)


# Summary
# Create components which are standardized with the help of Runnable Interface.
# we can create multiple chains with the help of Runnable Interface.

