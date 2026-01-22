# README.md

# JetStat Telegram Bot

Telegram-бот для поддержки пользователей JetStat.

## Настройка

1. Создать Telegram-бота через BotFather и получить BOT_TOKEN.
2. Загрузить JSON с блоками знаний на Google Диск и получить публичную ссылку.
3. Создать `.env` файл или указать переменные окружения:
   - BOT_TOKEN=<твой токен>
   - JSON_URL=<ссылка на JSON>
4. Установить зависимости:
   ```
   pip install -r requirements.txt
   ```
5. Запустить бота:
   ```
   python bot.py
   ```

Бот отвечает пользователям на основе JSON и эскалирует вопросы, на кот