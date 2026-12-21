import telebot
import webbrowser
from telebot import types

bot = telebot.TeleBot('8326816053:AAFIW480UvqH4GQG0VJxjQVGZgj_NGzFGwE')

buttons_list = ['перейти на сайт', 'удалить фото', 'редактировать текст']


def create_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for text in buttons_list:
        markup.add(types.KeyboardButton(text))
    return markup


def add_button(text):
    if text not in buttons_list:
        buttons_list.append(text)


@bot.message_handler(content_types=['photo'])
def get_photo(message):
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton('перейти на сайт', url='https://google.com')
    btn2 = types.InlineKeyboardButton('удалить фото', callback_data='delete')
    btn3 = types.InlineKeyboardButton('редактировать текст', callback_data='edit')
    markup.row(btn1)
    markup.add(btn2, btn3)
    bot.reply_to(message, "красивое фото", reply_markup=markup)


@bot.callback_query_handler(func=lambda callback: True)
def call_back_message(callback):
    if callback.data == 'delete':
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)
    elif callback.data == 'edit':
        bot.edit_message_text('edit text', callback.message.chat.id, callback.message.message_id)


@bot.message_handler(commands=['site'])
def site(message):
    webbrowser.open('https://www.google.com')


@bot.message_handler(commands=['commands'])
def show_commands(message):
    bot.send_message(message.chat.id, 'id, привет, /site, /add')


@bot.message_handler(commands=['add'])
def handle_add(message):
    text = message.text.replace('/add', '', 1).strip()
    if text:
        add_button(text)
        bot.send_message(message.chat.id, f'Кнопка "{text}" создана!', reply_markup=create_keyboard())
    else:
        bot.send_message(message.chat.id, 'Напиши название после команды, например: /add Новая кнопка')


@bot.message_handler(commands=['start'])
def main(message):
    bot.send_message(
        message.chat.id,
        f'привет, {message.from_user.first_name} {message.from_user.last_name}\nчтобы узнать команды, напишите /commands',
        reply_markup=create_keyboard()
    )


@bot.message_handler()
def info(message):
    if message.text.lower() == 'привет':
        bot.send_message(message.chat.id, 'здарова)')
    elif message.text.lower() == 'id':
        bot.reply_to(message, f'ID: {message.from_user.id}')
    elif message.text in buttons_list:
        bot.send_message(message.chat.id, f'Нажата кнопка: {message.text}')


bot.polling(none_stop=True)