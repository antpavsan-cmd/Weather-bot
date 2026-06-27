from pathlib import Path
import os
import telebot as tb
from telebot import types
from dotenv import load_dotenv
from pillow_part import picture_assembling
from parser import get_prognoz
from text_part import get_text
BASE_DIR =Path(__file__).resolve().parent
load_dotenv(dotenv_path=".env")
token = os.getenv("TOKEN")
if not token:
	print("TOKEN not found")
	
bot=tb.TeleBot(token)

#telebot part
#start
@bot.message_handler(commands=['start'])
def start_message(message):
	bot.send_message(message.chat.id,'это бот для получения прогнозов погоды, из регионов только пермь. можно получать как в виде картинки,так и текстом')
#buttons
	markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
	item1=types.KeyboardButton("прогноз картинкой")
	markup.add(item1)
	item2=types.KeyboardButton("прогноз текстом")
	markup.add(item2)
	bot.send_message(message.chat.id,'всё работает', reply_markup=markup)
@bot.message_handler(content_types=["text"])
def reply_prognoz(message):
	prognoz=get_prognoz()
	if message.text == "прогноз картинкой" or message.text == "Прогноз картинкой":
		picture_assembling(BASE_DIR,prognoz)
		with open("picture.png","rb") as picture:
			bot.send_photo(message.chat.id,picture)
	elif message.text == "прогноз текстом" or message.text == "Прогноз текстом":
		text_prognoz=get_text(prognoz)
		bot.send_message(message.chat.id,text_prognoz)
bot.infinity_polling()
