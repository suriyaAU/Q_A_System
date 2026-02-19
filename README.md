# 🤖 Intelligent Document Q&A System

A production-ready RAG (Retrieval Augmented Generation) system that enables intelligent question-answering over PDF documents using advanced OCR, computer vision, and large language models.

## 🌟 Features

### Core Capabilities
- **Multi-Modal Document Processing**: Extracts and processes both text and images from PDF documents
- **Advanced OCR Integration**: Tesseract OCR for text extraction from scanned documents and embedded images
- **Visual Language Model**: LLaVA integration for understanding diagrams, charts, and visual content
- **Semantic Search**: FAISS vector store with sentence transformers for accurate document retrieval
- **Real-time Q&A**: Interactive chat interface powered by LLMs (Ollama integration)

### Technical Highlights
- **Hybrid Processing Pipeline**: 
  - Per-page text and image extraction using PyMuPDF
  - Intelligent text quality detection with fallback to OCR
  - Separate processing for embedded images and scanned pages
- **Vector Database**: FAISS-based similarity search with efficient indexing
- **Microservices Architecture**: Dockerized backend and frontend services
- **Modern UI**: React-based responsive interface for seamless user experience

## 🛠️ Technology Stack

### Backend
- **Python 3.x** - Core application logic
- **FastAPI/Flask** - REST API framework
- **PyMuPDF (fitz)** - PDF parsing and manipulation
- **Tesseract OCR** - Optical character recognition
- **LLaVA** - Visual language model for image understanding
- **FAISS** - Vector similarity search
- **Sentence Transformers** - Text embedding generation
- **Ollama** - Local LLM inference

### Frontend
- **React.js** - Component-based UI framework
- **Vite** - Fast build tool and dev server
- **Modern CSS** - Responsive design

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

## 📋 System Architecture

The system follows a microservices architecture with three main layers:
- **Presentation Layer**: React-based web interface
- **Application Layer**: FastAPI backend with modular services (Document Loader, PDF Utils, OCR Service, LLM Service, RAG Service, Vector Store)
- **Data Layer**: FAISS Vector DB, Ollama LLM Engine, Tesseract OCR, LLaVA VLM

## 🚀 Key Functionalities

### 1. Document Processing
- Upload PDF documents through the web interface
- Automatic text extraction with quality assessment
- Image extraction and individual processing
- OCR fallback for low-quality text or scanned pages

### 2. Intelligent Retrieval
- Vector-based semantic search across document corpus
- Context-aware chunk retrieval
- Multi-modal search (text + visual content)

### 3. Question Answering
- Natural language question input
- Context-enriched responses using RAG
- Source attribution with page references
- Real-time streaming responses

### 4. Visual Understanding
- Diagram and chart interpretation
- Table extraction from images
- Workflow and architecture diagram analysis

## 📦 Installation

### Prerequisites
- Python 3.8+
- Docker & Docker Compose
- Tesseract OCR
- Ollama (for LLM inference)

### Setup
Defaulting to user installation because normal site-packages is not writeable

## 💼 Use Cases

- **Enterprise Document Management**: Search and query internal documentation
- **Research Assistance**: Extract insights from academic papers and reports
- **Technical Documentation**: Navigate complex technical manuals
- **Legal Document Analysis**: Query contracts and legal documents
- **Educational Tools**: Interactive learning from textbooks and study materials

## 🎯 Project Highlights for Recruiters

This project demonstrates proficiency in:
- **AI/ML Engineering**: RAG systems, vector databases, LLM integration
- **Computer Vision**: OCR, visual language models, image processing
- **Backend Development**: API design, microservices, data processing pipelines
- **Frontend Development**: Modern React applications, responsive UI
- **DevOps**: Docker containerization, service orchestration
- **System Design**: Scalable architecture, modular design patterns

## 📊 Performance Features

- Efficient document chunking and indexing
- Optimized vector similarity search
- Parallel processing for large documents
- Caching mechanisms for improved response times
- Resource-efficient Docker containers

## 🔒 Future Enhancements

- Multi-language support
- Cloud deployment (AWS/Azure/GCP)
- User authentication and document management
- Advanced analytics dashboard
- Batch processing capabilities
- API rate limiting and security hardening

## 👨‍💻 Developer

**Suriya** - [GitHub](https://github.com/suriyaAU)

---

*This project showcases end-to-end development of a production-grade AI application, from document processing to intelligent information retrieval.*
