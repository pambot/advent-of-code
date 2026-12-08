from functools import lru_cache
import sympy as sp


def parse(data):
    lines = data.strip().split("\n")
    instructions = list()
    for line in lines:
        instructions.append(process_coords(line))
    return instructions


def process_coords(line):
    items = line.split(" ")
    if "at" in line:
        return items[0], ("at", tuple(map(int, items[3].split(","))))
    elif "from" in line:
        return items[0], ("from", items[4], tuple(map(int, items[2].split(","))))
    elif "between" in line:
        return items[0], ("between", items[3], items[5])


def first_star(data):
    instructions = dict()
    for l in parse(data):
        instructions.update({l[0]: l[1]})
    
    @lru_cache(maxsize=None)
    def get_coords(node):
        t = instructions[node]
        if t[0] == "at":
            x, y = t[1]
            return x, y
        elif t[0] == "from":
            x, y = get_coords(t[1])
            dx, dy = t[2]
            return x + dx, y + dy
        elif t[0] == "between":
            x1, y1 = get_coords(t[1])
            x2, y2 = get_coords(t[2])
            return (x1 + x2) // 2, (y1 + y2) // 2

    shovel = get_coords("SHOVEL")
    return ",".join(map(str, shovel))


def second_star(data):
    instructions = parse(data)

    expressions = list()
    for s, t in instructions:
        if t[0] == "at":
            _, (x, y) = t
            expressions.append(f"{s}x - {x}")
            expressions.append(f"{s}y - {y}")
        
        if t[0] == "from":
            _, fn, (dx, dy) = t
            expressions.append(f"{fn}x + {dx} - {s}x")
            expressions.append(f"{fn}y + {dy} - {s}y")
        
        if t[0] == "between":
            _, n1, n2 = t
            expressions.append(f"({n1}x + {n2}x) / 2 - {s}x")
            expressions.append(f"({n1}y + {n2}y) / 2 - {s}y")


    equations = [sp.parse_expr(s) for s in expressions]
    variables = sorted(
        set().union(*(eq.free_symbols for eq in equations)),
        key=str,
    )

    solutions = sp.linsolve(equations, variables)
    solution = dict(zip(variables, next(iter(solutions))))

    result = list()
    for name in ("Xx", "Xy"):
        result.append(sp.simplify(solution[sp.Symbol(name)]))
    
    return ",".join(map(str, result))


if __name__ == "__main__":
    with open(f"data/2026/07.txt", "r") as f:
        data = f.read()
        #         data = """
        # A is at 10606,13707
        # B is +17,-161 from A
        # C is -91,+60 from D
        # E is at 10379,13888
        # G is +0,-0 from H
        # SHOVEL is between F and C
        # F is at 9960,13817
        # D is between E and B
        # """

    print(first_star(data))
    print(second_star(data))