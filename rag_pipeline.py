
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FakeEmbeddings

# Knowledge base
documents = [
    Document(page_content="Python is a popular programming language."),
    Document(page_content="Machine learning learns patterns from data."),
    Document(page_content="RAG stands for Retrieval Augmented Generation."),
    Document(page_content="ChromaDB stores and searches vector embeddings."),
    Document(page_content="LangChain helps build applications using LLMs.")
]

# Split documents into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=10
)
chunks = splitter.split_documents(documents)

# Create vector database
embeddings = FakeEmbeddings(size=384)

vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="hackindia_rag"
)

# Retrieve relevant information
query = "Explain Retrieval Augmented Generation"

results = vector_db.similarity_search(query, k=3)

print("RAG SEARCH RESULTS")

for result in results:
    print("-", result.page_content)
