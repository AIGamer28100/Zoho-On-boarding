from __future__ import annotations

from timeit import timeit

from memory_profiler import memory_usage
from memory_profiler import profile


@profile()
def yield_lines():
    file = open('text.txt')
    while True:
        try:
            line = file.readline()
            if not line:
                file.close()
                break
            yield line
        except Exception as e:
            print(e)
            file.close()
            raise StopIteration


@profile()
def print_lines():
    print('yield file')
    return [i for i in yield_lines()]


if __name__ == '__main__':
    print(f'Memory usage before: {memory_usage()}MB')
    print(
        '\n', timeit(
            setup='from yield_file import print_lines, yield_lines',
            stmt='print_lines()', number=1,
        ),
    )
    print('\n', '*'*100, end='\n\n')

    print(f'Memory usage after: {memory_usage()}MB')
