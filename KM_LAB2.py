import re
from urllib.request import urlopen, Request
from html.parser import HTMLParser

pattern = re.compile(r'\b(?:0[1-9]|[12][0-9]|3[01])\.(?:0[1-9]|1[0-2])\.\d{4}\b')

class TextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
    def handle_data(self, data):
        self.text.append(data)

def find_dates(text):
    dates = re.findall(pattern, text)
    correct_dates = []
    for date in dates:
        day, month, year = date.split('.')
        day = int(day)
        month = int(month)
        year = int(year)
        if month == 2:
            if year % 4 == 0: max_day = 29
            else: max_day = 28
        elif month == 4 or month == 6 or month == 9 or month == 11: max_day = 30
        else: max_day = 31
        if day <= max_day:
            if day >= 1 and month >=1 and year >= 1: correct_dates.append(date)
    return correct_dates

def user_searching():
    text = input("\nВведите строку: ")
    dates = find_dates(text)
    if dates: print("Найденные даты: ", dates)
    else: print("Даты не найдены")
    
def url_searching():
    url = input("Введите URL страницы: ")
    try:
        request = Request(url, headers={'User-Agent':'DateFinder/1.0'})
        with urlopen(request, timeout = 10) as u:
            html = u.read().decode("UTF-8", errors="ignore")
        parser = TextParser()
        parser.feed(html)
        text = ' '.join(parser.text)
        dates = find_dates(text)
        if dates:
            print("Найденные даты:\n")
            for date in dates: print(date)
        else: print("Даты не найдены")
    
    except Exception as e:
        print("Ошибка при загрузке страницы: ", e)
        
def file_searching():
    path = input("Введите путь к файлу: ")
    try:
        with open(path, 'r', encoding="UTF-8", errors="ignore") as f:
            text = f.read()
        dates = find_dates(text)
        if dates:
            print("Найденные даты:\n")
            for date in dates: print(date)
        else: print("Даты не найдены")
    except FileNotFoundError:
        print("Файл не найден")

def main():
    while True:
        print("Выберите режим поиска:"
              "\n1. Пользовательский ввод"
              "\n2. Поиск на веб-странице по URL"
              "\n3. Поиск в текстовом файле"
              "\n4. Завершить программу")
        choice = int(input())
        if choice == 1: user_searching()
        elif choice == 2: url_searching()
        elif choice == 3: file_searching()
        elif choice == 4: break
        else: print("Такого выбора нет.")

if __name__ == "__main__": main()
