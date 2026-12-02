
def parse(data):
    return data.strip()


def first_star(data):
    program = parse(data)
    waypoints = "roygbvroygbv"
    steps = 0
    prev_ = "r"
    for next_ in program:
        prev_i = waypoints.index(prev_) + 1
        next_i = waypoints[prev_i:].index(next_) + 1
        steps += next_i
        prev_ = next_
    return steps


def second_star(data):
    program = parse(data)
    order = "rvbgyo"
    rearranged = "".join(sorted(program, key=order.index))
    return first_star(rearranged)


if __name__ == "__main__":
    with open(f"data/2026/02.txt", "r") as f:
        data = f.read()
        # data = """roygbvroygbvroygbv"""

    print(first_star(data))
    print(second_star(data))