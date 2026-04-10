import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import WebBaseLoader
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file securely
load_dotenv(override=True)

def main():
    # Make sure API key is set
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here":
        print("ERROR: Please set your OPENAI_API_KEY in the .env file.")
        return

    print("Loading documents from Wikipedia...")
    urls = [
        "https://tr.wikipedia.org/wiki/Mustafa_Kemal_Atat%C3%BCrk",
    ]

    docs = [WebBaseLoader(url).load() for url in urls]
    docs_list = [item for sublist in docs for item in sublist]

    print("Splitting documents into chunks...")
    text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=1000, chunk_overlap=200 
    )
    doc_splits = text_splitter.split_documents(docs_list)

    print(f"Creating/updating vector store in ./.chroma with {len(doc_splits)} chunks...")
    vectorstore = Chroma.from_documents(
         documents=doc_splits,
         collection_name="rag-chroma",
         embedding=OpenAIEmbeddings(),
         persist_directory="./.chroma",
     )

    retriever = vectorstore.as_retriever()

    # The Generation Step
    print("Setting up LangChain RAG pipeline...")
    llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)

    template = """Use the following pieces of context to answer the question at the end.
If you don't know the answer, just say that you don't know, don't try to make up an answer.
Keep the answer as concise as possible.

Context: {context}

Question: {question}

Helpful Answer:"""
    custom_rag_prompt = PromptTemplate.from_template(template)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | custom_rag_prompt
        | llm
        | StrOutputParser()
    )

    # Interactive Chatbot Loop
    print("\n" + "="*50)
    print("Epey.com RAG Botu Hazır! (Çıkmak için 'exit' veya 'quit' yazın)")
    print("="*50)

    while True:
        question = input("\nSenin Sorun: ")
        if question.lower() in ['exit', 'quit']:
            print("Çıkış yapılıyor. Görüşmek üzere!")
            break
            
        if not question.strip():
            continue

        print("LLM düşünüyor (birkaç saniye sürebilir)...\n")
        response = rag_chain.invoke(question)
        print(f"Cevap: {response}\n")

if __name__ == "__main__":
    main()
