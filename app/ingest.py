#!/usr/bin/env python
# coding: utf-8

# In[3]:


import  os
from dotenv import load_dotenv
from tqdm import tqdm
import logging


# In[6]:


from langchain.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma



# In[8]:


try:
    from langchain_community.embeddings import OllamaEmbeddings
    from langchain_community.vectorstores import  Ollama
except Exception:
    OllamaEmbeddings=None
    Ollama=None


# In[6]:


from dotenv import load_dotenv
import logging
import os
load_dotenv()
logging.basicConfig(level=logging.INFO)

BASE_DIR=os.path.dirname(__file__)
DOCS_DIR = os.path.join(BASE_DIR, "data", "docs") 
PERSIST_DIR=os.path.join(BASE_DIR,'persist')

USE_OLLAMA=os.getenv("USE_OLLAMA",'0')==1




# In[1]:


import os
import glob
import logging
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain.vectorstores import Chroma

# Load environment variables
load_dotenv()
logging.basicConfig(level=logging.INFO)

# Base directories
BASE_DIR = os.getcwd()   # works inside Jupyter or VS Code
DOCS_DIR = os.path.join(BASE_DIR, "data", "docs")
PERSIST_DIR = os.path.join(BASE_DIR, "persist")

def main():
    # Find all PDFs in docs folder
    pdf_files = glob.glob(os.path.join(DOCS_DIR, "*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(f"No PDFs found inside {DOCS_DIR}")

    pdf_path = pdf_files[0]  # Take the first PDF
    print(f"Using PDF: {pdf_path}")

    # Load PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    logging.info(f"Loaded {len(documents)} pages from {pdf_path}")

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(documents)
    logging.info(f"Split into {len(chunks)} chunks")

    # Create embeddings
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    # Store in Chroma
    vectordb = Chroma.from_documents(
        chunks,
        embedding=embeddings,
        persist_directory=PERSIST_DIR
    )
    vectordb.persist()
    logging.info(f"Persisted Chroma DB at {PERSIST_DIR}")

if __name__ == "__main__":
    main()

