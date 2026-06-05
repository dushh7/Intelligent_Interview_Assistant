# System Architecture - Intelligent Interview Assistant

## Overview
This project is an AI-powered Intelligent Interview Preparation System built using LLMs and RAG architecture. It follows a modular design where each component handles a specific responsibility.

---

## High-Level Architecture

User (Streamlit UI)
↓
Resume Upload Module (PDF Handler)
↓
Text Extraction Layer (pdfplumber / PyPDF2)
↓
Resume Processing Engine
↓
Skill Extraction + NLP Layer
↓
Vector Database (FAISS)
↓
RAG Engine (Context Retrieval)
↓
LLM (Llama3 / Mistral via Ollama)
↓
Interview Engine
↓
Question Generation
↓
Answer Evaluation
↓
Feedback System
↓
Scoring Engine
↓
Report Generation
↓
Streamlit Dashboard

---

## Core Modules

### 1. Streamlit UI Layer
- Handles user interaction
- Upload resume
- Shows interview results

### 2. Resume Processing Layer
- Extracts text from PDF
- Cleans and structures data

### 3. NLP + Skill Extraction
- Extracts skills, experience, and education
- Uses NLP techniques

### 4. RAG System
- Stores embeddings in FAISS
- Retrieves relevant context

### 5. LLM Engine
- Generates interview questions
- Evaluates answers
- Provides feedback

### 6. Interview Engine
- Controls mock interview workflow
- Manages question-answer sessions

### 7. Scoring System
- Calculates candidate score
- Generates performance report

---

## Data Flow

Resume Upload → Text Extraction → Skill Extraction → FAISS Storage → RAG Retrieval → LLM Processing → Question Generation → Mock Interview → Evaluation → Score Report

---

## Technologies Used

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3 / Mistral
- HuggingFace Embeddings
- FAISS
- pdfplumber
- PyPDF2