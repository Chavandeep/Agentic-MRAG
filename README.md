# 🧠 Multimodal Agentic RAG (MRAG)

A hybrid multimodal Retrieval-Augmented Generation system that can reason across text, tables, layouts, and visual document context using Vision-Language Models and agentic workflows.

Built as a Final Year BE Project focused on improving document understanding and reducing hallucinations in traditional RAG pipelines.

---

## Result

<img width="1600" height="1035" alt="UI 1" src="https://github.com/user-attachments/assets/8d24c818-c61f-4945-a805-82d5ef92a8bd" />

---

## What it does

Traditional RAG systems mostly treat documents as plain text.

This system processes documents multimodally — meaning it can reason using:

- 📄 Text
- 📊 Tables
- 🖼️ Visual layouts
- 📐 Document structure
- 📑 Page-level context

The pipeline retrieves relevant document chunks, performs agentic reasoning, verifies responses, and generates grounded answers with evaluation metrics.

---

## How it works

1. Upload a PDF document
2. The system extracts:
   - text chunks
   - page images
   - visual summaries
3. Embeddings are generated and stored in Qdrant
4. LangGraph agents execute:
   - Retrieve
   - Plan
   - Reason
   - Verify
   - Refine
5. Final grounded response is returned with evaluation metrics

---

## Architecture

PDF Documents
      ↓
Document Parsing
      ↓
Chunking + Visual Summaries
      ↓
Embedding Generation
      ↓
Qdrant Vector Database
      ↓
Multimodal Retrieval
      ↓
LangGraph Agent Pipeline
(Retrieve → Plan → Reason → Verify → Refine)
      ↓
Final Response + Evaluation

## Features

### 🧠 Agentic Multimodal RAG Pipeline
Built using LangGraph with a multi-stage reasoning workflow:

- Retrieve
- Plan
- Reason
- Verify
- Refine

This enables more grounded and context-aware responses compared to traditional single-step RAG systems.

---

### 📄 Multimodal Document Understanding

The system can reason across:

- Text
- Tables
- Layout structures
- Visual document context
- Page-level relationships

instead of treating documents as plain text only.

---

### 🔍 Hybrid Retrieval System

Uses:

- Semantic embeddings
- Visual summaries
- Page-level chunking
- Qdrant vector search

to retrieve highly relevant multimodal context.

---

### ✅ Verification & Hallucination Reduction

Includes a verification stage that evaluates:

- factual consistency
- grounding quality
- evidence alignment
- hallucination probability

before generating the final answer.

---

### 📊 Evaluation Metrics

Integrated evaluation pipeline for:

- Faithfulness
- Relevance
- Completeness
- Coherence
- Multimodal Alignment
- Hallucination Detection

---

### 🎨 Interactive Streamlit UI

Custom-built frontend featuring:

- Real-time querying
- Retrieval visualization
- Agent workflow visualization
- Evaluation score display
- Document management dashboard

---

### 🌐 Colab + ngrok Deployment

Backend can be deployed directly from Google Colab using ngrok tunneling for quick experimentation and live demos.
