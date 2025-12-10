#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import os
import logging
from dotenv import load_dotenv
from langchain_community.embeddings import OllamaEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_community.llms import Ollama

load_dotenv()
logging.basicConfig(level=logging.INFO)

BASE_DIR = os.getcwd()
PERSIST_DIR = os.path.join(BASE_DIR, "persist")

embeddings=OllamaEmbeddings(model='nomic-embed-text')

vectordb = Chroma(persist_directory=PERSIST_DIR,embedding_function=embeddings)

retriever=vectordb.as_retriever(search_kwargs={"k":3})

llm=Ollama(model='llama3')


templete=""" You are assistant. Use the below sentence to answer the question.
If the answer is not in the context,just say "i dont know.

context{context}
Question:
{question}

Answer:"""

prompt=PromptTemplate(template=templete,input_variables=['context','question'])

qa_chain= RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type='stuff',
    chain_type_kwargs={'prompt':prompt}

)

print("Budget speech q&a ")
print("type 'exit' to quit.\n")

while True:
    query=input("Ask a question:")
    if query.lower() in ['exit','quit']:
        break
    result=qa_chain.run(query)
    print("\nAnswer:",result,"\n")


