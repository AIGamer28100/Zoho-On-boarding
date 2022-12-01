from __future__ import annotations


class InputCheck:
    def __init__(self, function):
        self.function = function

    def __call__(self, *params):
        print("Inside decorator __call__ method\n", "-" * 100, end="\n\n")
        print(*params)
        if any([not isinstance(i, int) for i in params]):
            raise TypeError("Non integer value's are not accepted!!!")
        else:
            return self.function(*params)


@InputCheck
def add(a, b):
    return a + b


if __name__ == "__main__":
    add(1, 2)
