
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FakeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

# Sample knowledge base
documents = [
    Document(page_content="Machine Learning enables systems to learn from data."),
    Document(page_content="Artificial Intelligence focuses on intelligent machines."),
    Document(page_content="RAG combines document retrieval with language generation."),
    Document(page_content="Python is widely used for AI and data science.")
]

# Split documents into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks = splitter.split_documents(documents)

# Generate embeddings and store in ChromaDB
embeddings = FakeEmbeddings(size=384)

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="hackathon_knowledge"
)

# Retrieve relevant documents
query = "What is Retrieval Augmented Generation?"

results = vector_store.similarity_search(query, k=2)

print("RAG DOCUMENT RETRIEVAL")
print("----------------------")

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}:")
    print(result.page_content)
