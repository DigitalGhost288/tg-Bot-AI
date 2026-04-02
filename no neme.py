import telebot
from logic import detect_bird

bot = telebot.TeleBot("вставь сюда свой токен")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Приведствую!")

@bot.message_handler(content_types=['photo'])
def get_photo(msg):
    file_info = bot.get_file(msg.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    bot.send_message(msg.from_user.id, 'Твоя фотография принята')
    a, b = detect_bird(file_name)
    bot.send_message(msg.from_user.id, f'На фото - {a} вероятность {b}')

bot.infinity_polling()