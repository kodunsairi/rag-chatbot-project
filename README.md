# LangChain RAG Project 🚀

> **Note:** This project was developed from start to finish via pair programming with **Antigravity** (AI Coding Assistant). 🦾

This project is a foundational Retrieval-Augmented Generation (RAG) application built using LangChain, OpenAI, and ChromaDB. It fetches long-form content from the web (e.g., Wikipedia), saves it into a vector database, and then answers user questions strictly based on these source documents.

## Features
- **Web Scraping (WebBaseLoader):** Fetches content from one or more specified URLs.
- **Smart Text Splitting:** Uses `RecursiveCharacterTextSplitter` to divide long text into small, overlapping chunks that the LLM can process.
- **Local Vector Storage:** The vector database (using OpenAI Embeddings) created with `Chroma` is persistently stored in the `.chroma` directory within your project.
- **Interactive Terminal Bot:** Runs an interactive loop where the user can continuously ask questions through the console (`gpt-3.5-turbo`).

## Installation & Usage

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Your API Key:**
   Create a `.env` file in the project directory and enter your OpenAI API key as follows:
   ```env
   OPENAI_API_KEY=sk-xxxx...
   ```

3. **Run the Application:**
   ```bash
   python main.py
   ```
   Once you run it, a "Senin Sorun:" (Your Question:) prompt will appear in the console. You can type your questions and simply type "exit" or "quit" to stop the bot.
