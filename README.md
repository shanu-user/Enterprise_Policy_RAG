# Enterprise Policy RAG & Compliance Agent

An enterprise-grade Retrieval-Augmented Generation (RAG) and workflow automation assistant designed to evaluate operational scenarios against corporate IT security, remote work, data privacy, and vendor compliance policies.

## Features
- **Multi-Source Policy Ingestion:** Parses and chunks structured markdown policy documents (IT security, remote work, GDPR/compliance, procurement).
- **Semantic Vector Retrieval:** Uses ChromaDB / sentence-transformers for precise clause matching.
- **Audited Compliance Decision Engine:** Evaluates employee/contractor operational requests against policy rules, returning structured decisions with exact document citations.
- **Streamlit Interactive Dashboard:** Clean UI for querying policies and running compliance checks.

## Project Structure
- `data/` — Corporate policy documents (IT Security, Remote Work, Data Privacy, Vendor Compliance)
- `src/` — Core RAG pipeline, embedding engine, and Streamlit app
- `tests/` — Automated test suite for retrieval and compliance evaluation
