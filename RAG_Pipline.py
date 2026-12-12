# Import Libraries: Loads environment variables and imports the required LangChain, Hugging Face, PDF processing, and vector store libraries.
from dotenv import load_dotenv
load_dotenv()
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain.chat_models import init_chat_model
import os
#-----------------------------------------------------------------------------------------------------


# Load PDF: Loads medical_report.pdf and extracts its content into LangChain document objects.
loader = PyMuPDFLoader(file_path="<Your-File-Path>")
docs =loader.load()
#-----------------------------------------------------------------------------------------------------

#Text Splitting: Splits the extracted document into smaller chunks of 75 characters with 30 characters of overlap.
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=50)
doc= splitter.split_documents(docs)
#-----------------------------------------------------------------------------------------------------

#Initialize Models: Initializes the Hugging Face embedding model and LLM using configurations from the .env file.
embeddings = HuggingFaceEmbeddings(
    model_name=os.getenv("EMBED_MODEL")
)
#-----------------------------------------------------------------------------------------------------

#Create Vector Store: Converts document chunks into embeddings and stores them in an in-memory vector database.
vector_store = InMemoryVectorStore.from_documents(
    documents=doc,
    embedding=embeddings
)
#-----------------------------------------------------------------------------------------------------


#Retrieve Context: Takes the user's question, performs similarity search, and collects relevant document chunks as context.
llm= init_chat_model(os.getenv("MODEL"))

query = input("quer: ")
chunks = vector_store.similarity_search(query)
context =""

for chunk in chunks:
    context+= chunk.page_content + "\n\n"
#-----------------------------------------------------------------------------------------------------


#Create Prompt: Combines the user's question and retrieved context into a prompt for the LLM.
prompt =f"""
You are a smart RAG assistant, you always provide the answer for user's Question based on the provided context. delimited by triple backticks.
```
Question : {query}
Context: {context}```
"""
#-----------------------------------------------------------------------------------------------------


#Generate Answer: Sends the prompt to the LLM and displays the generated answer.
res= llm.invoke(prompt)

print(res.content)
#-----------------------------------------------------------------------------------------------------