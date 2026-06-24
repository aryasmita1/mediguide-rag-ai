import streamlit as st
import fitz  # PyMuPDF
from docx import Document
from llm import ask_llm
import easyocr
import numpy as np
from PIL import Image
import os


# LANGCHAIN IMPORTS

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


# STREAMLIT UI

st.title("MediGuide AI - Smart Medical Assistant")


# OCR (CACHED)

@st.cache_resource
def load_reader():
    return easyocr.Reader(['en'], gpu=False)

reader = load_reader()


# EMBEDDINGS (CACHED)

@st.cache_resource
def load_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

embeddings = load_embeddings()


# FAISS STORAGE

DB_PATH = "vectorstore"

def load_vector_store():
    if os.path.exists(DB_PATH):
        return FAISS.load_local(
            DB_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )
    return None

def create_vector_store(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_text(text)

    vectorstore = FAISS.from_texts(chunks, embeddings)
    vectorstore.save_local(DB_PATH)

    return vectorstore


# DIET FUNCTION

def generate_diet_plan(context, user_query):
    prompt = f"""
You are a medical nutrition assistant.

Create a safe Indian diet plan based on the prescription.

Context:
{context}

Request:
{user_query}

Format:
1. Morning
2. Lunch
3. Dinner
4. Foods to avoid
"""
    return ask_llm(prompt)


# JSON MEDICINE EXTRACTION

def extract_medicines_json(context):
    prompt = f"""
You are a medical assistant AI.

Extract medicines from prescription and return ONLY valid JSON.

Format:
{{
  "medicines": [
    {{
      "name": "",
      "dosage": "",
      "frequency": "",
      "purpose": ""
    }}
  ],
  "warnings": []
}}

Context:
{context}
"""
    return ask_llm(prompt)


# FILE EXTRACTORS

def extract_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    return "".join(page.get_text() for page in doc)

def extract_docx(file):
    doc = Document(file)
    return "\n".join([p.text for p in doc.paragraphs])

def extract_txt(file):
    return file.read().decode("utf-8")

def extract_image(file):
    image = Image.open(file)
    image_np = np.array(image)

    result = reader.readtext(image_np)

    text = ""
    for r in result:
        text += r[1] + "\n"

    return text


# FILE UPLOAD

uploaded_file = st.file_uploader(
    "Upload Prescription",
    type=["pdf", "docx", "txt", "jpg", "jpeg", "png"]
)

text = ""

if uploaded_file is not None:

    file_type = uploaded_file.name.split(".")[-1].lower()

    if file_type == "pdf":
        text = extract_pdf(uploaded_file)

    elif file_type == "docx":
        text = extract_docx(uploaded_file)

    elif file_type == "txt":
        text = extract_txt(uploaded_file)

    elif file_type in ["jpg", "jpeg", "png"]:
        text = extract_image(uploaded_file)

    else:
        st.error("Unsupported file type")

    st.subheader("Extracted Text")
    st.text_area("Prescription Content", text, height=250)

    if text.strip():
        st.session_state.vectorstore = create_vector_store(text)


# LOAD MEMORY

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = load_vector_store()


# CHAT MEMORY

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# CHAT INPUT

user_input = st.chat_input("Ask about your prescription...")

if user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

   
    # RAG CONTEXT
    
    if st.session_state.vectorstore:
        docs = st.session_state.vectorstore.similarity_search(user_input, k=3)
        context = "\n".join([d.page_content for d in docs])
    else:
        context = text

    
    # ROUTING LOGIC
    
    if "diet" in user_input.lower() or "food" in user_input.lower():

        response = generate_diet_plan(context, user_input)

    elif "medicine" in user_input.lower() or "json" in user_input.lower():

        response = extract_medicines_json(context)

    else:

        prompt = f"""
You are a medical assistant AI.

Use ONLY the context below.

Context:
{context}

Question:
{user_input}
"""
        response = ask_llm(prompt)

   
    # OUTPUT
    
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.write(response)