import telebot
import sqlite3
import os

base_path = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_path, "users.db")



token = "8683878909:AAG9TJHa8LMwOXNrTG054r_F5grH3V0vNHI"
bot = telebot.TeleBot(token)

conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
username TEXT
)
""")
conn.commit()

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    username = message.from_user.first_name

    cursor.execute("SELECT * FROM users WHERE user_id=?", (user_id,))
    user = cursor.fetchone()

    if user is None:
        cursor.execute(
            "INSERT INTO users (user_id, username) VALUES (?, ?)",
            (user_id, username)
        )
        conn.commit()
        bot.send_message(message.chat.id, "ти зареєстрований!")
    else:
        bot.send_message(message.chat.id, "ти вже є в базі!")

bot.infinity_polling()
