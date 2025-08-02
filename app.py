import streamlit as st
import time
from langchain_ollama.llms import OllamaLLM
from langchain.memory import ConversationBufferWindowMemory
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate

# Configuration
AVAILABLE_MODELS = {
    "DeepSeek R1": "deepseek-r1:1.5b",
    "Llama 3.2": "llama3.2"
}

PERSONALITY_PRESETS = {
    "Helpful Assistant": "You are a helpful, friendly AI assistant focused on providing accurate and useful information.",
    "Creative Writer": "You are a creative AI assistant specializing in writing, storytelling, and creative content generation.",
    "Technical Expert": "You are a technical AI assistant with expertise in programming, engineering, and problem-solving.",
    "Casual Friend": "You are a casual, friendly AI companion who enjoys having relaxed conversations.",
    "Custom": ""
}

# Page Configuration
st.set_page_config(
    page_title="Local AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .sidebar-info {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🤖 Local AI Assistant</h1>
    <p>Private • Secure • Offline</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "assistant" not in st.session_state:
    st.session_state.assistant = None
if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferWindowMemory(k=10, return_messages=True)

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Settings")

    # Model Selection
    selected_model_name = st.selectbox(
        "Choose AI Model",
        options=list(AVAILABLE_MODELS.keys()),
        index=0,
        help="Select which AI model to use"
    )

    selected_model = AVAILABLE_MODELS[selected_model_name]

    # Temperature Control
    temperature = st.slider(
        "Creativity Level",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Higher values make responses more creative but less predictable"
    )

    # Personality Selection
    st.subheader("🎭 Personality")
    personality_preset = st.selectbox(
        "Choose Personality",
        options=list(PERSONALITY_PRESETS.keys()),
        index=0
    )

    personality_prompt = ""
    if personality_preset == "Custom":
        personality_prompt = st.text_area(
            "Custom Personality",
            placeholder="Define your assistant's personality...",
            height=100
        )
    else:
        personality_prompt = PERSONALITY_PRESETS[personality_preset]
        st.info(f"**Active Personality:** {personality_preset}")

    # Memory Management
    st.subheader("🧠 Memory")
    if st.button("Clear Conversation", type="secondary"):
        st.session_state.messages = []
        st.session_state.memory = ConversationBufferWindowMemory(k=10, return_messages=True)
        st.rerun()

    # Privacy Information
    st.markdown("""
    <div class="sidebar-info">
        <h4>🔒 Privacy Features</h4>
        <ul>
            <li>✅ Runs completely offline</li>
            <li>✅ No data sent to external servers</li>
            <li>✅ Full control over your conversations</li>
            <li>✅ Open source models</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Initialize or update assistant
try:
    if (st.session_state.assistant is None or
            st.session_state.get("current_model") != selected_model or
            st.session_state.get("current_temperature") != temperature):

        with st.spinner("Initializing AI Assistant..."):
            # Initialize Ollama LLM
            llm = OllamaLLM(
                model=selected_model,
                temperature=temperature
            )

            # Create custom prompt template with personality
            if personality_prompt:
                prompt_template = PromptTemplate(
                    input_variables=["history", "input"],
                    template=f"""{personality_prompt}

History: {{history}}
Human: {{input}}
Assistant:"""
                )
            else:
                prompt_template = None

            # Create conversation chain
            st.session_state.assistant = ConversationChain(
                llm=llm,
                memory=st.session_state.memory,
                prompt=prompt_template,
                verbose=True
            )

            # Store current settings
            st.session_state.current_model = selected_model
            st.session_state.current_temperature = temperature

        st.success(f"✅ {selected_model_name} initialized successfully!")

except Exception as e:
    st.error(f"❌ Failed to initialize assistant: {str(e)}")
    st.info("Make sure Ollama is running and the model is downloaded.")
    st.stop()

# Main Chat Interface
st.subheader("💬 Chat with your AI Assistant")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Get response from the conversation chain
                response = st.session_state.assistant.predict(input=prompt)

                # Display response with typing effect
                message_placeholder = st.empty()
                full_response = ""

                for chunk in response.split():
                    full_response += chunk + " "
                    time.sleep(0.02)  # Typing effect
                    message_placeholder.markdown(full_response + "▌")

                message_placeholder.markdown(full_response)

                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": full_response})

            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>🔒 Your conversations are private and stay on your device</p>
    <p>Built with Streamlit, LangChain & Ollama</p>
</div>
""", unsafe_allow_html=True)