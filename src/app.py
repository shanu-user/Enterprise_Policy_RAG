"""Streamlit interactive application for Enterprise Policy RAG & Compliance Agent."""

import streamlit as st
from pathlib import Path
from rag_engine import EnterprisePolicyRAG

st.set_page_config(
    page_title="Enterprise Policy RAG & Compliance Agent",
    page_icon="🛡️",
    layout="wide"
)

@st.cache_resource
def load_rag_engine():
    data_dir = Path(__file__).parent.parent / "data"
    return EnterprisePolicyRAG(data_dir=data_dir)

def main():
    st.title("🛡️ Enterprise Policy RAG & Compliance Assistant")
    st.markdown(
        "Automated compliance evaluation and policy navigation engine powered by "
        "Retrieval-Augmented Generation (RAG) over corporate IT security, remote work, "
        "and data privacy policies."
    )

    rag = load_rag_engine()

    # Sidebar
    st.sidebar.header("📋 Knowledge Base Status")
    st.sidebar.success("Policies Loaded: 3 documents")
    st.sidebar.info("Files: it_security_policy.md, remote_work_policy.md, data_privacy_policy.md")

    # Sample Quick Prompts
    st.sidebar.header("⚡ Quick Scenarios")
    sample_queries = [
        "Can I access the production database using my personal laptop?",
        "Can we sync raw production customer data to the staging environment?",
        "What are the rules for using public Wi-Fi?",
        "What is the policy on sharing passwords?"
    ]

    selected_query = st.sidebar.selectbox("Select a test scenario:", [""] + sample_queries)

    query_input = st.text_area(
        "Enter your operational scenario or policy question:",
        value=selected_query if selected_query else "",
        height=100
    )

    if st.button("Evaluate Compliance & Search Policies", type="primary"):
        if not query_input.strip():
            st.warning("Please enter a question or select a scenario.")
            return

        with st.spinner("Searching policy vector store and running compliance evaluation..."):
            result = rag.query_policy(query_input)

        st.markdown("### 📊 Evaluation Result")
        st.markdown(result["answer"])

        st.markdown("---")
        st.markdown("### 🔍 Retrieved Policy Sources & Chunks")
        st.info(f"Sources cited: {', '.join(result['sources'])}")

        for i, chunk in enumerate(result.get("retrieved_chunks", [])):
            with st.expander(f"Retrieved Chunk {i+1}"):
                st.write(chunk)

if __name__ == "__main__":
    main()
