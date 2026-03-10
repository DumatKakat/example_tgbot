import telebot

from telebot import types

bot = telebot.TeleBot('8581084279:AAH3Q7eIP2pO9lYY1W5sd-ynQSI1D5dE6RQ')

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.from_user.id,'Гадем')


bot.polling(none_stop=True, interval=0)