import requests

def request(method: str, money_mane: str) -> requests.Response:
    """
    Посылаем запрос к серверу
    : param method : str
    : param url : str
    : param query_string : dict
    : return : request.Response
    """

    if method == "GET":
        response_get = requests.get(f"https://api.nbrb.by/exrates/rates/{money_mane}?parammode=2").content
        return response_get

