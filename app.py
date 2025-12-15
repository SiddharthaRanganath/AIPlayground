import streamlit as st
import utils
import json

st.set_page_config(page_title="Gemini Question Generator", page_icon="🧠", layout="wide")

# Custom CSS for better aesthetics
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
    }
    .question-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .answer-section {
        background-color: #e8f5e9;
        padding: 15px;
        border-radius: 5px;
        margin-top: 10px;
        display: none; /* Hidden by default */
    }
</style>
""", unsafe_allow_html=True)

st.title("🧠 AI Question Generator")
st.caption("Powered by Google Gemini 2.5 Flash")

# Sidebar for Configuration
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter Gemini API Key", type="password", help="Get your key from aistudio.google.com")
    
    st.divider()
    st.info("This app uses Gemini 2.5 Flash to generate high-quality questions for study and practice.")

# Main Content
if not api_key:
    st.warning("Please enter your Gemini API Key in the sidebar to proceed.")
    st.stop()

col1, col2 = st.columns([1, 1])

with col1:
    topic = st.text_input("Topic", placeholder="e.g., Photosynthesis, World War II, Python Lists")
    question_type = st.selectbox("Question Type", ["Multiple Choice (MCQ)", "True/False", "Short Answer", "Essay"])

with col2:
    difficulty = st.select_slider("Difficulty Level", options=["Easy", "Medium", "Hard"])
    count = st.slider("Number of Questions", min_value=1, max_value=10, value=5)

if st.button("Generate Questions", type="primary"):
    if not topic:
        st.error("Please enter a topic.")
    else:
        with st.spinner(f"Generating {count} {difficulty} questions on '{topic}'..."):
            prompt = utils.generate_questions_prompt(topic, question_type, difficulty, count)
            response_text = utils.get_gemini_response(api_key, prompt)
            
            if response_text.startswith("Error:"):
                st.error(response_text)
            else:
                # Display Results
                st.success("Questions Generated Successfully!")
                
                if question_type in ["Multiple Choice (MCQ)", "True/False"]:
                    data = utils.parse_json_response(response_text)
                    if data:
                        for i, q in enumerate(data):
                            with st.expander(f"Question {i+1}: {q['question']}"):
                                if question_type == "Multiple Choice (MCQ)":
                                    st.write("**Options:**")
                                    for opt in q['options']:
                                        st.write(f"- {opt}")
                                    st.info(f"**Correct Answer:** {q['answer']}")
                                    st.write(f"*Explanation: {q.get('explanation', '')}*")
                                elif question_type == "True/False":
                                    st.info(f"**Answer:** {q['answer']}")
                                    st.write(f"*Explanation: {q.get('explanation', '')}*")
                    else:
                        st.error("Failed to parse the response. Raw output:")
                        st.text(response_text)
                else:
                    st.markdown(response_text)

