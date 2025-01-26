import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Suppress TensorFlow warnings
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

# Set up logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Set device to CPU (change to "cuda" if using GPU in the future)
device = torch.device("cpu")

# Load DialoGPT model
model_name = "microsoft/DialoGPT-medium"  # You can use "DialoGPT-large" for better results
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name).to(device)

# Define a conversation history (for maintaining context)
conversation_history = {}

# Fallback response
fallback_response = "I'm sorry, I don't have an answer for that. Can you try asking in a different way?"

# Start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    conversation_history[user_id] = []  # Reset conversation history
    await update.message.reply_text(
        "Hello, I am Fayyad, your AI Assistant! 🤖\n\n"
        "I can answer your questions, chat with you, or just have fun discussions.\n"
        "Use /help to see available options! 😊"
    )

# Help command handler
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Here’s what I can do:\n"
        "- Type anything to start a conversation.\n"
        "- Use /start to restart the bot.\n"
        "- Use /help to see this message again."
    )

# Message handler
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    user_message = update.message.text
    logger.info(f"User message: {user_message}")

    try:
        # Maintain context for the user
        if user_id not in conversation_history:
            conversation_history[user_id] = []

        # Add user input to the conversation history
        conversation_history[user_id].append(tokenizer.encode(user_message, return_tensors="pt").to(device))

        # Combine conversation history and generate a response
        input_ids = torch.cat(conversation_history[user_id], dim=-1)
        response_ids = model.generate(input_ids, max_length=1000, pad_token_id=tokenizer.eos_token_id)
        response = tokenizer.decode(response_ids[:, input_ids.shape[-1]:][0], skip_special_tokens=True)

        # Add bot's response to conversation history
        conversation_history[user_id].append(tokenizer.encode(response, return_tensors="pt").to(device))

        # Send the response
        await update.message.reply_text(response)

    except Exception as e:
        logger.error(f"Error: {e}")
        await update.message.reply_text("Sorry, I encountered an issue. Please try again!")

# Error handler
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error(f"Update {update} caused error {context.error}")
    await update.message.reply_text("Oops! Something went wrong. Please try again later.")

# Main function
def main():
    # Use an environment variable for the API token
    TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    if not TOKEN:
        raise ValueError("Telegram bot token not found. Please set TELEGRAM_BOT_TOKEN as an environment variable.")

    # Create the application
    application = Application.builder().token(TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    application.add_error_handler(error_handler)

    # Run the bot
    application.run_polling()

if __name__ == "__main__":
    main()
