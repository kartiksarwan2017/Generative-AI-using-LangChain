from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Load document
loader = TextLoader("docs.txt", encoding="utf-8")
documents = loader.load()

# 2. Split into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = text_splitter.split_documents(documents)

# 3. Create open-source local embeddings & build FAISS index
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(docs, embeddings)

# 4. Retrieve relevant chunks
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
# query = "What are the key takeaways from the document?"
query = input("Enter your prompt - ")
retrieved_docs = retriever.invoke(query)
retrieved_text = "\n\n".join([doc.page_content for doc in retrieved_docs])

# 5. Generate grounded answer using ChatOllama
llm = ChatOllama(model="qwen2.5:1.5b", temperature=0.3)
prompt = (
    "Answer the question using only the provided context. "
    "If the answer is not in the context, say you don't know.\n\n"
    f"Context:\n{retrieved_text}\n\n"
    f"Question: {query}"
)
answer = llm.invoke(prompt).content

print("Answer:", answer)