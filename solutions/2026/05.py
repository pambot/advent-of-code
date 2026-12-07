import itertools


def parse(data):
    return data.strip("\n").split()


def get_next_num(button, num):
    if button == "[9]":
        num = num * 10 + 9
    elif button == "[8]":
        num = num * 10 + 8
    elif button == "[*6]":
        num = num * 6
    elif button == "[*7]":
        num = num * 7
    elif button == "[/2]":
        num = num // 2
    elif button == "[1->9]":
        num = int(str(num).replace("1", "9"))
    elif button == "[0->5]":
        num = int(str(num).replace("0", "5"))
    elif button == "[oct]":
        num = int(oct(num)[2:])
    elif button == "[bksp]":
        num = num // 10
    return num


def first_star(data):
    buttons = parse(data)
    instructions = [p for r in (1, 2, 3) for p in itertools.product(buttons, repeat=r)]
    nums = set()
    for seq in instructions:
        num = 0
        for button in seq:
            num = get_next_num(button, num)
        nums.add(num)
    return sum(nums)


def second_star(data):
    buttons = parse(data)
    paths = [((button, ), get_next_num(button, 0)) for button in buttons]
    seen = {(button, get_next_num(button, 0)) for button in buttons}

    while paths:
        p, n = paths.pop()
        for b in buttons:
            next_n = get_next_num(b, n)
            next_p = p + (b,)
            if next_n < 10000 and (b, next_n) not in seen:
                paths.append((next_p, next_n))
                seen.add((b, next_n))

    return sum({s[1] for s in seen})


if __name__ == "__main__":
    with open(f"data/2026/05.txt", "r") as f:
        data = f.read()
        #         data = """

        # """

    print(first_star(data))
    print(second_star(data))