from operator import itemgetter


class Kaf:
    """Кафедра"""
    def __init__(self, id, name, budget, fac_id):
        self.id = id
        self.name = name
        self.budget = budget  # Количественный признак (бюджет / кол-во сотрудников)
        self.fac_id = fac_id


class Fac:
    """Факультет"""
    def __init__(self, id, name):
        self.id = id
        self.name = name


class KafFac:
    """Связь многие-ко-многим между факультетами и кафедрами"""
    def __init__(self, fac_id, kaf_id):
        self.fac_id = fac_id
        self.kaf_id = kaf_id


def get_one_to_many(facs, kafs):
    """Формирование соединения один-ко-многим"""
    return [
        (k.name, k.budget, f.name)
        for f in facs
        for k in kafs
        if k.fac_id == f.id
    ]


def get_many_to_many(facs, kafs, kafs_facs):
    """Формирование соединения многие-ко-многим"""
    many_to_many_temp = [
        (f.name, kf.fac_id, kf.kaf_id)
        for f in facs
        for kf in kafs_facs
        if f.id == kf.fac_id
    ]
    return [
        (k.name, k.budget, fac_name)
        for fac_name, fac_id, kaf_id in many_to_many_temp
        for k in kafs
        if k.id == kaf_id
    ]


def task_b1(one_to_many):
    """
    Запрос В1: Список всех кафедр, название которых начинается с буквы «А»,
    и названия их факультетов.
    """
    return [
        (k_name, f_name)
        for k_name, _, f_name in one_to_many
        if k_name.startswith('А')
    ]


def task_b2(facs, one_to_many):
    """
    Запрос В2: Список факультетов с минимальным количественным признаком
    кафедр на каждом, отсортированный по минимальному значению.
    """
    res_unsorted = []
    for f in facs:
        f_kafs = list(filter(lambda i: i[2] == f.name, one_to_many))
        if len(f_kafs) > 0:
            f_budgets = [budget for _, budget, _ in f_kafs]
            res_unsorted.append((f.name, min(f_budgets)))
    return sorted(res_unsorted, key=itemgetter(1))


def task_b3(many_to_many):
    """
    Запрос В3: Список всех связанных кафедр и факультетов (многие-ко-многим),
    отсортированный по кафедрам.
    """
    return sorted(many_to_many, key=itemgetter(0))


def main():
    facs = [
        Fac(1, 'Информатика и системы управления'),
        Fac(2, 'Фундаментальные науки'),
        Fac(3, 'Радиоэлектроника и лазерная техника'),
        Fac(11, 'Аэрокосмический факультет'),
    ]

    kafs = [
        Kaf(1, 'Автоматизированные системы управления', 75000, 1),
        Kaf(2, 'Аналитическая химия', 35000, 2),
        Kaf(3, 'Высшая математика', 60000, 2),
        Kaf(4, 'Информационные системы', 45000, 1),
        Kaf(5, 'Физика', 50000, 2),
    ]

    kafs_facs = [
        KafFac(1, 1),
        KafFac(2, 2),
        KafFac(2, 3),
        KafFac(1, 4),
        KafFac(2, 5),
        KafFac(11, 1),
        KafFac(11, 4),
    ]

    one_to_many = get_one_to_many(facs, kafs)
    many_to_many = get_many_to_many(facs, kafs, kafs_facs)

    print('Задание В1')
    print(task_b1(one_to_many))

    print('\nЗадание В2')
    print(task_b2(facs, one_to_many))

    print('\nЗадание В3')
    print(task_b3(many_to_many))


if __name__ == '__main__':
    main()
