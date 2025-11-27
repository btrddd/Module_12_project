import telebot
from extensions import APIException, CurrancyConverter
from config import BOT_TOKEN, currency_names


bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start', 'help'])
def start(message: telebot.types.Message):
    text = 'Для начала работы бота отправьте сообщение следующего вида:' \
    '\n<имя валюты, цену которой хотите узнать> <имя валюты, в которой надо узнать цену первой валюты> <кол-во первой валюты>.' \
    '\nЧтобы узнать все доступные для конвертации валюты, введите команду /values.'
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=['values'])
def values(message: telebot.types.Message):
    text = 'Доступные валюты для конвертации:\n' + '\n'.join(f'{key} - {currency_names[key]}' for key in currency_names)
    bot.send_message(message.chat.id, text)


@bot.message_handler(content_types=['text'])
def convert(message: telebot.types.Message):
    try:
        values = message.text.split(' ')

        if len(values) > 3:
                raise APIException('Слишком много параметров.')
        elif len(values) < 3:
            raise APIException('Недостаточно параметров.')
        
        quote, base, amount = values
        convertion_result = CurrancyConverter.get_price(quote, base, amount)
        quote_full, base_full = currency_names[quote], currency_names[base]
    except APIException as ex:
        text = f'Некорректный запрос пользователя.\n{ex}'
        bot.send_message(message.chat.id, text)
    except Exception as ex:
        text = f'Не удалось обработать запрос.\n{ex}'
        bot.send_message(message.chat.id, text)
    else:
        text = f'Цена {amount} {quote} ({quote_full}) в {base} ({base_full}) - {convertion_result}'
        bot.send_message(message.chat.id, text)


bot.polling(True)
