import telebot
from telebot.types import ReactionTypeEmoji 
import random
# from bot_login import generate_password


bot = telebot.TeleBot("8593858443:AAHsc6TO_RYJFrqd2kOckMoqKXUCgbn3ivw")
    
@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)
    

@bot.message_handler (commands=['start'])
def send_welcome (message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

@bot.message_handler (commands=['hello'])
def send_hello (message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler (commands=['bye'])
def send_bye (message):
    bot.reply_to(message, "Пока! Удачи!")


# @bot.message_handler(commands=['genpass'])
# def gen_pass(message):
#     password = generate_password(10)
#     bot.reply_to(message, password)

@bot.message_handler(func=lambda message: True)
def send_reaction(message):
    emo = ["👍", "😍", "❤️"]
    bot.set_message_reaction(message.chat.id, message.id, [ReactionTypeEmoji (random.choice(emo))], is_big=False)

bot.polling()
