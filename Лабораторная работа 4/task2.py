# TODO импортировать необходимые молули
import json
import csv

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    data=[] # TODO считать содержимое csv файла
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csvfile:#открываем файл для чтения
        reader=csv.DictReader(csvfile)#создаем DictReader. он автоматически считает первую строку заголовками
        data=list(reader)
    # TODO Сериализовать в файл с отступами равными 4
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as jsonfile:#открываем для записи
        json.dump(data, jsonfile, ensure_ascii=False, indent=4)#позволяет корректно записывать русские буквы

if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
