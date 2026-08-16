# 🤖 AI Chat Assistant

A Telegram-based AI Chat Assistant powered by **Ollama** and the local **Qwen3 1.7B** model.

The assistant receives questions through Telegram and generates AI responses using a locally running Ollama model.

No paid AI API is required for generating answers.

---

## ✨ Features

* 🤖 Telegram AI Chat Assistant
* 🧠 Powered by local Ollama AI
* ⚡ Uses Qwen3 1.7B model
* 💬 Ask questions directly through Telegram
* 📚 Useful for learning and general questions
* 🔐 Telegram bot token stored securely using `.env`
* 💻 AI processing is performed locally
* 💰 No paid AI API required
* 🛠️ Simple Python implementation
---

## 📸 Screenshot

![AI Chat Assistant](image/ai-chat-assistant.jpeg)

## 🧠 How It Works

```text
Telegram User
      ↓
Telegram Bot
      ↓
ai_bot.py
      ↓
Ollama
      ↓
Qwen3:1.7b
      ↓
AI Response
      ↓
Telegram
```

The user sends a question to the Telegram bot.

The Python application receives the message and sends the question to the locally running Ollama server.

Ollama processes the question using the `qwen3:1.7b` model and returns the generated response.

The response is then sent back to the user through Telegram.

---

## 🛠️ Technologies Used

* Python
* Telegram Bot API
* python-telegram-bot
* Ollama
* Qwen3 1.7B
* Requests
* python-dotenv

---

## 📁 Project Structure

```text
AI chat Assistent/
│
├── .env
├── .env.example
├── .gitignore
├── ai_bot.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Requirements

Before running the project, install:

### 1. Python

Install Python 3.10 or a compatible Python version.

### 2. Ollama

Install Ollama on your computer.

After installation, verify that Ollama is available:

```bash
ollama --version
```

### 3. Qwen3 Model

Download the model:

```bash
ollama pull qwen3:1.7b
```

Check installed models:

```bash
ollama list
```

You should see:

```text
qwen3:1.7b
```

---

## 📦 Installation

Clone or download the project.

Open the project folder in VS Code or a terminal.

Create and activate a virtual environment:

### Windows

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\activate
```

Install the required packages:

```powershell
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the project folder.

Add your Telegram bot token:

```text
TELEGRAM_TOKEN=your_telegram_bot_token
```

Do not share your real bot token publicly.

The `.env` file is ignored by Git using `.gitignore`.

For reference, `.env.example` is included in the project.

---

## ▶️ Run the Application

Make sure Ollama is installed and the Qwen3 model is available.

Then run:

```powershell
python ai_bot.py
```

You should see:

```text
🤖 AI Chat Assistant is starting...
🧠 Using local model: qwen3:1.7b
```

Now open your Telegram bot and send:

```text
/start
```

Then ask any question.

Example:

```text
What is Python?
```

The AI-generated response will be returned through Telegram.

---

## 💡 Example Questions

You can ask questions such as:

```text
What is Python?
```

```text
Explain Machine Learning in simple words.
```

```text
What is Artificial Intelligence?
```

```text
Explain the difference between AI and ML.
```

---

## 🔒 Security

Never upload your `.env` file to GitHub.

The project uses:

```text
.env
```

for the actual Telegram bot token.

The repository contains:

```text
.env.example
```

with a placeholder instead of the real token.

---

## 📌 Important Note

The AI model runs locally through Ollama.

Therefore, AI generation does not require a paid external AI API.

However, because this project uses a **Telegram bot**, an internet connection is required for Telegram to send and receive messages.

The AI processing itself is performed locally by Ollama.

---

## 🚀 Future Improvements

Possible future improvements include:

* Conversation history
* Multiple AI models
* Voice message support
* Image understanding
* File/document question answering
* Custom system prompts
* Chat memory
* Better error handling
* Typing indicators while generating responses

---

## 👨‍💻 Author

**Ankit Singh**

AI & ML Developer | Python | Machine Learning | AI Projects
