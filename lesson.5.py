import telebot

from telebot import types

TOKEN =  '8242939605:AAF9d5kHYhQm5_hw58hYzH24bsmIIHU53V4'
bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn_action = types.KeyboardButton('Действие')
    btn_info = types.KeyboardButton('Инфо')
    btn_action = types.KeyboardButton('Помощь')

    keyboard.add(btn_action, btn_info)

    bot.send_message(
        message.chat.id,
        'Привет \n я простой бот с логикой и кнопками',
        reply_markup=keyboard
    )


@bot.message_handler(func=lambda message: message.text == "Действие")
def action(message):
    inline = types.InlineKeyboardMarkup()

    btn_yes = types.InlineKeyboardButton(
        text='Да',
        callback_data='Yes'
    )

    btn_no = types.InlineKeyboardButton(
        text='Нет',
        callback_data='No'
    )

    inline.add(btn_yes, btn_no)

    bot.send_message(
        message.chat.id,
        
        'Ты натурал ?',
        reply_markup=inline
    )



@bot.message_handler(func=lambda message: message.text == 'Помощь')
def Help(message):
    inline = types.InlineKeyboardMarkup()

    btn_yes = types.InlineKeyboardButton(
        text='Да',
        callback_data='Yes'
    )

    btn_no = types.InlineKeyboardButton(
        text='Нет',
        callback_data='No'
    )

    inline.add(btn_yes, btn_no)

    bot.send_message(
        message.chat.id,
        
        'Нужно помощи?',
        reply_markup=inline
    )

    

@bot.message_handler(func=lambda message: message.text == 'Инфо')
def info(message):
    bot.send_message(
        message.chat.id,
        'информация \n'
        'reply + inline кнопки \n'
        'Callback - логика   \n'
        '    подходит       для       маленького        проекта \n'
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == 'Yes':
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message.id,
            text='Натурал' 
        )
    elif call.data == 'No':
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message.id,

            text='не здоровайся'
        )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == 'Yes':
        bot.edit_message_text(
            chat_id=call.message.chat_id,
            message_id=call.message.message_id,
            text='я сделан из python и создан из Botfather' 
        )
    elif call.data == 'No':
        bot.edit_message_text(
            chat_id=call.message.chat_id,
            message_id=call.message.message_id,
            text='не надо?'
        )

bot.polling()