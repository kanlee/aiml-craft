import streamlit as st
import sys
import os

# Add parent directory to path to import shared models
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client import APIClient
from pages import practice, manage_problems, progress

st.set_page_config(
    page_title="Interview Practice App",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    st.title("🧠 Interview Practice Application")
    st.markdown("Practice LeetCode, ML, and System Design problems")
    
    # Initialize API client
    if 'api_client' not in st.session_state:
        st.session_state.api_client = APIClient()
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["Practice Problems", "Manage Problems", "Progress Tracking"]
    )
    
    # Check if backend is running
    try:
        response = st.session_state.api_client.get_problems()
        backend_status = "✅ Connected"
    except Exception as e:
        backend_status = "❌ Backend not running"
        st.error(f"Cannot connect to backend: {str(e)}")
        st.info("Please start the backend server with: `cd backend && python main.py`")
    
    st.sidebar.markdown(f"**Backend Status:** {backend_status}")
    
    # Route to selected page
    if page == "Practice Problems":
        practice.show()
    elif page == "Manage Problems":
        manage_problems.show()
    elif page == "Progress Tracking":
        progress.show()

if __name__ == "__main__":
    main()