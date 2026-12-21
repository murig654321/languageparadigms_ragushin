from operator import itemgetter


class Program:

    def __init__(self, id, title, size, comp_id):
        self.id = id
        self.title = title
        self.size = size
        self.comp_id = comp_id


class Comp:

    def __init__(self, id, name):
        self.id = id
        self.name = name


class ProgramComp:

    def __init__(self, comp_id, prog_id):
        self.comp_id = comp_id
        self.prog_id = prog_id


comps = [
    Comp(1, "ПК-Лабораторный 1"),
    Comp(2, "Сервер Разработки"),
    Comp(3, "Административный ПК"),
]

progs = [
    Program(1, "Adobe Photoshop", 3500, 1),
    Program(2, "AutoCAD", 5000, 1),
    Program(3, "Antivirus Kaspersky", 800, 2),
    Program(4, "Blender 3D", 1200, 2),
    Program(5, "Archiver WinRAR", 10, 3),
]

progs_comps = [
    ProgramComp(1, 1),
    ProgramComp(1, 2),
    ProgramComp(2, 3),
    ProgramComp(2, 4),
    ProgramComp(3, 5),
    ProgramComp(3, 1),
]


def get_one_to_many(comps_list, progs_list):
    return [
        (p.title, p.size, c.name)
        for c in comps_list
        for p in progs_list
        if p.comp_id == c.id
    ]


def get_many_to_many(comps_list, progs_list, progs_comps_list):
    many_to_many_temp = [
        (c.name, pc.comp_id, pc.prog_id)
        for c in comps_list
        for pc in progs_comps_list
        if c.id == pc.comp_id
    ]

    return [
        (p.title, p.size, comp_name)
        for comp_name, comp_id, prog_id in many_to_many_temp
        for p in progs_list
        if p.id == prog_id
    ]


def task_v1(one_to_many):
    return [
        (p_title, comp_name)
        for p_title, _, comp_name in one_to_many
        if p_title.startswith("A") or p_title.startswith("А")
    ]


def task_v2(comps_list, one_to_many):
    res_v2_unsorted = []
    for c in comps_list:
        c_progs = list(filter(lambda item: item[2] == c.name, one_to_many))
        if len(c_progs) > 0:
            c_sizes = [size for _, size, _ in c_progs]
            min_size = min(c_sizes)
            res_v2_unsorted.append((c.name, min_size))

    return sorted(res_v2_unsorted, key=itemgetter(1))


def task_v3(many_to_many):
    return sorted(many_to_many, key=itemgetter(0))


def main():
    one_to_many = get_one_to_many(comps, progs)
    many_to_many = get_many_to_many(comps, progs, progs_comps)

    print("Задание В1:")
    print(task_v1(one_to_many))

    print("\nЗадание В2:")
    print(task_v2(comps, one_to_many))

    print("\nЗадание В3:")
    print(task_v3(many_to_many))


if __name__ == "__main__":
    main()