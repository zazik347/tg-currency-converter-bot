import json

def get_money(response: bytes):
    """
    Принимает ответ от сервера. Возвращает из словаря
    значения текущего курса.
    : param response_text : bytes ответ от сервера,
    : return numder_data : float Возвращает значените текущего курса
    """
    data = json.loads(response)
    numder_data = data['Cur_OfficialRate']
    return numder_data
