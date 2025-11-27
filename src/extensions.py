import requests
import json
from config import RATES_TOKEN, currency_names


class APIException(Exception):
    pass


class CurrancyConverter():
    @staticmethod
    def get_price(quote: str, base: str, amount: str) -> str:
        try:
            currency_names[quote]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту {quote}.\nПри запросе используйте трехбуквенное сокращение из доступного для конвертации списка /values')
        
        try:
            currency_names[base]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту {base}.\nПри запросе используйте трехбуквенное сокращение из доступного для конвертации списка /values')

        if quote == base:
            raise APIException(f'Конвертация одинаковых валют {base} невозможна.')
        
        try: 
            float(amount)
        except ValueError:
            raise APIException(f'Невозможно обработать количество {amount}')

        data = requests.get(f'https://api.fxratesapi.com/latest??api_key={RATES_TOKEN}&currencies={base}&base={quote}&amount={amount}')
        convertion_result = '{:.2f}'.format(json.loads(data.content)['rates'][base])
        return convertion_result
