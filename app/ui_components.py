import streamlit as st
from typing import Dict, Any, List


def apply_custom_css():
    """Apply custom CSS styling"""
    st.markdown("""
        <style>
        /* Main container */
        .main {
            padding: 2rem;
        }
        
        /* Header styling */
        .header-container {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            color: white;
        }
        
        .header-title {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        
        .header-subtitle {
            font-size: 1.1rem;
            opacity: 0.9;
        }
        
        /* Card styling */
        .info-card {
            background: #f8f9fa;
            padding: 1.5rem;
            border-radius: 8px;
            border-left: 4px solid #667eea;
            margin: 1rem 0;
        }
        
        .success-card {
            background: #d4edda;
            padding: 1.5rem;
            border-radius: 8px;
            border-left: 4px solid #28a745;
            margin: 1rem 0;
        }
        
        .warning-card {
            background: #fff3cd;
            padding: 1.5rem;
            border-radius: 8px;
            border-left: 4px solid #ffc107;
            margin: 1rem 0;
        }
        
        .error-card {
            background: #f8d7da;
            padding: 1.5rem;
            border-radius: 8px;
            border-left: 4px solid #dc3545;
            margin: 1rem 0;
        }
        
        /* Metric cards */
        .metric-card {
            background: white;
            padding: 1.5rem;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            text-align: center;
        }
        
        .metric-value {
            font-size: 2rem;
            font-weight: 700;
            color: #667eea;
        }
        
        .metric-label {
            font-size: 0.9rem;
            color: #6c757d;
            margin-top: 0.5rem;
        }
        
        /* Button styling */
        .stButton>button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 0.75rem 2rem;
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }
        
        /* Progress bar */
        .stProgress > div > div {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        /* Sidebar */
        .css-1d391kg {
            background: #f8f9fa;
        }
        
        /* Report container */
        .report-container {
            background: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            margin-top: 2rem;
        }
        
        /* Source card */
        .source-card {
            background: #f8f9fa;
            padding: 1rem;
            border-radius: 6px;
            margin: 0.5rem 0;
            border-left: 3px solid #667eea;
        }
        
        .source-title {
            font-weight: 600;
            color: #333;
            margin-bottom: 0.3rem;
        }
        
        .source-url {
            font-size: 0.85rem;
            color: #667eea;
            text-decoration: none;
        }
        </style>
    """, unsafe_allow_html=True)


def render_header():
    """Render application header"""
    st.markdown("""
        <div class="header-container">
            <div class="header-title">Autonomous Research Assistant</div>
            <div class="header-subtitle">Multi-agent AI system for comprehensive research and analysis</div>
        </div>
    """, unsafe_allow_html=True)


def render_info_card(title: str, content: str, card_type: str = "info"):
    """Render information card"""
    card_class = f"{card_type}-card"
    st.markdown(f"""
        <div class="{card_class}">
            <strong>{title}</strong><br/>
            {content}
        </div>
    """, unsafe_allow_html=True)


def render_metric_card(value: str, label: str):
    """Render metric card"""
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
    """, unsafe_allow_html=True)


def render_source_card(source: Dict[str, Any], index: int):
    """Render source reference card"""
    title = source.get('title', 'Unknown Source')
    url = source.get('url', '#')
    
    st.markdown(f"""
        <div class="source-card">
            <div class="source-title">{index}. {title}</div>
            <a href="{url}" target="_blank" class="source-url">{url}</a>
        </div>
    """, unsafe_allow_html=True)


def render_agent_status(agent_name: str, status: str):
    """Render agent status indicator"""
    status_colors = {
        "active": "#28a745",
        "completed": "#007bff",
        "waiting": "#ffc107",
        "error": "#dc3545"
    }
    
    color = status_colors.get(status, "#6c757d")
    
    st.markdown(f"""
        <div style="display: flex; align-items: center; margin: 0.5rem 0;">
            <div style="width: 12px; height: 12px; border-radius: 50%; 
                        background: {color}; margin-right: 0.75rem;"></div>
            <span style="font-weight: 500;">{agent_name}</span>
            <span style="margin-left: auto; color: {color}; 
                        font-size: 0.85rem; text-transform: uppercase;">{status}</span>
        </div>
    """, unsafe_allow_html=True)


def render_progress_section(current_step: int, total_steps: int, step_name: str):
    """Render progress section"""
    progress = current_step / total_steps
    
    st.markdown(f"""
        <div style="margin: 1.5rem 0;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="font-weight: 600;">Step {current_step} of {total_steps}</span>
                <span style="color: #667eea;">{step_name}</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.progress(progress)


def render_report_section(report: str):
    """Render research report"""
    st.markdown("""
        <div class="report-container">
    """, unsafe_allow_html=True)
    
    st.markdown(report)
    
    st.markdown("</div>", unsafe_allow_html=True)


def render_sidebar_info():
    """Render sidebar information"""
    with st.sidebar:
        st.markdown("### About")
        st.markdown("""
            This system uses multiple AI agents working together:
            
            **Planner Agent**  
            Creates research strategy
            
            **Search Agent**  
            Finds relevant sources
            
            **Reader Agent**  
            Processes documents
            
            **Fact Checker**  
            Verifies information
            
            **Report Writer**  
            Generates final report
        """)
        
        st.markdown("---")
        
        st.markdown("### Features")
        st.markdown("""
            - Multi-source search
            - RAG-based retrieval
            - Fact verification
            - Comprehensive reports
            - Citation tracking
        """)


def render_example_topics():
    """Render example research topics"""
    st.markdown("### 💡 Try These Example Topics")
    
    examples = [
        "Quantum Computing",
        "Climate Change Solutions",
        "Artificial Intelligence Ethics",
        "Gene Editing Technology",
        "Renewable Energy"
    ]
    
    cols = st.columns(5)
    for col, example in zip(cols, examples):
        with col:
            if st.button(example, key=f"example_{example}", use_container_width=True):
                return example
    
    return None


def render_statistics(stats: Dict[str, Any]):
    """Render system statistics"""
    st.markdown("### System Statistics")
    
    cols = st.columns(4)
    
    with cols[0]:
        render_metric_card(
            str(stats.get('documents_indexed', 0)),
            "Documents Indexed"
        )
    
    with cols[1]:
        render_metric_card(
            str(stats.get('sources_found', 0)),
            "Sources Found"
        )
    
    with cols[2]:
        render_metric_card(
            str(stats.get('facts_verified', 0)),
            "Facts Verified"
        )
    
    with cols[3]:
        render_metric_card(
            str(stats.get('reports_generated', 0)),
            "Reports Generated"
        )
