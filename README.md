# 📚 Naive RAG Pipeline

A beginner-friendly implementation of a **Retrieval-Augmented Generation (RAG) pipeline** using Python, LangChain, and Hugging Face.

This project demonstrates how to load a PDF document, convert its content into embeddings, retrieve relevant information through similarity search, and generate answers using a Large Language Model (LLM).

## Overview

Traditional LLMs generate responses based on their learned knowledge. RAG enhances this process by providing relevant information from external documents as context.

This project implements a basic Naive RAG workflow using a PDF document as its knowledge source.

## ⚙️ How It Works

```text
       PDF Document
             |
             v
       PDF Loading
             |
             v
       Text Splitting
             |
             v
      Hugging Face
        Embeddings
             |
             v
      In-Memory Vector
          Store
             |
             v
       User Question
             |
             v
      Similarity Search
             |
             v
       Retrieve Context
             |
             v
        Prompt Creation
             |
             v
            LLM
             |
             v
       Generated Answer
```

## ✨ Features

- **PDF Loading:** Extracts document content using PyMuPDF.
- **Text Chunking:** Splits documents into smaller overlapping chunks.
- **Embeddings:** Converts text into numerical representations using Hugging Face.
- **Vector Storage:** Stores document embeddings using LangChain's InMemoryVectorStore.
- **Similarity Search:** Retrieves relevant document chunks based on user queries.
- **LLM Integration:** Generates answers using retrieved document context.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG pipeline implementation |
| PyMuPDF | PDF document loading |
| Hugging Face | Text embeddings |
| InMemoryVectorStore | Vector storage and retrieval |
| LLM | Answer generation |
| python-dotenv | Environment configuration |

## 🔄 Implementation Workflow

1. **Import Libraries:** Load required libraries and environment variables.
2. **Load Documents:** Extract text from the PDF using PyMuPDFLoader.
3. **Split Documents:** Divide the extracted text into chunks using RecursiveCharacterTextSplitter.
4. **Initialize Models:** Configure the Hugging Face embedding model and LLM.
5. **Create Vector Store:** Generate embeddings and store them in memory.
6. **Retrieve Information:** Search for document chunks relevant to the user's question.
7. **Construct Prompt:** Combine the retrieved context with the user's question.
8. **Generate Response:** Pass the prompt to the LLM and display its answer.

## 📂 Project Structure

```text
Naive-RAG-Pipeline/
│
├── main.ipynb          # RAG pipeline implementation
├── medical_report.pdf  # Sample knowledge document
├── .env.example        # Environment configuration template
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/syed-md-moin/Naive-RAG-Pipeline.git
```

### 2. Navigate to the Project

```bash
cd Naive-RAG-Pipeline
```

### 3. Install Dependencies

```bash
pip install python-dotenv pymupdf langchain langchain-community langchain-text-splitters langchain-huggingface sentence-transformers
```

Install the LangChain integration package required by your selected chat model provider.

### 4. Configure Environment Variables

Create a `.env` file:

```env
EMBED_MODEL=your-huggingface-embedding-model
MODEL=your-chat-model
```

Configure any additional credentials required by your selected LLM provider.

### 5. Run the Notebook

```bash
jupyter notebook main.ipynb
```

Execute the notebook cells sequentially.

Make sure `medical_report.pdf` is available in the project directory.

## 📖 Key Concepts Learned

- Retrieval-Augmented Generation (RAG)
- Document loading and preprocessing
- Recursive text splitting
- Text embeddings
- Vector stores
- Semantic similarity search
- Context-based prompt construction
- LLM integration with LangChain

## 👨‍💻 Author

**Syed Mohammed Moinuddin**

Exploring Generative AI, LangChain, Retrieval-Augmented Generation, and Agentic AI.

---

⭐ If you find this project useful, consider giving it a star!
