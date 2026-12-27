import streamlit as st
import time
import pandas as pd
from config import ANSWER_MODE, TOP_K, THRESHOLD, POLICIES_DIR
from policy_store import load_policies
from retriever import Retriever
from policy_qa import PolicyQA
from orders import get_order_by_id

st.set_page_config(page_title="EcoHome Haven Assistant", layout="wide")

# Initialize backend
@st.cache_resource
def init_qa():
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    return PolicyQA(retriever)

qa_system = init_qa()

st.title("EcoHome Haven Support Assistant")
st.warning("Fictional data prototype. For internal use by support agents only.")

sidebar = st.sidebar
sidebar.header("System Info")
sidebar.write(f"**Mode:** {ANSWER_MODE}")
sidebar.write(f"**Default Top-K:** {TOP_K}")
sidebar.write(f"**Threshold:** {THRESHOLD}")
sidebar.info("Note: No autonomous actions are taken. This tool is read-only.")

tab1, tab2 = st.tabs(["Policy Q&A", "Order Lookup"])

with tab1:
    st.header("Policy Question & Answer")
    question = st.text_input("Ask a policy question:", placeholder="e.g., What is your return window?")
    
    if question:
        with st.spinner("Retrieving..."):
            result = qa_system.ask(question)
            
            if result.status == "answered":
                st.success(f"**Answer:**\n\n{result.answer}")
                with st.expander("View Source Scores"):
                    st.write(f"Similarity Score: {result.scores[0]:.4f}")
            elif result.status == "refused_threshold":
                st.info(result.answer)
            else:
                st.error(result.answer)
            
            st.caption(f"Response time: {result.response_time_ms:.2f}ms")

with tab2:
    st.header("Order Information Lookup")
    order_id = st.text_input("Enter Order ID:", placeholder="ORD-2001")
    
    if order_id:
        res = get_order_by_id(order_id)
        if res["status"] == "success":
            data = res["data"]
            st.success(f"Order Found: {data['order_id']}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Status:** {data['status'].capitalize()}")
                st.write(f"**Date:** {data['order_date']}")
                st.write(f"**Customer Ref:** {data['customer_ref']}")
                st.write(f"**Total:** {data['order_total']} {data['currency']}")
            
            with col2:
                st.write(f"**Zone:** {data['delivery_zone']}")
                st.write(f"**Carrier:** {data['carrier'] or 'N/A'}")
                st.write(f"**Tracking:** {data['tracking_number'] or 'N/A'}")
                if data.get('delivered_date'):
                    st.write(f"**Delivered:** {data['delivered_date']}")
                else:
                    st.write(f"**Est. Delivery:** {data['estimated_delivery']}")
            
            st.subheader("Items")
            st.table(pd.DataFrame(data['items']))
            
        elif res["status"] == "invalid_id":
            st.warning(res["message"])
        else:
            st.error(res["message"])
