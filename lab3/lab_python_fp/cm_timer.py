import time
import contextlib


class cm_timer_1:
    def __enter__(self):
        self.start_time = time.time()
        return self

    def __exit__(self, exp_type, exp_value, traceback):
        end_time = time.time()
        print('time:', end_time - self.start_time)


@contextlib.contextmanager
def cm_timer_2():
    start_time = time.time()
    yield
    end_time = time.time()
    print('time:', end_time - start_time)


if __name__ == '__main__':
    with cm_timer_1():
        time.sleep(1)

    with cm_timer_2():
        time.sleep(1)