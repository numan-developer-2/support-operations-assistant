import os
import re
import pytest
from src.policy_store import load_policies
from src.retriever import Retriever
from src.orders import get_order_by_id, ORDER_ID_REGEX
from src.config import POLICIES_DIR, DATA_DIR

def test_policy_chunking():
    chunks = load_policies(POLICIES_DIR)
    assert len(chunks) > 0
    for chunk in chunks:
        assert re.match(r"^[A-Z]{3}-\d{2}$", chunk.id)
        assert chunk.content != ""
        assert chunk.title != ""

def test_retriever_top_1():
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    # Use a query that should match DEL-01 specifically
    res = retriever.retrieve("Shipping Zones and Rates", top_k=1)
    assert len(res) > 0
    assert res[0][0].id == "DEL-01"

def test_retriever_relevance():
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    # Testing multiple queries for baseline relevance
    test_cases = [
        ("return process", "RET-05"),
        ("guarantee period", "WAR-01"),
        ("working hours", "SUP-02"),
        ("Shipping Zones", "DEL-01")
    ]
    for query, expected_id in test_cases:
        res = retriever.retrieve(query, top_k=3)
        top_ids = [r[0].id for r in res]
        assert expected_id in top_ids, f"Expected {expected_id} in top-3 for '{query}'"

def test_qa_grounding():
    from src.policy_qa import PolicyQA
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    qa = PolicyQA(retriever)
    
    # Test Answerable
    res = qa.ask("What are your support hours on Saturday?")
    assert res.status == "answered"
    assert "10:00 - 16:00" in res.answer
    assert "SUP-02" in res.source_ids
    
    # Test Refusal (truly random query)
    res = qa.ask("How do I bake a cake?")
    assert res.status == "refused_threshold"
    assert "escalate" in res.answer.lower()

def test_order_lookup_all_25():
    import json
    with open(DATA_DIR / "orders.json", "r", encoding="utf-8") as f:
        orders = json.load(f)
    
    for order in orders:
        res = get_order_by_id(order["order_id"])
        assert res["status"] == "success"
        assert res["data"]["order_id"] == order["order_id"]

def test_order_lookup_invalid_id():
    res = get_order_by_id("INVALID")
    assert res["status"] == "invalid_id"

def test_order_lookup_not_found():
    res = get_order_by_id("ORD-9999")
    assert res["status"] == "not_found"

def test_no_secrets():
    # Scanning only text files tracked by git
    import subprocess
    # Regex from brief
    regexes = [r'AQ\.[0-9A-Za-z_-]{20,}', r'AIza[0-9A-Za-z_-]{20,}']
    
    # We'll use git grep to avoid the test file itself and common ignored dirs
    found = False
    for reg in regexes:
        try:
            # -I ignores binary files, -l lists only file names, -E extended regex
            result = subprocess.check_output(['git', 'grep', '-I', '-l', '-E', reg], stderr=subprocess.STDOUT).decode()
            if result.strip():
                # Filter out .env.example
                lines = [line for line in result.splitlines() if '.env.example' not in line]
                if lines:
                    print(f"Found potential secrets in: {lines}")
                    found = True
        except subprocess.CalledProcessError:
            pass # No matches found
    
    assert not found, "Secrets found in tracked files!"

def test_data_consistency():
    import json
    # 25 orders
    with open(DATA_DIR / "orders.json", "r", encoding="utf-8") as f:
        orders = json.load(f)
    assert len(orders) == 25
    
    # 4 policies
    policy_files = list(POLICIES_DIR.glob("*.md"))
    assert len(policy_files) == 4
