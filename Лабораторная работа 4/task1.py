# TODO решите задачу
import json
def task() -> float:
    with open('input.json', 'r', encoding='utf-8') as file:#открываем файл для чтения
        data=json.load(file)
    total_sum=0#считаем сумму произведений score и weight
    for item in data:
        total_sum+=item['score']*item['weight']#
    return round(total_sum, 3)#возвращаем результат округленный до 3 знаков после запятой


print(task())
