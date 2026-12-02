# 🤖 AI Chatbot – Local LLM Application

A locally hosted AI chatbot built using **Python, Ollama, and Llama 3.2**, with an interactive web interface powered by Streamlit.

This project explores the fundamentals of Large Language Models (LLMs), conversational AI, API integration, and building AI-powered applications without depending on paid cloud APIs.

The application runs entirely on your local machine, allowing users to interact with an AI model through a ChatGPT-like interface.

## 📸 Application Preview

![AI Chatbot UI](![Uploading image.png…]()
)

*The chatbot interface powered by Llama 3.2 running locally through Ollama.*

---

## 🚀 Features

- **Local AI Inference:** Runs Llama 3.2 locally using Ollama.
- **Interactive Chat Interface:** Clean, user-friendly web interface built with Streamlit.
- **Conversational Memory:** Maintains conversation context during an active chat session.
- **Real-Time Interaction:** Send messages and receive AI-generated responses.
- **No Paid API Required:** No OpenAI API key or cloud-based LLM subscription required.
- **Privacy-Friendly:** Prompts and conversations are processed by the locally running model rather than sent to a hosted LLM API.
- **New Chat:** Start a fresh conversation by clearing the current chat session.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Ollama | Local LLM runtime |
| Llama 3.2 | Large Language Model |
| Streamlit | Interactive frontend |
| Requests | HTTP communication with Ollama |
| REST API | Communication between Python application and Ollama |

---

## 🏗️ System Architecture

The application follows a simple architecture where Streamlit handles user interactions, Python manages application logic, and Ollama serves the locally hosted LLM.

```text
                  USER
                    |
                    v
             STREAMLIT UI
              (Frontend)
                    |
                    v
             PYTHON LOGIC
           (Application Layer)
                    |
                    v
              HTTP REQUEST
                    |
                    v
              OLLAMA SERVER
            localhost:11434
                    |
                    v
               LLAMA 3.2
              (Local LLM)
                    |
                    v
             GENERATED RESPONSE
                    |
                    v
              STREAMLIT UI
                    |
                    v
                   USER
```

### How It Works

1. The user enters a message through the Streamlit interface.
2. Streamlit captures the input and maintains the conversation history using session state.
3. The application sends an HTTP POST request to the Ollama API.
4. Ollama passes the conversation context to the Llama 3.2 model.
5. The model processes the input and generates a response.
6. Ollama returns the generated response to the Python application.
7. Streamlit displays the response in the chat interface.

---

## 📂 Project Structure

```text
AI-Chat-Bot/
│
├── frontend/
│   └── ui.py                 # Streamlit chatbot interface
│
├── chatbot.py                # Terminal-based chatbot implementation
│
├── assets/
│   └── chatbot-ui.png        # Application screenshot
│
├── .env                      # Environment configuration (if required)
│
├── .gitignore                # Git ignored files
│
├── requirements.txt          # Python dependencies
│
└── README.md                 # Project documentation
```

---

## ⚙️ Installation & Setup

Follow these steps to run the application locally.

### Prerequisites

Make sure you have the following installed:

- Python 3.10+
- Homebrew (macOS)
- Ollama

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>

cd AI-Chat-Bot
```

### 2. Create a Python Virtual Environment

```bash
python3 -m venv venv
```

Activate the environment:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively, install the dependencies directly:

```bash
pip install streamlit requests
```

### 4. Install Ollama

For macOS, install Ollama using Homebrew:

```bash
brew install ollama
```

### 5. Start Ollama

Start Ollama as a background service:

```bash
brew services start ollama
```

Alternatively, run it manually:

```bash
ollama serve
```

### 6. Download Llama 3.2

Pull the model:

```bash
ollama pull llama3.2
```

This downloads the default Llama 3.2 model.

Verify the installation:

```bash
ollama list
```

### 7. Run the Application

Start the Streamlit application:

```bash
streamlit run frontend/ui.py
```

The application will be available at:

**http://localhost:8501**

Open the URL in your browser and start chatting with your locally hosted AI assistant!

---

## 💻 Running the Terminal Version

The project also includes a basic terminal-based chatbot implementation.

To run it:

```bash
python chatbot.py
```

You can interact directly with the Llama 3.2 model through your terminal.

Type `exit` to terminate the conversation.

---

## 🧠 Key Concepts Explored

This project serves as an introduction to several fundamental AI engineering concepts.

### 1. Large Language Models (LLMs)

Understanding how pretrained language models process natural language inputs and generate contextual responses.

### 2. Local LLM Deployment

Using Ollama to download, manage, and execute LLMs locally without relying on external inference APIs.

### 3. API Integration

Understanding how Python applications communicate with external services through HTTP requests and REST APIs.

### 4. Conversation Context

Maintaining previous user messages and AI responses to provide contextual answers during an active conversation.

### 5. AI Application Development

Combining an LLM, backend application logic, and frontend interface to build a complete AI-powered application.

---

## 🔮 Future Enhancements

The following features are planned for upcoming iterations:

- [ ] **FastAPI Integration:** Introduce a dedicated backend API layer.
- [ ] **Streaming Responses:** Display AI responses progressively as tokens are generated.
- [ ] **Persistent Chat History:** Store conversations using SQLite or PostgreSQL.
- [ ] **Multiple Chat Sessions:** Support multiple independent conversations.
- [ ] **Improved UI:** Introduce customizable themes and a more polished ChatGPT-like interface.
- [ ] **System Prompts:** Allow users to customize the chatbot's behavior and personality.
- [ ] **PDF Integration:** Upload documents and ask questions about their content.
- [ ] **RAG Implementation:** Introduce Retrieval-Augmented Generation using embeddings and vector databases.
- [ ] **AI Agents:** Enable the chatbot to interact with external tools and execute tasks.
- [ ] **Docker Support:** Containerize the application for easier deployment.

---

## 🎯 Project Objective

The primary objective of this project is to understand the building blocks of modern AI applications, starting with a simple conversational interface and gradually progressing towards advanced concepts such as RAG, AI agents, and tool calling.

This project is part of my journey into **AI Engineering, Generative AI, and Agentic AI development**.

---

## 👨‍💻 Author

**Animesh Singh**

Backend Engineer | Exploring AI Engineering, LLMs, RAG & Agentic AI

---

⭐ If you find this project interesting, feel free to explore, fork, and experiment with it!
