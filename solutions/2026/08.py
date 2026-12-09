from math import ceil, sqrt


def parse(data):
    lines = data.strip().split("\n")
    p = []
    for l in lines:
        p.append(l.split(" ")[-1])
    return (p[0], int(p[1]), int(p[2]))


def first_star(data):
    seed, start, length = parse(data)
    n = 0
    while len(seed) < start + length:
        letters = seed[n:2 * n + 1]
        seed = seed + letters[::-1]
        n += 1

    return seed[start - 1: start + length - 1]


def index_step(i, seed_len):
    if i <= seed_len:
        return 0

    k = i - seed_len
    return ceil((sqrt(1 + 8 * k) - 1) / 2)


def second_star(data):
    seed, start, length = parse(data)
    add = 100000000000000
    letters = []
    for i in range(add + start, add + start + length):
        while i > len(seed):
            n = index_step(i, len(seed))
            first = len(seed) + n * (n - 1) // 2 + 1
            off = i - first
            i = 2 * n - 1 - off

        letters.append(seed[i - 1])

    return "".join(letters)


if __name__ == "__main__":
    with open(f"data/2026/08.txt", "r") as f:
        data = f.read()
        #         data = """
        # Seed: abcde
        # Password start: 60
        # Password length: 8
        # """

    print(first_star(data))
    print(second_star(data))