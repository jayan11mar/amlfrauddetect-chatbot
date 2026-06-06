import os
import streamlit as st
from knowledge_base import KnowledgeBase
from llm_client import OpenAIClient
from prompt_builder import PromptBuilder
from guardrails import apply_guardrails
from response_processor import ResponseProcessor

@st.cache_resource
def init_components():
    # Initialize Knowledge Base
    kb = KnowledgeBase()
    base_path = "/home/kasm-user/Documents/amlfrauddetection_chatbot/"
    kb.load_json_files(base_path)
    
    # Initialize LLM Client
    client = OpenAIClient()

    # Initialize Prompt Builder
    pb = PromptBuilder(base_path) # currently root has the jsons based on previous instructions
    
    # Initialize Response Processor
    rp = ResponseProcessor()
    return kb, client, pb, rp

def main():
    st.title("🛡️ AML & Fraud Detection Copilot")
    st.markdown("Analyze transactions, generate SARs, and screen sanctions with AI.")

    kb, client, pb, rp = init_components()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Sidebar for category selection
    category = st.sidebar.selectbox(
        "Select Intent Category",
        ["transaction_analysis", "sar_generation", "sanctions_screening", "general"]
    )
    
    temperature = st.sidebar.slider(
        "Model Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        help="Lower values are more deterministic, higher values are more creative."
    )

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("How can I assist with AML/Fraud detection today?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Phase 4: Apply Guardrails
        is_safe, sanitized_query, alert = apply_guardrails(prompt)
        
        if alert:
            st.warning(alert)

        if not is_safe:
            st.error("Processing halted due to safety policy violation.")
        else:
            with st.chat_message("assistant"):
                # Chain-of-Thought enhancement
                cot_query = f"{sanitized_query}\n\nLet's think step by step to ensure accuracy."
                
                # 1. Retrieve Context
                relevant_docs = kb.retrieve_relevant(cot_query)
                context = "\n".join([doc["search_text"] for doc in relevant_docs])
                
                # 2. Build Prompt
                system_prompt = pb.build_system_prompt(category, context)
                
                # 3. Generate Response with Streaming
                response_placeholder = st.empty()
                full_response = ""
                for chunk in client.stream_response(system_prompt, cot_query, temperature=temperature):
                    full_response += chunk
                    response_placeholder.markdown(full_response + "▌")
                
                # 4. Phase 5: Response Processing & Validation
                validated_data = rp.validate_response(category, full_response)
                
                if validated_data:
                    # Pretty-print the structured output
                    response_placeholder.empty()
                    st.success("✅ Analysis Validated")
                    
                    # Show Thought Process in an expander
                    if hasattr(validated_data, 'thought'):
                        with st.expander("View Reasoning Chain"):
                            st.info(validated_data.thought)
                    
                    # Show Final JSON Output
                    st.json(validated_data.model_dump())
                else:
                    st.warning("⚠️ Response received but failed structured validation. Displaying raw output.")
                    response_placeholder.markdown(full_response)
            
            st.session_state.messages.append({"role": "assistant", "content": full_response})

if __name__ == "__main__":
    main()
