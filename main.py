from config import token
import telebot


bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Вы кто такие, я вас не звал!")

@bot.message_handler(commands=['info'])
def send_info(message):
    bot.reply_to(message, "Чего знать желаешь, не-ботовладелец?")

@bot.message_handler(content_types=['image'])
def image_react(message):
    bot.reply_to(message, "Tylko edno v gowle mam!")

@bot.message_handler(content_types=['text'])
def save_msg(message):
    global last_message
    last_message = message.text

@bot.edited_message_handler(content_types=['text'])
def switchup(message):
    bot.reply_to(message, "I see you edited your message! It used to say: " + last_message)










bot.infinity_polling()