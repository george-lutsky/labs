from csv import reader
from unittest import defaultTestLoader


def restriction(line):
    return float(line[6].replace(',','.')) <= 200

#1
def counting_long_titles(table):
    count_long_titles = 0
    for line in table:
        if len(line[1]) > 30: #and restriction(line):
            count_long_titles += 1
    print(count_long_titles)


#2
def find_author(string, author_name):
    lower_case = string.lower()
    index = lower_case.find(author_name.lower())
    return index

def search(table, search_line):

    count = 0
    # output = open('result2.txt', 'w')

    for row in table:
        if (find_author(row[2], search_line) != -1) and restriction(row):
            count += 1
            print(f'BOOK TITLE: {row[1]} \nAUTHOR: {row[2]} \nPRICE: {row[6]}')
            # output.write(f'{row[0]}. S/n: {row[18]} - {row[2]}, цена {row[8]} руб.\n')

    if count == 0:
        print('Поиск не дал результатов')
    else:
        print(f'Найдено позиций: {count}')

    # output.close()

#3
def biblio_gen(table,size=20):
    from random import sample
    n = 9409#len(table)
    gen_list = sorted(sample(range(n), size))
    # print(gen_list)
    row_number = 0
    line_number = 1
    with open('biblio_generator.txt', 'w') as f:

        for row in table:
            if row_number in gen_list:
                f.write(f'{line_number}) AUTHOR: {row[2]} BOOK TITLE: {row[1]} PUBLICATION YEAR: {row[3]}\n')
                line_number += 1
            row_number += 1

#4
def xml_reader(filename='currency.xml'):
    import xml.dom.minidom as minidom

    xml_file = open(filename, 'r', encoding='cp1251')
    xml_data = xml_file.read()

    dom = minidom.parseString(xml_data)

    dom.normalize()
    elements = dom.getElementsByTagName('Valute')
    books_dict = {}

    for node in elements:
        for child in node.childNodes:
            if child in node.childNodes:
                if child.nodeType == 1:
                    if child.tagName == 'NumCode':
                        if child.firstChild.nodeType == 3:
                            numcode = child.firstChild.data
                    if child.tagName == 'CharCode':
                        if child.firstChild.nodeType == 3:
                            charcode = child.firstChild.data
        books_dict[numcode] = charcode
    for key in books_dict:
        print(f'NumCode: {key} \nCharCode: {books_dict[key]}')

    xml_file.close()

# доп

#все издания
def all_publishers(table):
    s = set()
    for line in table:
        s.add(line[4])
    print(*s,sep='\n')

# 20 самых популярных книг
def popular_books(table,size=20):
    d = {}
    books_list = []
    for line in table:
        if line[1] not in d:
            d[line[1]] = 0
        d[line[1]] += 1

    for title in d:
        books_list.append((d[title], title))
    books_list.sort(reverse=True)

    for book in  books_list[:size]:
        print(book[1])

with (open('books-en.csv', encoding='cp1251') as csv_file):
    table = reader(csv_file, delimiter=';')

    # 1
    # Вывести количество записей,
    # у которых в поле Название строка длиннее 30 символов.

    # counting_long_titles(table)

    # 2
    # Реализовать поиск книги по автору, использовать
    # ограничение на выдачу в зависимости от варианта.

    # search(table,'Robert Cowley')

    # 3
    # Реализовать генератор библиографических
    # ссылок вида < автор >.< название > - < год >
    # для 20 записей. Записи выбрать произвольно.
    # Список сохраняется как отдельный файл
    # текстового формата с нумерацией строк.

    # biblio_gen(table)

    # 4
    # Используя приложенный файл currency.xml,
    # выполнить следующее: Распарсить файл
    # и извлечь данные, согласно
    # варианту.Выполнить приведения
    # типов по необходимости.

    # xml_reader()

    # Доп задание
    # Вывести перечень всех тегов
    # без повторений(для books - en.csv - перечень
    # издательств без повторений).

    # all_publishers(table)

    # Самые популярные 20 книг.

    # popular_books(table)

