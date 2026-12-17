from langchain_classic.chains import RetrievalQA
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

# 4. Initialize retriever & LLM
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
llm = ChatOllama(model="qwen2.5:1.5b", temperature=0.3)

# 5. Create RetrievalQA chain (it handles retrieval + prompting automatically)
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever
)

# 6. Run query
query = "What are the key takeaways from the document?"
answer = qa_chain.invoke({"query": query})["result"]

print("Answer:", answer)
