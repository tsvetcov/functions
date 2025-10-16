def get_hierarchy(data: list) -> dict:
    '''
    Получает иерархию департаментов
    '''
    hierarchy = {}
    num_of_staff = len(data[0])
    for i in range(num_of_staff):
        if data[1][i] not in hierarchy.keys():
            hierarchy[data[1][i]] = set()
            hierarchy[data[1][i]].add(data[2][i])
        elif data[2][i] not in hierarchy[data[1][i]]:
            hierarchy[data[1][i]].add(data[2][i])
    return hierarchy


def get_report(data: list) -> dict:
    '''
    Получает отчет
    '''
    num_of_staff = len(data[0])
    salaries = dict()
    for i in range(num_of_staff):
        if data[1][i] not in salaries.keys():
            salaries[data[1][i]] = []
            salaries[data[1][i]].append(float(data[5][i]))
        else:
            salaries[data[1][i]].append(float(data[5][i]))
    result = dict()
    for dep in salaries.keys():
        min_salary = min(salaries[dep])
        max_salary = max(salaries[dep])
        result[dep] = [len(salaries[dep]),
                       str(min_salary) +
                       ' - ' + str(max_salary),
                       sum(salaries[dep]) / len(salaries[dep])]
    return result


def print_hierarchy(data: list) -> None:
    '''
    Печатает иерархию департаментов
    '''
    hierarchy = get_hierarchy(data)
    for dep in hierarchy.keys():
        print(dep, end=': ')
        cur_dep = list(hierarchy[dep])
        num_of_subdeps = len(cur_dep)
        for i in range(num_of_subdeps):
            team = cur_dep[i]
            if i != num_of_subdeps - 1:
                print(team, end=', ')
            else:
                print(team)


def print_report(data: list) -> None:
    '''
    Печатает отчет
    '''
    report = get_report(data)
    for dep in report.keys():
        print(dep, end=': ')
        cur_dep = list(report[dep])
        for i in range(3):
            elem = cur_dep[i]
            if i != 2:
                print(elem, end=', ')
            else:
                print(elem)


def save_report(data: list) -> None:
    '''
    Сохраняет отчет в файл
    '''
    report_file = open('report.csv', 'w', encoding='UTF-8')
    report_file.write('Название департамента;'
                      'Численность сотрудников;'
                      'Вилка зарплат;Средняя зарплата\n')
    report = get_report(data)
    for dep in report.keys():
        print(dep, end=';', file=report_file)
        cur_dep = list(report[dep])
        for i in range(3):
            elem = cur_dep[i]
            if i != 2:
                print(elem, end=';', file=report_file)
            else:
                print(elem, end='\n', file=report_file)
    report_file.close()


def menu() -> int:
    '''
    Выводит меню и получает с консоли вариант
    '''
    print('Выберите один из тех вариантов:\n'
          '1. Вывести в понятном виде иерархию команд, т.е. департамент '
          'и все команды, которые входят в него\n'
          '2. Вывести сводный отчёт по департаментам: название, '
          'численность, "вилка" зарплат в виде мин – макс, среднюю зарплату\n'
          '3. Сохранить сводный отчёт из предыдущего пункта в виде csv-файла.')
    variant = int(input())
    assert variant in [1, 2, 3]
    return variant


def read_data(name_of_file: str) -> tuple:
    '''
    Читает файл с данными
    '''
    with open(name_of_file, 'r', encoding='UTF-8') as f:
        cur_file = f.read().split('\n')[:-1]
        head = cur_file[0].split(';')
        info = cur_file[1:]
    data_size = len(info[0].split(';'))
    data = [[] for i in range(data_size)]
    for line in info:
        cur_info = line.split(';')
        for i in range(data_size):
            data[i].append(cur_info[i])
    return data, head


if __name__ == '__main__':
    variant = menu()
    data, head = read_data('Corp_Summary.csv')
    if variant == 1:
        print_hierarchy(data)
    elif variant == 2:
        print_report(data)
    elif variant == 3:
        save_report(data)
