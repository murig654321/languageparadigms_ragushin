import unittest

from main import (
    Comp,
    Program,
    ProgramComp,
    get_many_to_many,
    get_one_to_many,
    task_v1,
    task_v2,
    task_v3,
)


class TestRK2(unittest.TestCase):

    def setUp(self):
        self.comps = [
            Comp(1, "ПК-Лабораторный 1"),
            Comp(2, "Сервер Разработки"),
            Comp(3, "Административный ПК"),
        ]

        self.progs = [
            Program(1, "Adobe Photoshop", 3500, 1),
            Program(2, "AutoCAD", 5000, 1),
            Program(3, "Antivirus Kaspersky", 800, 2),
            Program(4, "Blender 3D", 1200, 2),
            Program(5, "Archiver WinRAR", 10, 3),
        ]

        self.progs_comps = [
            ProgramComp(1, 1),
            ProgramComp(1, 2),
            ProgramComp(2, 3),
            ProgramComp(2, 4),
            ProgramComp(3, 5),
            ProgramComp(3, 1),
        ]

        self.one_to_many = get_one_to_many(self.comps, self.progs)
        self.many_to_many = get_many_to_many(
            self.comps, self.progs, self.progs_comps
        )

    def test_task_v1(self):
        expected = [
            ("Adobe Photoshop", "ПК-Лабораторный 1"),
            ("AutoCAD", "ПК-Лабораторный 1"),
            ("Antivirus Kaspersky", "Сервер Разработки"),
            ("Archiver WinRAR", "Административный ПК"),
        ]
        self.assertEqual(task_v1(self.one_to_many), expected)

    def test_task_v2(self):
        expected = [
            ("Административный ПК", 10),
            ("Сервер Разработки", 800),
            ("ПК-Лабораторный 1", 3500),
        ]
        self.assertEqual(task_v2(self.comps, self.one_to_many), expected)

    def test_task_v3(self):
        expected = [
            ("Adobe Photoshop", 3500, "ПК-Лабораторный 1"),
            ("Adobe Photoshop", 3500, "Административный ПК"),
            ("Antivirus Kaspersky", 800, "Сервер Разработки"),
            ("Archiver WinRAR", 10, "Административный ПК"),
            ("AutoCAD", 5000, "ПК-Лабораторный 1"),
            ("Blender 3D", 1200, "Сервер Разработки"),
        ]
        self.assertEqual(task_v3(self.many_to_many), expected)


if __name__ == "__main__":
    unittest.main()