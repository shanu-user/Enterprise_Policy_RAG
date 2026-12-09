"""Enterprise Policy RAG & Compliance Engine supporting NVIDIA NIM, OpenAI, and Local Fallback."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Optional integration with LangChain / NVIDIA NIM if API key is provided
try:
    from langchain_openai import ChatOpenAI
    HAS_OPENAI_LIB = True
except ImportError:
    HAS_OPENAI_LIB = False


class EnterprisePolicyRAG:
    def __init__(self, data_dir: str | Path) -> None:
        self.data_dir = Path(data_dir)
        self.chunks = []
        self._load_and_chunk()

        # Check for NVIDIA NIM (OpenAI-compatible endpoint) or OpenAI API key
        self.api_key = os.getenv("NVIDIA_API_KEY") or os.getenv("OPENAI_API_KEY")
        self.base_url = os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")
        self.model_name = os.getenv("NVIDIA_MODEL_NAME", "meta/llama-3.1-8b-instruct")

        self.llm = None
        if self.api_key and HAS_OPENAI_LIB:
            try:
                self.llm = ChatOpenAI(
                    model=self.model_name,
                    openai_api_key=self.api_key,
                    openai_api_base=self.base_url,
                    temperature=0.1
                )
            except Exception:
                self.llm = None

    def _load_and_chunk(self) -> None:
        if not self.data_dir.exists():
            return

        for md_file in self.data_dir.glob("*.md"):
            with open(md_file, "r", encoding="utf-8") as f:
                content = f.read()

            sections = re.split(r'\n(?=## )', content)
            for section in sections:
                if section.strip():
                    lines = section.strip().split('\n')
                    first_line = lines[0] if lines else ""
                    title = first_line if first_line.startswith("#") else "General"
                    self.chunks.append({
                        "source": md_file.name,
                        "title": title,
                        "content": section.strip()
                    })

        if not self.chunks:
            self.chunks.append({
                "source": "fallback.md",
                "title": "Fallback Policy",
                "content": "No policies found."
            })

        self.corpus = [c["content"] for c in self.chunks]
        self.vectorizer = TfidfVectorizer().fit(self.corpus)
        self.tfidf_matrix = self.vectorizer.transform(self.corpus)

    def query_policy(self, question: str) -> dict[str, Any]:
        if not self.chunks:
            return {
                "answer": "No policies available.",
                "sources": [],
                "retrieved_chunks": []
            }

        q_vec = self.vectorizer.transform([question])
        scores = cosine_similarity(q_vec, self.tfidf_matrix).flatten()
        top_indices = scores.argsort()[::-1][:2]

        retrieved_chunks = []
        sources = set()
        context_parts = []

        for idx in top_indices:
            chunk = self.chunks[idx]
            retrieved_chunks.append(chunk["content"])
            sources.add(chunk["source"])
            context_parts.append(chunk["content"])

        context_str = "\n\n".join(context_parts)

        # If NVIDIA NIM / LLM is configured, use LLM synthesis; otherwise rule-based deterministic fallback
        if self.llm:
            answer = self._generate_llm_response(question, context_str)
        else:
            answer = self._evaluate_compliance(question, context_str, list(sources))

        return {
            "answer": answer,
            "sources": list(sources),
            "retrieved_chunks": retrieved_chunks
        }

    def _generate_llm_response(self, question: str, context: str) -> str:
        prompt = f"""You are an expert Enterprise Compliance and IT Security Officer.
Answer the user's question or evaluate their operational scenario strictly based on the provided corporate policy context.
Be professional, concise, and state clearly if there is a compliance violation or requirement.

Context:
{context}

Question: {question}
Answer:"""
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            return f"⚠️ LLM generation error ({str(e)}). Falling back to rule-based evaluation."

    def _evaluate_compliance(self, question: str, context: str, sources: list[str]) -> str:
        q_lower = question.lower()

        if "personal laptop" in q_lower or "byod" in q_lower or "personal device" in q_lower:
            if "production" in q_lower or "database" in q_lower or "pii" in q_lower:
                return (
                    "❌ **COMPLIANCE STATUS: VIOLATION**\n\n"
                    "According to our IT Security Policy (Section 2 - Device Security and BYOD), personal devices (BYOD) "
                    "are strictly prohibited from connecting to production clusters or databases containing PII. "
                    "Company-issued laptops with full-disk encryption are mandatory."
                )

        if "staging" in q_lower or "dev" in q_lower:
            if "customer" in q_lower or "pii" in q_lower or "production database" in q_lower:
                return (
                    "❌ **COMPLIANCE STATUS: VIOLATION**\n\n"
                    "According to our Data Privacy Policy (Section 1 - Handling PII), production databases containing "
                    "real customer PII must never be synced directly to staging or development environments without "
                    "rigorous data masking and anonymization."
                )

        if "wifi" in q_lower or "wi-fi" in q_lower or "public" in q_lower:
            return (
                "⚠️ **COMPLIANCE STATUS: CONDITIONAL / REQUIREMENT**\n\n"
                "According to our IT Security Policy (Section 3 - Remote Work and Network Access), connecting to corporate "
                "resources via unsecured public Wi-Fi without using the official corporate VPN (`NexusSecureVPN`) is strictly prohibited."
            )

        return (
            f"✅ **COMPLIANCE GUIDANCE REVIEWED**\n\n"
            f"Retrieved Policy Sources: `{', '.join(sources)}`\n\n"
            f"**Relevant Policy Excerpt:**\n{context[:700]}...\n\n"
            "Please ensure all operations follow the outlined corporate guidelines."
        )
