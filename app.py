# pyrefly: ignore [missing-import]
import streamlit as st
import time
from chatbot_logic import FAQChatbot
import os
import base64

def get_base64_of_bin_file(bin_file):
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except Exception:
        return ""

# Page Configuration
st.set_page_config(
    page_title="Horizon TechX Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS for a dynamic professional look
st.markdown("""
<style>
    /* We inject the dynamic background image dynamically below using base64 */


    /* Improve general text visibility and set a premium font */
    .stMarkdown, h1, h2, h3, p, .stChatMessage p {
        color: #ffffff !important;
        text-shadow: 1px 1px 6px rgba(0, 0, 0, 0.9);
        font-family: 'Inter', 'Segoe UI', Roboto, sans-serif;
    }

    /* Center and elegantly style the header */
    h1 {
        text-align: center;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }
    .stMarkdown p:first-of-type {
        text-align: center;
        opacity: 0.9;
    }

    /* Give chat messages a cleaner, premium glassmorphism effect */
    [data-testid="stChatMessage"] {
        background: rgba(20, 20, 30, 0.85);
        border-radius: 20px;
        padding: 20px 25px;
        margin-bottom: 20px;
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
    }

    /* Make the chat input area float elegantly */
    .stChatFloatingInputContainer {
        padding-bottom: 30px;
        background: transparent !important;
    }
    
    /* Style the input box itself */
    [data-testid="stChatInput"] {
        background: rgba(25, 25, 35, 0.9) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 25px !important;
        backdrop-filter: blur(10px);
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.6);
    }

    .main .block-container {
        padding-top: 2rem;
        max-width: 800px; /* Constrain width for a cleaner reading experience */
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.title("🤖 Horizon TechX Assistant")
st.markdown("Welcome to Horizon TechX! I'm your AI assistant. Ask me anything about our services, pricing, or support.")

# Set dynamic background image
bg_img_path = "/Users/anshpandita/.gemini/antigravity/brain/ddd5c0d8-d43a-416f-8bd3-fe5850297599/inr_dollar_bg_1778869451677.png"
bg_img_base64 = get_base64_of_bin_file(bg_img_path)
if bg_img_base64:
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{bg_img_base64}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Initialize the Chatbot
def load_chatbot():
    # Make sure we load the JSON file relative to the app.py script
    current_dir = os.path.dirname(os.path.abspath(__file__))
    faq_path = os.path.join(current_dir, 'faq_data.json')
    return FAQChatbot(faq_path)

chatbot = load_chatbot()

# Initialize Chat History in Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I help you today?"}
    ]

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask a question..."):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display assistant response with a typing effect
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Get the actual response from our NLP logic
        response = chatbot.get_response(prompt)
        
        # Simulate thinking/typing delay for better UX
        full_response = ""
        for chunk in response.split():
            full_response += chunk + " "
            time.sleep(0.05)
            # Add a blinking cursor to simulate typing
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
        
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
