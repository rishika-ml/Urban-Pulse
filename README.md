# 🌍 Urban Pulse – City Intelligence AI

**An AI-powered city assistant that brings real-time weather updates, the latest news, and intelligent city insights into one place.**

🔗 **Live Demo:** [Urban Pulse – City Intelligence AI](https://rishika-ml-urban-pulse-app-eqody5.streamlit.app/)

---

## 📌 Overview

Urban Pulse is an AI-powered web application designed to make city-related information easily accessible through a conversational interface.

Built using **LangChain, Groq, Streamlit, and external APIs**, the application uses an AI agent equipped with tools to retrieve weather information and search for the latest city news.

Instead of switching between multiple platforms, users can simply ask questions in natural language and receive relevant responses through one intelligent assistant.

## ✨ Features

- 🌤️ **Weather Intelligence** – Get real-time weather information, including temperature and humidity, for a city.
- 📰 **News Intelligence** – Retrieve the latest news and updates related to a particular city.
- 🤖 **AI-Powered Assistant** – Ask questions naturally and interact with the assistant through a conversational interface.
- 🔧 **Tool-Calling AI Agent** – Uses LangChain to connect the language model with external tools.
- 💬 **Conversational Interface** – Chat-based interaction with conversation history.
- 🌐 **Live Deployment** – Accessible online through Streamlit Community Cloud.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| AI Framework | LangChain |
| Large Language Model | Groq |
| Weather Data | OpenWeather API |
| News Search | Tavily API |
| HTTP Requests | Requests |
| Environment Management | Python dotenv |
| Deployment | Streamlit Community Cloud |

## ⚙️ How It Works

1. The user enters a question through the Streamlit chat interface.
2. The LangChain-powered AI agent interprets the user's request.
3. Based on the query, the agent selects the appropriate tool.
4. The selected tool retrieves information using external APIs.
5. The AI model processes the retrieved information.
6. The assistant generates a response and displays it in the chat interface.

## 🏗️ Project Structure

```text
urban-pulse/
│
├── app.py              # Streamlit application and user interface
├── agents.py           # AI agent and custom tools
├── requirements.txt    # Project dependencies
├── .env                # API keys (not uploaded to GitHub)
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## 🚀 Getting Started

Follow these steps to run Urban Pulse locally.

### 1. Clone the Repository

```bash
git clone https://github.com/rishika-ml/urban-pulse.git
```

### 2. Navigate to the Project Directory

```bash
cd urban-pulse
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Keys

Create a `.env` file in the project root directory and add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 🔑 API Services

This project uses the following external services:

- [Groq](https://console.groq.com/) – Language model inference.
- [OpenWeather](https://openweathermap.org/api) – Weather information.
- [Tavily](https://tavily.com/) – Search and news retrieval.

You will need your own API keys to run the application locally.

## 🔒 Security

- API keys are stored using environment variables.
- The `.env` file should never be committed to GitHub.
- Streamlit Cloud secrets are used for deployment configuration.

## 🌐 Live Application

Try Urban Pulse here:

**[Launch Urban Pulse – City Intelligence AI](https://rishika-ml-urban-pulse-app-eqody5.streamlit.app/)**

## 👩‍💻 Author

**Rishika Mandal**

B.Tech Computer Science Engineering | Artificial Intelligence & Machine Learning

- GitHub: [@rishika-ml](https://github.com/rishika-ml)
- LinkedIn: [Rishika Mandal](https://www.linkedin.com/in/rishika-mandal-4b5ba536/)

---

⭐ If you find this project interesting, consider giving the repository a star!

*Built with Python, LangChain, and Generative AI.*
