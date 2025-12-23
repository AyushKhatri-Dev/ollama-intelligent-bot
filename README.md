# 🤖 Ollama Intelligent Bot

An emotion-aware AI chatbot that runs completely offline using Ollama and Llama 3.2. Detects user emotions in real-time and responds with appropriate empathy and tone using LangChain.

## ✨ Features

- **Real-time Emotion Detection**: Classifies user input into 4 emotions (sad, happy, angry, neutral)
- **Adaptive Responses**: Adjusts conversation tone based on detected emotions
- **Conversation Memory**: Maintains context across the entire chat session
- **Smart Exit Detection**: Recognizes farewell keywords and provides warm goodbye messages
- **100% Local**: Runs completely offline using Ollama - no API keys needed
- **Privacy-First**: All conversations stay on your machine

## 🛠️ Tech Stack

- **Ollama** - Local LLM runtime
- **Llama 3.2** - Open-source language model
- **LangChain** - Framework for LLM applications
- **Python 3.11+**

## 📦 Installation

### Prerequisites
- Python 3.10 or higher
- [Ollama](https://ollama.ai/) installed and running

### Setup

1. **Clone the repository**
```bash
https://github.com/AyushKhatri-Dev/ollama-intelligent-bot.git
cd llm_chatbot
```

2. **Install dependencies**
```bash
pip install langchain-ollama langchain-core langchain
```

3. **Pull Llama 3.2 model**
```bash
ollama pull llama3.2
```

## 🚀 Usage

Run the chatbot:
```bash
python main.py
```

**Example Conversation:**
```
You: I'm feeling really down today
Ravex: I'm here for you. It's completely okay to feel this way...

You: That's amazing news!
Ravex: That's wonderful! I'm so happy for you! 🎉

You: exit
Ravex: Take care of yourself! Remember, brighter days are ahead 🌟
Byee 👋
```

## 🧠 How It Works

1. **Emotion Detection**: Each user message is analyzed using a specialized prompt to classify emotions
2. **Context Injection**: Detected emotion is prepended to user input for context-aware responses
3. **Memory Management**: ConversationBufferMemory maintains chat history for coherent conversations
4. **Adaptive Prompting**: System prompt adjusts assistant behavior based on emotional state

## 🎯 Emotion Response Strategy

| Emotion | Response Style |
|---------|---------------|
| 😢 Sad | Empathetic and supportive |
| 😠 Angry | Calm and de-escalating |
| 😊 Happy | Cheerful and encouraging |
| 😐 Neutral | Friendly and helpful |

## 🔧 Configuration

Adjust model parameters in `ravex.py`:
```python
llm = OllamaLLM(
    model="llama3.2",
    temperature=0.3  # Lower = more focused, Higher = more creative
)
```

**Supported Models:**
- llama3.2 (default)
- llama3.1
- mistral
- phi3
- Any other Ollama-compatible model

## 📝 Exit Keywords

The bot recognizes these farewell phrases:
- exit, bye, byee, tata, goodbye, good bye

## 🌟 Why Ollama?

- ✅ **No API costs** - Run unlimited conversations
- ✅ **Complete privacy** - Data never leaves your machine
- ✅ **Fast responses** - Local inference with GPU support
- ✅ **Offline capable** - Works without internet
- ✅ **Easy model switching** - Try different LLMs instantly

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Add support for more models

## 📄 License

MIT License - feel free to use this project for learning and development

## 👨‍💻 Author

**Ayush** - AI/ML Engineer & Founder of Auretrix
- GitHub: [Ayushkhatri-Dev](https://github.com/AyushKhatri-Dev)
- LinkedIn: [Ayush khatri](www.linkedin.com/in/ayushkhatri-dev)
- Portfolio: [auretrix.com](https://auretrix.com)

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/)
- Powered by [Llama 3.2](https://ollama.ai/library/llama3.2)
- Local inference via [Ollama](https://ollama.ai/)

---

⭐ If you find this project helpful, consider giving it a star!

## 🚀 Future Enhancements

- [ ] Voice input/output support
- [ ] Web UI interface
- [ ] Multi-language support
- [ ] Advanced emotion categories
- [ ] Export conversation history
