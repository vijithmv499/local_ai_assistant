# 🤖 Local AI Assistant

A completely private AI assistant that runs locally on your machine using open-source models.

## ✨ Features

- **🔒 Complete Privacy**: All conversations stay on your device
- **💻 Offline Operation**: No internet required after initial setup
- **🎭 Customizable Personalities**: Choose from presets or create your own
- **🧠 Conversation Memory**: Remembers context within conversations
- **⚡ Real-time Responses**: Fast local inference with Ollama
- **🎨 Beautiful UI**: Modern Streamlit interface

## 🚀 Quick Start

### 1. Install Prerequisites
- Python 3.8+
- Ollama ([Download here](https://ollama.ai))

### 2. Download AI Model
```bash
# Choose one:
ollama pull deepseek-r1:1.5b  # Recommended
# OR
ollama pull llama3.2
```

### 3. Setup Project
```bash
git clone <your-repo>
cd local-ai-assistant
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Run the Assistant
```bash
streamlit run app.py
```

## 📋 Usage

1. **Select Model**: Choose between DeepSeek R1 or Llama 3.2
2. **Set Personality**: Pick a preset or create custom personality
3. **Adjust Settings**: Control creativity with temperature slider
4. **Start Chatting**: Ask questions, get help, or have conversations
5. **Clear Memory**: Reset conversation history when needed

## 🛠️ Configuration

### Available Models
- **DeepSeek R1** (1.5B): Efficient and capable
- **Llama 3.2** (3B): Alternative open-source option

### Personality Presets
- **Helpful Assistant**: General-purpose assistance
- **Creative Writer**: Storytelling and creative content
- **Technical Expert**: Programming and technical help
- **Casual Friend**: Relaxed conversations
- **Custom**: Define your own personality

## 🔧 Troubleshooting

### Common Issues

**"Failed to initialize assistant"**
- Ensure Ollama is running: `ollama serve`
- Verify model is downloaded: `ollama list`

**Slow responses**
- Models require significant RAM (8GB+ recommended)
- Consider using smaller models for lower-end hardware

**Connection errors**
- Check if Ollama service is running
- Restart Ollama if needed

## 📁 Project Structure

```
local-ai-assistant/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── .gitignore         # Git ignore file
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) for local LLM inference
- [LangChain](https://langchain.com) for AI application framework
- [Streamlit](https://streamlit.io) for the web interface
- Open source AI model creators

---

**Privacy Note**: This application runs entirely on your local machine. No data is sent to external servers, ensuring complete privacy of your conversations.