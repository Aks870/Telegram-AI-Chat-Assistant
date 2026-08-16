import os
import requests

from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
from telegram.request import HTTPXRequest


# ---------------------------------
# Load environment variables
# ---------------------------------

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")


# ---------------------------------
# Ollama Configuration
# ---------------------------------

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3:1.7b"


# ---------------------------------
# Check Telegram token
# ---------------------------------

if not TELEGRAM_TOKEN:
    raise ValueError(
        "TELEGRAM_TOKEN is missing in .env file."
    )


# ---------------------------------
# /start command
# ---------------------------------

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        "🤖 Hello! I'm your AI Chat Assistant.\n\n"
        "Ask me anything!"
    )


# ---------------------------------
# Send long messages in parts
# ---------------------------------

async def send_long_message(
    update: Update,
    text: str
):

    max_length = 4000

    for i in range(0, len(text), max_length):

        await update.message.reply_text(
            text[i:i + max_length]
        )


# ---------------------------------
# Chat handler
# ---------------------------------

async def chat(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_message = update.message.text.strip()

    if not user_message:
        return


    # Show typing status
    await update.message.chat.send_action(
        action="typing"
    )


    prompt = f"""
You are a helpful AI Chat Assistant.

Answer the user's question clearly and accurately.

Use simple, student-friendly language when explaining concepts.

If the question requires an explanation:
- Start with the direct answer.
- Explain the concept clearly.
- Give an example when useful.
- Use headings or bullet points when they improve readability.

Do not mention Ollama or the local AI model.

User Question:

{user_message}
"""


    try:

        response = requests.post(

            OLLAMA_URL,

            json={

                "model": MODEL_NAME,

                "prompt": prompt,

                "stream": False,

                "think": False

            },

            timeout=180

        )


        response.raise_for_status()


        result = response.json()


        answer = result.get(
            "response",
            ""
        ).strip()


        if not answer:

            await update.message.reply_text(
                "⚠️ Sorry, I couldn't generate an answer."
            )

            return


        await send_long_message(
            update,
            answer
        )


    except requests.exceptions.ConnectionError:

        await update.message.reply_text(

            "⚠️ Ollama is not running.\n\n"
            "Please start Ollama and try again."

        )


    except requests.exceptions.Timeout:

        await update.message.reply_text(

            "⚠️ The AI took too long to respond.\n\n"
            "Please try again."

        )


    except requests.exceptions.RequestException as e:

        await update.message.reply_text(

            f"⚠️ Ollama error:\n{str(e)}"

        )


    except Exception as e:

        await update.message.reply_text(

            f"⚠️ Unexpected error:\n{str(e)}"

        )


# ---------------------------------
# Telegram connection settings
# ---------------------------------

telegram_request = HTTPXRequest(

    connect_timeout=30,
    read_timeout=60,
    write_timeout=30,
    pool_timeout=30

)


# ---------------------------------
# Create Telegram application
# ---------------------------------

app = (

    ApplicationBuilder()

    .token(TELEGRAM_TOKEN)

    .request(telegram_request)

    .build()

)


# ---------------------------------
# Add handlers
# ---------------------------------

app.add_handler(
    CommandHandler("start", start)
)


app.add_handler(

    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        chat
    )

)


# ---------------------------------
# Start bot
# ---------------------------------

if __name__ == "__main__":

    print(
        "🤖 AI Chat Assistant is starting..."
    )

    print(
        f"🧠 Using local model: {MODEL_NAME}"
    )

    app.run_polling()

