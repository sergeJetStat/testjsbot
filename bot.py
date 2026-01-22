# Файлы для репозитория Telegram-бота JetStat

# 1️⃣ bot.py
import requests
import json
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# ====== НАСТРОЙКИ ======
BOT_TOKEN = os.environ.get('BOT_TOKEN')  # или вставь прямо сюда '123456:ABC-DEF...' 
JSON_URL = os.environ.get('JSON_URL')    # ссылка на JSON с Google Диска

# ====== Загрузка знаний ======
response = requests.get(JSON_URL)
knowledge_blocks = response.json()
print(f"Загружено {len(knowledge_blocks)} блоков")

# ====== Поиск ответа ======
def find_answer(question, blocks):
    question_lower = question.lower()
    for block in blocks:
        if block["question"].lower() in question_lower or question_lower in block["question"].lower():
            return block["answer"]
    return None

# ====== Обработка сообщений ======
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_question = update.message.text
    answer = find_answer(user_question, knowledge_blocks)
    
    if answer:
        await update.message.reply_text(answer)
    else:
        await update.message.reply_text(
            "Я не нашёл точного ответа на этот вопрос. Я передал его в поддержку — мы скоро вернёмся с ответом 👍"
        )

# ====== Запуск бота ======
app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Бот запущен…")
app.run_polling()
