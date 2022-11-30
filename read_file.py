from __future__ import annotations

from timeit import timeit

from memory_profiler import memory_usage
from memory_profiler import profile


@profile()
def print_file():
    print('whole file')
    file = open('text.txt')
    lines = file.readlines()
    file.close()
    return [i for i in lines]


if __name__ == '__main__':
    print(f'Memory usage before: {memory_usage()}MB')
    print(
        '\n', timeit(
            setup='from read_file import print_file',
            stmt='print_file()', number=1,
        ),
    )
    print('\n', '*'*100, end='\n\n')
    print(f'Memory usage after: {memory_usage()}MB')
