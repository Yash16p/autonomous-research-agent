import streamlit as st
import requests
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.ui_components import (
    apply_custom_css,
    render_header,
    render_info_card,
    render_sidebar_info,
    render_example_topics,
    render_progress_section,
    render_report_section,
    render_agent_status,
    render_statistics
)
from config.settings import settings
import time


# Page configuration
st.set_page_config(
    page_title="Autonomous Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom styling
apply_custom_css()

# API endpoint
API_URL = f"http://localhost:{settings.backend_port}/api"


def check_backend_status():
    """Check if backend is running"""
    try:
        response = requests.get(f"http://localhost:{settings.backend_port}/health", timeout=2)
        return response.status_code == 200
    except:
        return False


def conduct_research(topic: str, mode: str = "quick"):
    """Call research API"""
    try:
        response = requests.post(
            f"{API_URL}/research",
            json={"topic": topic, "mode": mode},
            timeout=300
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"status": "error", "error": f"API error: {response.status_code}"}
    except Exception as e:
        return {"status": "error", "error": str(e)}


def get_system_status():
    """Get system status"""
    try:
        response = requests.get(f"{API_URL}/status", timeout=5)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None


def main():
    """Main application"""
    
    # Render header
    render_header()
    
    # Render sidebar
    render_sidebar_info()
    
    # Check backend status
    backend_online = check_backend_status()
    
    if not backend_online:
        render_info_card(
            "Backend Offline",
            "The backend server is not running. Please start it with: python backend/main.py",
            "warning"
        )
        st.stop()
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("## 🔍 Start Your Research")
        
        # Research input with better visibility
        st.markdown("### Enter Research Topic")
        topic = st.text_input(
            "What would you like to research?",
            placeholder="e.g., Quantum Computing, Climate Change, Artificial Intelligence...",
            help="Enter any topic you want to research",
            label_visibility="collapsed"
        )
        
        # Mode selection
        st.markdown("### Research Mode")
        mode = st.radio(
            "Select research depth",
            ["Quick Research", "Comprehensive Research"],
            horizontal=True,
            help="Quick: Fast summary (1-2 min) | Comprehensive: Full multi-agent analysis (5-10 min)",
            label_visibility="collapsed"
        )
        
        research_mode = "quick" if mode == "Quick Research" else "full"
        
        # Example topics - show before buttons
        st.markdown("---")
        example_topic = render_example_topics()
        if example_topic:
            st.session_state['selected_topic'] = example_topic
            st.rerun()
        
        # Use selected topic if available
        if 'selected_topic' in st.session_state and st.session_state['selected_topic']:
            topic = st.session_state['selected_topic']
            # Clear after use
            del st.session_state['selected_topic']
        
        st.markdown("---")
        
        # Research button
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
        
        with col_btn1:
            start_research = st.button("🚀 Start Research", type="primary", use_container_width=True)
        
        with col_btn2:
            clear_results = st.button("🗑️ Clear Results", use_container_width=True)
        
        if clear_results:
            if 'research_result' in st.session_state:
                del st.session_state['research_result']
            st.rerun()
    
    with col2:
        st.markdown("## System Status")
        
        # Get system status
        status = get_system_status()
        
        if status:
            st.markdown("### Active Agents")
            for agent in status.get('agents', []):
                render_agent_status(agent.title(), "active")
            
            st.markdown("---")
            
            st.metric("Documents Indexed", status.get('documents_indexed', 0))
            st.metric("System Status", status.get('status', 'unknown').title())
        else:
            render_info_card("Status", "Unable to fetch system status", "warning")
    
    # Conduct research
    if start_research:
        if not topic or topic.strip() == "":
            st.error("Please enter a research topic before starting.")
        else:
            with st.spinner(""):
                # Show progress
                if research_mode == "full":
                    progress_container = st.container()
                    with progress_container:
                        st.markdown("### Research Progress")
                        
                        steps = [
                            "Planning research strategy",
                            "Searching for sources",
                            "Reading and processing documents",
                            "Verifying facts",
                            "Generating report"
                        ]
                        
                        for i, step in enumerate(steps, 1):
                            render_progress_section(i, len(steps), step)
                            time.sleep(0.5)
                else:
                    st.info(f"Conducting quick research on: {topic}")
                
                # Call API
                result = conduct_research(topic, research_mode)
                
                # Store result
                st.session_state['research_result'] = result
                st.rerun()
    
    # Display results
    if 'research_result' in st.session_state:
        result = st.session_state['research_result']
        
        st.markdown("---")
        
        if result.get('status') == 'completed':
            render_info_card(
                "Research Completed",
                f"Successfully completed research on: {result.get('topic')}",
                "success"
            )
            
            # Display report
            report = result.get('report', '')
            if report:
                st.markdown("## Research Report")
                render_report_section(report)
                
                # Download button
                st.download_button(
                    label="Download Report",
                    data=report,
                    file_name=f"research_report_{result.get('topic', 'topic').replace(' ', '_')}.md",
                    mime="text/markdown"
                )
        
        elif result.get('status') == 'error':
            render_info_card(
                "Research Failed",
                f"Error: {result.get('error', 'Unknown error')}",
                "error"
            )
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style="text-align: center; color: #6c757d; padding: 2rem;">
            <p>Powered by CrewAI, LangChain, and ChromaDB</p>
            <p style="font-size: 0.85rem;">Multi-agent research system with RAG capabilities</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
