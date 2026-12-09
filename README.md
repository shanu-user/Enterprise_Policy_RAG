# Enterprise Policy RAG & Compliance Agent

An enterprise-grade Retrieval-Augmented Generation (RAG) and conversational compliance assistant designed to evaluate operational scenarios against corporate IT security, remote work, data privacy, and vendor compliance policies.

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
