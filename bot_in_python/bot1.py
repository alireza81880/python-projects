import os
import telebot
from telebot.types import ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardButton,InlineKeyboardMarkup
import sqlite3

bot=telebot.TeleBot(os.getenv('BOT_TOKEN', 'YOUR_TELEGRAM_BOT_TOKEN'))

#def start_message(message):
    #bot.send_message(message.chat.id,'welcome to bot')
  #  bot.send_message(message.chat.id,'pleas enter name:')
 #   bot.register_next_step_handler(message,process_name)#گزفتن نام
#def process_name(message):
   # name=message.text
  #  bot.send_message(message.chat.id,f"hello {name}! how old are you?")
 #   bot.register_next_step_handler(message,process_age)#بعذ از گرفتن تابع بعدی راصدا میزند
#def process_age(message):
    #age=message.text
   # bot.send_message(message.chat.id,f"you are {age} yerse old.\ntank you")
#@bot.message_handler(content_types=['document','audio'])
#def handle_docs_audio(message):
    #bot.send_message(message.chat.id,'welcome to bot')
   # if message.audio:
  #      bot.reply_to(message,'this is a audio reply')
 #   elif message.document:
#        bot.reply_to(message,'this is a document file')

#@bot.message_handler(regexp="2024")
#def handle_message(message):
 #   bot.reply_to(message,'this message contains 2024')

#def test_message(message):
#    return message.document.mime_type=='text/plain'
#@bot.message_handler(func=test_message,content_types=['document'])
#def handl_text_doc(message):
 #   bot.reply_to(message,'this is a text file..')


#r = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)

#r.add(KeyboardButton('Button 1'))
#r.add(KeyboardButton('Button 2'))
#r.add(KeyboardButton('Button 3'))
#button4=InlineKeyboardButton(text="button4",url="https://google.com")
#button5=InlineKeyboardButton(text="button5",url="https://bing.com")
#inline_keyboard = telebot.types.InlineKeyboardMarkup()
#button1 = telebot.types.InlineKeyboardButton(text="Button 1", callback_data="btn1",url="https://google.com")
#button2 = telebot.types.InlineKeyboardButton(text="Button 2", callback_data="btn2",url="https://bing.com")
#inline_keyboard.add(button1, button2)

#@bot.message_handler(commands=['start'])
#def welcome(message):
 #   bot.send_message(message.chat.id, "Welcome to my bot", reply_markup=inline_keyboard)
#@bot.callback_query_handler()
#@bot.message_handler(commands=['start'])
#def send_welcome(message):
   # bot.send_message(message.chat.id, "Choose an option:", reply_markup=r)

#@bot.message_handler(func=lambda message:True)
#def check_button(message):
 #   if message.text=="button 1":
  #      bot.reply_to(message,"button1 is pressed.")
   # elif message.text=="button 2":
    #    pass
    #else:
    #    bot.reply_to(message,f'your message is:{message.text}




#دریافت شماره کاربر از ربات مرحله اول 

keyboard=ReplyKeyboardMarkup(resize_keyboard=True,row_width=1)
button=KeyboardButton(text='send my info',request_contact=True)
keyboard.add(button)
#ساخت دیتا بیس
with sqlite3.connect('user.db') as connection:
    cursor=connection.cursor()
    create_table_quert="""
    CREATE TABLE IF NOT EXISTS users(
        id integer primary key,
        first_name text,
        last_name text,
        phone_number text
    );
    """

@bot.message_handler(commands=['start'])
def w(message):
    bot.send_message(message.chat.id,text='welcom',reply_markup=keyboard)


@bot.message_handler(content_types=['contact'])
def contact(message):
    #bot.send_message(message.chat.id, text=f'{message.contact}')
    user_id = message.contact.user_id
    first_name = message.contact.first_name or None
    last_name = message.contact.last_name or None
    phone_number = message.contact.phone_number or None

    with sqlite3.connect('user.db') as connection:
        cursor=connection.cursor()
        insert_data_query="""
            INSERT INTO users(id,first_name,last_name,phone_number)
            VALUES(?,?,?,?)
        """
        data = (user_id,first_name,last_name, phone_number)
        cursor.execute(insert_data_query, data)


bot.polling()