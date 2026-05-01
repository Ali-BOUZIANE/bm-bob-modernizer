import streamlit as st
import requests
import json

# Page Config
st.set_page_config(page_title="IBM Bob Assistant", page_icon="🤖", layout="wide")

st.markdown("""
    <style>
    .main {
        background-color: #f4f4f4;
    }
    .stButton>button {
        background-color: #0f62fe; /* IBM Blue */
        color: white;
        border-radius: 0px;
    }
    .stTextArea>div>div>textarea {
        background-color: #ffffff;
        font-family: 'Courier New', Courier, monospace;
    }
    h1, h2, h3 {
        color: #161616;
        font-family: 'IBM Plex Sans', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# Title & Description
st.title("🤖 IBM Bob: Code Modernizer & Security Guard")
st.markdown("### Accelerate your software development with trusted AI.")

# Sidebar for Status
st.sidebar.header("System Status")
try:
    status_check = requests.get("http://localhost:8000/status")
    if status_check.status_code == 200:
        st.sidebar.success("✅ Bob API is Online")
    else:
        st.sidebar.error("⚠️ Bob API is Offline")
except:
    st.sidebar.error("❌ Cannot connect to API. Run 'uvicorn main:app' first.")

# Main Layout
code_input = st.text_area("Paste your Python code here:", height=250, placeholder="def login(u, p):\n    print('password is ' + p)")

if st.button("🚀 Analyze with Bob"):
    if code_input:
        with st.spinner("Bob is thinking..."):
            try:
                # Call our FastAPI backend
                response = requests.post(
                    "http://localhost:8000/analyze",
                    json={"code_snippet": code_input}
                )
                data = response.json()

                # Display Results in Columns
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.subheader("🛡️ Security Report")
                    for issue in data['security_report']:
                        if "✅" in issue:
                            st.success(issue)
                        else:
                            st.warning(issue)

                with col2:
                    st.subheader("💡 Modernization")
                    for tip in data['modernization_suggestions']:
                        if "✅" in tip:
                            st.success(tip)
                        else:
                            st.info(tip)

                with col3:
                    st.subheader("📝 Generated Docstring")
                    st.code(data['generated_docstring'], language='python')

            except Exception as e:
                st.error(f"Error: Could not connect to the analysis engine. {e}")
    else:
        st.error("Please paste some code first!")

st.divider()
st.subheader("🛠️ Agentic Fix")
if st.button("🪄 Fix all issues with Bob"):
    with st.spinner("Bob is refactoring your code..."):
        try:
            fix_response = requests.post(
                "http://localhost:8000/fix",
                json={"code_snippet": code_input}
            )
            fixed_code = fix_response.json()['fixed_code']
            
            st.success("Bob has refactored your code to be secure and modern!")
            st.code(fixed_code, language='python')
            st.download_button("Download Fixed Code", fixed_code, file_name="fixed_main.py")
        except:
            st.error("The Fixer agent is currently offline.")

st.divider()
st.subheader("🧪 Auto-Test Generator")
st.markdown("Generate a comprehensive pytest test suite for your modernized code")

if st.button("🧪 Generate Test Suite"):
    if code_input:
        with st.spinner("Bob is generating tests..."):
            try:
                test_response = requests.post(
                    "http://localhost:8000/generate-tests",
                    json={"code_snippet": code_input}
                )
                test_code = test_response.json()['test_code']
                
                st.success("✅ Test suite generated successfully!")
                
                # Display the generated test code
                with st.expander("📋 View Generated Test Suite", expanded=True):
                    st.code(test_code, language='python')
                
                # Download button for the test file
                st.download_button(
                    label="📥 Download Test Suite",
                    data=test_code,
                    file_name="test_generated.py",
                    mime="text/x-python",
                    help="Download the generated pytest test file"
                )
                
                # Show test execution instructions
                st.info("""
                **How to run the tests:**
                1. Save the downloaded file as `test_generated.py`
                2. Install pytest: `pip install pytest pytest-cov`
                3. Run tests: `pytest test_generated.py -v`
                4. Run with coverage: `pytest test_generated.py --cov=. --cov-report=html`
                """)
                
            except Exception as e:
                st.error(f"Error: Could not generate tests. {e}")
    else:
        st.error("Please paste some code first!")

st.caption("Hackathon Build: IBM Dev Day - Bob Edition")