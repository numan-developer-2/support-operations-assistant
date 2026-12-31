import streamlit as st
import time
import pandas as pd
from config import ANSWER_MODE, TOP_K, THRESHOLD, POLICIES_DIR
from policy_store import load_policies
from retriever import Retriever
from policy_qa import PolicyQA
from orders import get_order_by_id

st.set_page_config(
    page_title="EcoHome Haven | Support Assistant",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better aesthetics
st.markdown("""
<style>
    .main {
        background-color: #f9fbf9;
    }
    .stAlert {
        border-radius: 10px;
    }
    .stButton>button {
        border-radius: 20px;
        background-color: #2e7d32;
        color: white;
    }
    .status-card {
        padding: 20px;
        border-radius: 10px;
        background-color: white;
        border: 1px solid #e0e0e0;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize backend
@st.cache_resource
def init_qa():
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    return PolicyQA(retriever), chunks

qa_system, all_chunks = init_qa()

# Header Area
col1, col2 = st.columns([1, 10])
with col1:
    st.image("https://img.icons8.com/color/96/natural-food.png", width=60)
with col2:
    st.title("EcoHome Haven Support Workspace")

st.markdown("---")

# Initialize session state for tracking
if 'search_history' not in st.session_state:
    st.session_state.search_history = []
if 'total_queries' not in st.session_state:
    st.session_state.total_queries = 0
if 'avg_response_time' not in st.session_state:
    st.session_state.avg_response_time = 0.0

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.info("💡 **Prototype Mode**\nInternal operations tool for testing policy grounding and order access.")
    st.divider()
    
    st.markdown("### 📊 Session Stats")
    s_col1, s_col2 = st.columns(2)
    with s_col1:
        st.metric("Queries", st.session_state.total_queries)
    with s_col2:
        st.metric("Avg Latency", f"{st.session_state.avg_response_time:.1f}ms")
    
    if st.session_state.search_history:
        st.divider()
        st.markdown("### 🕒 Recent Activity")
        for item in st.session_state.search_history[-5:][::-1]:
            st.caption(f"Q: {item['query'][:30]}...")

    st.divider()
    st.write(f"**Mode:** `{ANSWER_MODE.upper()}`")
    st.write(f"**Grounding Threshold:** `{THRESHOLD}`")
    st.write(f"**Knowledge Base:** `{len(all_chunks)} sections`")
    st.divider()
    st.markdown("### ⚠️ Notice")
    st.caption("This tool is read-only. No autonomous actions or PII modifications are permitted in this build.")

tab1, tab2, tab3 = st.tabs(["🔍 Policy Q&A", "📦 Order Lookup", "📚 Documentation"])

with tab1:
    st.subheader("Automated Policy Grounding")
    st.caption("Ask questions about delivery, returns, warranty, or customer support.")
    
    question = st.text_input("", placeholder="e.g., What is the return window for hygiene items?", label_visibility="collapsed")
    
    if question:
        with st.spinner("Analyzing knowledge base..."):
            result = qa_system.ask(question)
            
            # Update session state metrics
            st.session_state.total_queries += 1
            st.session_state.avg_response_time = (
                (st.session_state.avg_response_time * (st.session_state.total_queries - 1) + result.response_time_ms) 
                / st.session_state.total_queries
            )
            st.session_state.search_history.append({"query": question, "status": result.status})
            
            if result.status == "answered":
                st.markdown("### ✅ Verified Response")
                st.markdown(result.answer)
                
                with st.expander("📊 Retrieval Metadata"):
                    st.write(f"**Similarity Confidence:** `{result.scores[0]:.4f}`")
                    st.write(f"**Processing Time:** `{result.response_time_ms:.2f}ms`")
                    st.write(f"**Reference ID:** `{result.source_ids[0]}`")
            elif result.status == "refused_threshold":
                st.warning("### ⚠️ Knowledge Gap Detected")
                st.write(result.answer)
            else:
                st.error(f"**System Note:** {result.answer}")

with tab2:
    st.subheader("Secure Order Retrieval")
    st.caption("Enter a standard order ID (e.g., ORD-2001) to fetch real-time status.")
    
    order_id = st.text_input("", placeholder="ORD-XXXX", label_visibility="collapsed")
    
    if order_id:
        res = get_order_by_id(order_id)
        if res["status"] == "success":
            data = res["data"]
            
            st.markdown(f"### Order Overview: `{data['order_id']}`")
            
            # Status Badge Logic
            status_colors = {
                "delivered": "green", "shipped": "blue", "processing": "orange",
                "packed": "blue", "delayed": "red", "cancelled": "grey"
            }
            status_color = status_colors.get(data['status'].lower(), "blue")
            st.markdown(f"**Status:** :{status_color}[{data['status'].upper()}]")

            m_col1, m_col2, m_col3 = st.columns(3)
            with m_col1:
                st.metric("Order Total", f"{data['order_total']} {data['currency']}")
                st.write(f"📅 **Date:** {data['order_date']}")
            with m_col2:
                st.write(f"📍 **Zone:** {data['delivery_zone']}")
                st.write(f"🚚 **Carrier:** {data['carrier'] or 'TBD'}")
            with m_col3:
                st.write(f"🆔 **Customer:** {data['customer_ref']}")
                st.write(f"📦 **Tracking:** `{data['tracking_number'] or 'N/A'}`")
            
            st.markdown("#### Itemized List")
            st.table(pd.DataFrame(data['items']))
            
        elif res["status"] == "invalid_id":
            st.info(f"👉 {res['message']}")
        else:
            st.error(f"✖️ {res['message']}")

with tab3:
    st.subheader("Internal Policy References")
    for chunk in sorted(all_chunks, key=lambda x: x.id):
        with st.expander(f"[{chunk.id}] {chunk.title} - {chunk.section_title}"):
            st.markdown(chunk.content)
