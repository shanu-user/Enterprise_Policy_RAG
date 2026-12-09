# Enterprise Policy RAG & Compliance Agent

An enterprise-grade Retrieval-Augmented Generation (RAG) and conversational compliance assistant designed to evaluate operational scenarios against corporate IT security, remote work, data privacy, and vendor compliance policies.

## 🚀 NVIDIA NIM LLM Integration
This project supports high-performance LLM generation via **NVIDIA NIM** (using OpenAI-compatible endpoints with models like `meta/llama-3.1-8b-instruct`). 

To use NVIDIA NIM:
1. Copy `.env.example` to `.env`
2. Set your `NVIDIA_API_KEY`:
   ```bash
   NVIDIA_API_KEY=your_key_here
   NVIDIA_BASE_URL=https://integrate.api.nvidia.com/v1
   NVIDIA_MODEL_NAME=meta/llama-3.1-8b-instruct
   ```

---

## 🌐 Deploying & Showcasing on GitHub

Because GitHub Pages only hosts **static HTML/CSS/JS websites** (and Streamlit requires a live Python backend server), here is the standard industry strategy used by AI engineers to showcase Python Streamlit / RAG apps on GitHub and portfolios:

### 1. Showcase via Interactive Video Demo & GIF (Best for GitHub README & Portfolio)
* Record a short 30-second screen recording (using OBS or Loom) of you testing the conversational chat bot, asking questions, and getting compliance verdicts.
* Embed the GIF directly at the top of your `README.md`:
  ```markdown
  ![Demo GIF](docs/demo.gif)
  ```
  Recruiters and hiring managers visiting your GitHub profile will instantly see the working AI agent in action without needing to run any code.

### 2. Free Live Hosting (Streamlit Community Cloud)
* Push this repository to your public GitHub profile (`Enterprise-Policy-RAG-Compliance-Agent`).
* Go to [share.streamlit.io](https://share.streamlit.io), connect your GitHub account, and select your repository and `src/app.py` as the main file.
* Streamlit Cloud will deploy your app for **free** and give you a live public URL (e.g., `https://enterprise-policy-rag.streamlit.app`) that you can permanently put on your **Resume**, **LinkedIn**, and **GitHub profile bio**.

---

## 💬 What to Expect & How It Helps

When you launch the interactive chat interface, you are stepping into a dialogue with an **AI Governance & Compliance Partner**. Instead of digging through dense 50-page PDF handbooks, you can talk to the assistant naturally just like a colleague in HR or IT Security.

### What it helps you with:
1. **Instant Policy Navigation:** Ask natural language questions about company rules and get direct answers backed by exact policy clauses.
2. **Automated Compliance Auditing:** Describe a real-world scenario (e.g., *"Can our offshore contractor store client data on their local machine?"*), and the agent evaluates whether it complies or violates internal policies.
3. **Traceable Citations:** Every response references the exact policy documents and sections (`it_security_policy.md`, `remote_work_policy.md`, `data_privacy_policy.md`) used to formulate the decision.

---

## ⚡ Starter Questions & Scenarios to Test

Try asking the chatbot these starter questions to see how it responds:

- *"Can I access the production database using my personal laptop?"*
  *(Expected: Flags a security violation regarding BYOD restrictions on production clusters.)*
- *"Can we sync raw production customer data to the staging environment?"*
  *(Expected: Flags a GDPR/Data Privacy violation regarding PII masking requirements.)*
- *"What are the rules for connecting to corporate servers using public Wi-Fi?"*
  *(Expected: Explains mandatory VPN requirements via `NexusSecureVPN`.)*
- *"What is the policy on password sharing?"*
  *(Expected: Outlines credential management and password manager requirements.)*

---

## 🚀 Quickstart

```bash
cd /home/sachin/AI_Personal_Project/Enterprise-Policy-RAG-Compliance-Agent
pip install -r requirements.txt
streamlit run src/app.py
```
