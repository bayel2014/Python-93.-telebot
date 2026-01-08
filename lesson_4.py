import telebot

TOKEN = '8497434446:AAFpcjZQ9DSekQ7ycOxpyWmJWWrH-5dmrHk'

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
        'О чем ты хочешь узнать?'
    )

@bot.message_handler(commands=['info'])
def start(message):
    bot.send_message(
        message.chat.id,
        'я сделан из питона'
    )

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(
        message.chat.id,
        f'Ты написал: {message.text}' 
    )

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(
        message.chat.id,
        f'Ты написал: {message.text}'
    )

bot.polling()