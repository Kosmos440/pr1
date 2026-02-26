from collections.abc import Callable, Iterable


def groupby[T, K](iterable: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    out_dict: dict[K, list[T]] = {}
    for element in iterable:
        k = key(element)
        out_dict.setdefault(k, []).append(element)
    return out_dict


print(groupby(["apple", "banana", "apricot"], key=lambda x: x[0]))


"""
n = [
    [1, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1],
    [0, 0, 0, 0, 0, 0]
]

gr = list()

for i in range(len(n)):
    for j in range(len(n[0])):
        if n[i][j] == 1:
            if [i - 1, j] in gr:
                gr[gr.index([i - 1, j])] = [i, j]
            elif [i, j - 1] in gr:
                gr[gr.index([i, j - 1])] = [i, j]
            else:
                gr.append([i, j])
print(len(gr))
"""
