
# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv
# import streamlit as st

# load_dotenv()

# model = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite"
# )

# st.header("Research Tool")

# user_input = st.text_input("Enter your prompt:")

# if st.button("Summarize"):

#     if user_input.strip():

#         try:
#             with st.spinner("Generating response..."):

#                 result = model.invoke(user_input)

#                 # Extract text from Gemini response
#                 if isinstance(result.content, list):
#                     response_text = "\n".join(
#                         item["text"]
#                         for item in result.content
#                         if item.get("type") == "text"
#                     )
#                 else:
#                     response_text = result.content

#                 # Display formatted text
#                 st.markdown(response_text)

#         except Exception as e:
#             st.error(f"Error: {e}")

#     else:
#         st.warning("Please enter a prompt!")



# DYNAMIC PROMPTS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate, load_prompt
from dotenv import load_dotenv
import streamlit as st

# Load environment variables
load_dotenv()

# Initialize Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Streamlit UI
st.header("Research Paper Explainer")

# Dropdown 1: Research Paper
paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

# Dropdown 2: Explanation Style
style_input = st.selectbox(
    "Select Explanation Style",
    [
        "Beginner-Friendly",
        "Technical",
        "Code-Oriented",
        "Mathematical"
    ]
)

# Dropdown 3: Explanation Length
length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)"
    ]
)

template = load_prompt('template.json')

# Generate explanation
if st.button("Generate Explanation"):

    with st.spinner("Generating research paper explanation..."):

        try:
            # # Generate dynamic prompt
            # prompt = template.invoke({
            #     "paper_input": paper_input,
            #     "style_input": style_input,
            #     "length_input": length_input
            # })

            # # Send prompt to Gemini
            # result = model.invoke(prompt)

     
            # forming chain we can combine the steps of model.invoke() & template.invoke()
            chain = template | model
            result = chain.invoke({
                "paper_input": paper_input,
                "style_input": style_input,
                "length_input": length_input
            })

            # Extract response text
            if isinstance(result.content, list):
                response_text = "\n".join(
                    item["text"]
                    for item in result.content
                    if item.get("type") == "text"
                )
            else:
                response_text = result.content

            # Display response
            st.subheader("Research Paper Explanation")
            st.markdown(response_text)

        except Exception as e:
            st.error(f"Error: {e}")

