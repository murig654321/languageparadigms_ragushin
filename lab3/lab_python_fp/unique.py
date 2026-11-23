class Unique(object):
    def __init__(self, items, **kwargs):
        self.used_elements = set()
        self.items = iter(items)
        if 'ignore_case' in kwargs:
            self.ignore_case = kwargs['ignore_case']
        else:
            self.ignore_case = False

    def __next__(self):
        while True:
            current = next(self.items)
            if self.ignore_case and isinstance(current, str):
                check_value = current.lower()
            else:
                check_value = current

            if check_value not in self.used_elements:
                self.used_elements.add(check_value)
                return current

    def __iter__(self):
        return self


if __name__ == '__main__':
    data1 = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print(list(Unique(data1)))

    data2 = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(list(Unique(data2)))
    print(list(Unique(data2, ignore_case=True)))