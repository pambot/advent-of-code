from collections import defaultdict
from functools import reduce


def parse(data):
    return list(map(int, data.splitlines()))


def first_star(data):
    nums = parse(data)
    count = defaultdict(int)
    for n in nums:
        count[n] += 1
    
    sort_count = sorted(count.items(), key=lambda item: item[1], reverse=True)
    top_3 = [s[0] for s in sort_count[:3]]
    return reduce(lambda x, y: x * y, top_3)


def second_star(data):
    nums = parse(data)
    count = defaultdict(int)
    for n in nums:
        count[n] += 1
    
    sort_count = sorted(count.items(), key=lambda item: item[1])
    top_3 = [s[0] for s in sort_count[:3]]
    return reduce(lambda x, y: x * y, top_3)


if __name__ == "__main__":
    with open(f"data/2026/01.txt", "r") as f:
        data = f.read()
        #         data = """57
        # 57
        # 55
        # 57
        # 76
        # 78
        # 57
        # 45
        # 43
        # 78
        # 43
        # 76
        # 43
        # 78
        # 57
        # 45
        # 57
        # 76
        # 43
        # 43
        # 76
        # """

    print(first_star(data))
    print(second_star(data))
