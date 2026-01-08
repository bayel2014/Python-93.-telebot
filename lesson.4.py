import telebot

TOKEN = '8446262646:AAEd4pPwI8jZpNN7S1EmL6Q4rxUXEUslFwE'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        'Привет я простой бот'
    )

@bot.message_handler(commands=['help'])
def start(message):
    bot.send_message(
        message.chat.id,
        'Я сделан из python'
    )

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(
        message.chat.id,
        f'Ты написал: {message.text}'
    )



bot.polling()