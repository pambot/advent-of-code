
def parse(data):
    return data.strip().split("\n")


def find_trees(forest):
    trees = list()
    for r, row in enumerate(forest):
        for c, v in enumerate(row):
            if v == "#":
                trees.append((r, c))
    return set(trees)


def first_star(data):
    forest = parse(data)
    trees = find_trees(forest)

    squares = 0
    for r0, c0 in trees:
        for r1, c1 in trees:
            if r0 >= r1 or c0 >= c1:
                continue
            
            if (
                r1 - r0 == c1 - c0 
                and (r0, c1) in trees 
                and (r1, c0) in trees
            ):
                squares += 1

    return squares


def second_star(data):
    forest = parse(data)
    trees = find_trees(forest)

    squares = set()
    for r0, c0 in trees:
        for r1, c1 in trees:
            
            if r0 < r1 and c0 <= c1:
                rd = r1 - r0
                cd = c1 - c0

                r2 = r0 + cd
                c2 = c0 - rd
                r3 = r1 + cd
                c3 = c1 - rd

                if (r2, c2) in trees and (r3, c3) in trees:
                    squares.add(((r0, c0), (r1, c1), (r2, c2), (r3, c3)))

    return len(squares)


if __name__ == "__main__":
    with open(f"data/2026/03.txt", "r") as f:
        data = f.read()
        #         data = """
        # #######
        # #######
        # #######
        # #######
        # #######
        # #######
        # #######
        # """

    print(first_star(data))
    print(second_star(data))