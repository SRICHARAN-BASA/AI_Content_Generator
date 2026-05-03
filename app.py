import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Streamlit page configuration
st.set_page_config(
    page_title="AI Content Generator",
    page_icon="✍️",
    layout="wide"
)

# App Title
st.title("✍️ AI Content Generator")

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar Settings
with st.sidebar:

    st.header("Content Settings")

    content_type = st.selectbox(
        "Select Content Type",
        [
            "Blog Post",
            "LinkedIn Post",
            "Twitter/X Thread"
        ]
    )

    tone = st.selectbox(
        "Select Tone",
        [
            "Formal",
            "Casual",
            "Technical",
            "Creative"
        ]
    )

    word_limit = st.slider(
        "Select Word Limit",
        min_value=100,
        max_value=1500,
        value=300,
        step=100
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Display Previous Messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
prompt = st.chat_input(
    "Enter your content topic..."
)

if prompt:

    # Store User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display User Message
    with st.chat_message("user"):
        st.markdown(prompt)

    # System Prompt
    system_prompt = f"""
    You are an expert AI Content Generator.

    Generate high-quality content based on user input.

    Content Type: {content_type}

    Tone: {tone}

    Word Limit: {word_limit}

    Create engaging, professional, and meaningful content.
    """

    # Generate AI Response
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            }
        ] + st.session_state.messages,
        temperature=0.8,
        max_tokens=2048
    )

    reply = response.choices[0].message.content

    # Store Assistant Response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": reply
        }
    )

    # Display Assistant Response
    with st.chat_message("assistant"):
        st.markdown(reply)