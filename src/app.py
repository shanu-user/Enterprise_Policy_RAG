"""Interactive conversational chat interface for the Enterprise Policy RAG & Compliance Agent."""

import streamlit as st
from pathlib import Path
import sys

# Add src to path
sys.path.append(str(Path(__file__).parent))
from rag_engine import EnterprisePolicyRAG

st.set_page_config(
    page_title="Enterprise Policy RAG & Compliance Chatbot",
    page_icon="💬",
    layout="centered"
)

@st.cache_resource
def load_rag_engine():
    data_dir = Path(__file__).parent.parent / "data"
    return EnterprisePolicyRAG(data_dir=data_dir)

def main():
    st.title("💬 Enterprise Policy & Compliance Assistant")
    st.markdown(
        "Welcome! I am your AI compliance partner. Ask me any question or describe an operational scenario "
        "(e.g., about remote work, BYOD, data privacy, or security protocols), and I'll consult our corporate "
        "policy guidelines to give you an audited recommendation."
    )

    rag = load_rag_engine()

    # Initialize chat history in session state if not present
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! How can I help you navigate our company policies or check a compliance scenario today?"
            }
        ]

    # Quick suggestion buttons
    st.markdown("**💡 Quick Scenarios to Try:**")
    col1, col2 = st.columns(2)

    suggestion = None
    with col1:
        if st.button("Accessing production with personal laptop?"):
            suggestion = "Can I access the production database using my personal laptop?"
        if st.button("Syncing customer PII to staging?"):
            suggestion = "Can we sync raw production customer data to the staging environment?"
    with col2:
        if st.button("Using public Wi-Fi without VPN?"):
            suggestion = "What are the rules for connecting via public Wi-Fi?"
        if st.button("Sharing passwords or credentials?"):
            suggestion = "What is the policy on sharing passwords?"

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Accept user input (either typed or from quick suggestion buttons)
    prompt = st.chat_input("Ask a policy question or describe a scenario...")
    if suggestion:
        prompt = suggestion

    if prompt:
        # Append user message to state and display
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate assistant response using RAG engine
        with st.chat_message("assistant"):
            with st.spinner("Consulting enterprise policies and evaluating compliance..."):
                result = rag.query_policy(prompt)

                response_text = result["answer"]
                if result.get("sources"):
                    response_text += f"\n\n*📚 Source Policies: {', '.join(result['sources'])}*"

                st.markdown(response_text)

                # Append assistant response to state
                st.session_state.messages.append({"role": "assistant", "content": response_text})

if __name__ == "__main__":
    main()
