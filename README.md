# MediGuide RAG AI

MediGuide RAG AI is an intelligent medical assistant that can read prescriptions from multiple formats, extract medical information, and provide structured explanations and diet recommendations using Retrieval-Augmented Generation (RAG).

The system combines Optical Character Recognition (OCR), Large Language Models (LLMs), and vector-based semantic search to deliver context-aware medical responses.


## Features

- Upload and process medical prescriptions in multiple formats:
  - PDF
  - DOCX
  - TXT
  - Images (JPG, PNG)

- Optical Character Recognition (OCR) using EasyOCR for handwritten or scanned prescriptions

- Retrieval-Augmented Generation (RAG) using FAISS vector database

- Intelligent chatbot interface powered by LLM API (OpenRouter / DeepSeek / other models)

- Context-aware responses based on prescription content

- Diet plan generation based on medical context

- Structured medicine extraction in JSON format

- Persistent local vector storage for faster retrieval



## System Architecture

1. File Upload Module (Streamlit UI)
2. Text Extraction Layer
   - PyMuPDF for PDF
   - python-docx for DOCX
   - EasyOCR for images
3. Text Processing Layer
   - Text splitting using LangChain
4. Embedding Layer
   - Sentence Transformers (MiniLM)
5. Vector Database
   - FAISS for similarity search
6. LLM Layer
   - OpenRouter / DeepSeek / other chat models
7. Response Engine
   - Context-aware medical assistant responses



## Tech Stack

- Python
- Streamlit
- LangChain
- FAISS
- Sentence Transformers
- EasyOCR
- PyMuPDF
- OpenRouter API



## Installation

### 1. Clone the repository


git clone https://github.com/aryasmita1/mediguide-rag-ai.git
cd mediguide-rag-ai


### 2. Create virtual environment


python -m venv venv
venv\Scripts\activate


### 3. Install dependencies


pip install -r requirements.txt


### 4. Run the application


streamlit run app.py




## Environment Variables

Create a `.env` file if required:


OPENROUTER_API_KEY=your_api_key_here




## Project Structure


mediguide-rag-ai/
│
├── app.py # Main Streamlit application
├── llm.py # LLM API integration
├── requirements.txt # Dependencies
├── vectorstore/ # FAISS database (ignored in git)
├── README.md # Project documentation
└── .gitignore




## Key Capabilities

### Prescription Understanding
The system extracts text from prescriptions and converts it into structured medical knowledge.

### RAG-Based Q&A
Uses semantic search to retrieve relevant prescription chunks before generating responses.

### Medicine Extraction
Returns structured JSON output containing:
- Medicine name
- Dosage
- Frequency
- Purpose

### Diet Recommendations
Generates safe dietary suggestions based on prescription context.



## Future Improvements

- Multi-user authentication system
- Cloud-based vector storage
- Doctor dashboard interface
- Drug interaction checker
- PDF report generation
- Mobile-friendly UI



## Disclaimer

This application is intended for educational and informational purposes only. It does not provide medical diagnosis or replace professional medical advice. Always consult a licensed medical professional for healthcare decisions.


