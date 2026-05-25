import streamlit as st
import os
import sys

# 1. Path Fix: Ensure app can find engine and nodes
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from engine import lexa_app

# --- UI CONFIGURATION ---
st.set_page_config(page_title="Lexa: Digital Arbitrator", page_icon="⚖️", layout="wide")

st.title("⚖️ Lexa: The Digital Arbitrator")
st.subheader("Autonomous Compliance & Claims Verification")
st.markdown("---")

# --- SIDEBAR: CASE INFO ---
with st.sidebar:
    st.header("📋 Case Status")
    st.info("Lexa is currently using the 'Standard Electronics Policy' for verification.")
    if st.button("Reset Session"):
        st.rerun()

# --- MAIN INTERFACE ---
col1, col2 = st.columns([1, 1])

with col1:
    st.write("### 🎤 Step 1: Tell Your Story")
    user_story = st.text_area(
        "Describe what happened...", 
        placeholder="e.g., My Sony headphones were stolen from my office desk in Mumbai yesterday. They cost 25,000 rupees.",
        height=200
    )
    
    start_btn = st.button("🚀 Launch Lexa Audit")

with col2:
    st.write("### 🏁 Step 2: Lexa's Verdict")
    
    if start_btn and user_story:
        inputs = {"user_input": user_story}
        
        # This creates the "Thinking" animation
        with st.status("Lexa is deliberating...", expanded=True) as status:
            # We stream the LangGraph outputs
            for output in lexa_app.stream(inputs):
                for node_name, data in output.items():
                    st.write(f"✅ Department **{node_name.upper()}** has finished.")
                    
                    if node_name == "interviewer":
                        status.update(label="Intake complete. Consulting Policy Database...")
                    if node_name == "auditor":
                        status.update(label="Arbitration Complete!", state="complete")
                        
                        # Display the final report in the main column
                        st.session_state.final_report = data["verdict"]

        st.success("Analysis Finished!")
        st.markdown(st.session_state.get("final_report", "No report generated yet."))

        # ... inside the 'if start_btn' block ...
        st.success("Analysis Finished!")
        
        # Create Tabs for a professional look
        tab1, tab2 = st.tabs(["📝 Final Verdict", "📚 Policy Citations"])
        
        with tab1:
            st.markdown(st.session_state.final_report["verdict"])
            
        with tab2:
            st.write("Lexa found these relevant sections in your policy:")
            for source in st.session_state.final_report["sources"]:
                st.caption(source)
                st.divider()
    
    elif not user_story and start_btn:
        st.warning("Please enter your story first.")

