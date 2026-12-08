"""Unit tests for Enterprise Policy RAG engine."""

import pytest
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent / "src"))
from rag_engine import EnterprisePolicyRAG

@pytest.fixture
def rag_engine():
    data_dir = Path(__file__).parent.parent / "data"
    return EnterprisePolicyRAG(data_dir=data_dir)

def test_rag_initialization(rag_engine):
    assert rag_engine.chunks is not None
    assert len(rag_engine.chunks) > 0

def test_compliance_violation_byod(rag_engine):
    result = rag_engine.query_policy("Can I access the production database using my personal laptop?")
    assert "VIOLATION" in result["answer"]
    assert len(result["sources"]) > 0

def test_compliance_violation_staging_pii(rag_engine):
    result = rag_engine.query_policy("Can we sync raw production customer data to the staging environment?")
    assert "VIOLATION" in result["answer"]

def test_general_policy_query(rag_engine):
    result = rag_engine.query_policy("What are the rules for public Wi-Fi?")
    assert len(result["sources"]) > 0
    assert "NexusSecureVPN" in result["answer"] or len(result["retrieved_chunks"]) > 0
