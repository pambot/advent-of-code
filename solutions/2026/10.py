from collections import deque
from math import prod
import heapq


def parse(data):
    grids = [grid.split("\n") for grid in data.strip().split("\n\n")]

    robots = list()
    shelters = list()
    for grid in grids:
        grid_robots = list()
        grid_shelters = list()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "@":
                    grid_robots.append((r, c))
                elif grid[r][c] == "S":
                    grid_shelters.append((r, c))
        robots.append(tuple(grid_robots))
        shelters.append(tuple(grid_shelters))

    return grids, robots, shelters


def one_robot_travels(robot, grid):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    queue = deque([robot])
    parents = dict()
    parents[robot] = None
    while queue:
        sr, sc = queue.popleft()
        if grid[sr][sc] == "S":
            return parents, (sr, sc)

        neighbors = [(sr + dr, sc + dc) for dr, dc in directions if grid[sr + dr][sc + dc] in (".", "S", "@")]
        for nr, nc in neighbors:
            if (nr, nc) not in parents:
                parents[(nr, nc)] = (sr, sc)
                queue.append((nr, nc))


def heap_estimate(grid_robots, shortest_to_shelter):
    return max(shortest_to_shelter[pos] for pos in grid_robots)


def all_robots_travel(grid_robots, grid, shortest_to_shelter):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    heap = [
        (heap_estimate(grid_robots, shortest_to_shelter), 0, grid_robots)
    ]
    parents = dict()
    best_count = {grid_robots: 0}
    parents[grid_robots] = None
    while heap:
        _, count, curr_positions = heapq.heappop(heap)

        if count != best_count[curr_positions]:
            continue

        if all(grid[r][c] == "S" for r, c in curr_positions):
            return parents, curr_positions

        for dr, dc in directions:
            next_positions = list()
            moved = list()
            for pr, pc in curr_positions:
                if grid[pr + dr][pc + dc] in (".", "S", "@"):
                    next_positions.append((pr + dr, pc + dc))
                    moved.append(True)
                else:
                    next_positions.append((pr, pc))
                    moved.append(False)

            next_count = count + 1
            next_positions = tuple(next_positions)

            if any(moved) and next_count < best_count.get(next_positions, float("inf")):
                best_count[next_positions] = next_count
                parents[next_positions] = curr_positions

                priority = next_count + heap_estimate(next_positions, shortest_to_shelter)
                heapq.heappush(heap, (priority, next_count, next_positions))


def get_shortest_to_shelter(grid_shelters, grid):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    queue = deque(grid_shelters)
    distances = {pos: 0 for pos in grid_shelters}
    while queue:
        sr, sc = queue.popleft()

        neighbors = [(sr + dr, sc + dc) for dr, dc in directions if grid[sr + dr][sc + dc] in (".", "S", "@")]
        for nr, nc in neighbors:
            if (nr, nc) not in distances:
                distances[(nr, nc)] = distances[(sr, sc)] + 1
                queue.append((nr, nc))

    return distances


def first_star(data):
    grids, robots, shelters = parse(data)

    lengths = list()
    for grid_robots, grid in zip(robots, grids):
        length_to_shelter = 0
        for robot in grid_robots:
            parents, (sr, sc) = one_robot_travels(robot, grid)

            step = (sr, sc)
            path = [step]
            while parents[step] is not None:
                parent = parents[step]
                path.append(parent)
                step = parent

            length_to_shelter += len(path[:-1])

        lengths.append(length_to_shelter)

    return prod(lengths)


def second_star(data):
    grids, robots, shelters = parse(data)

    lengths = list()
    for grid_robots, grid_shelters, grid in zip(robots, shelters, grids):
        shortest_to_shelter = get_shortest_to_shelter(grid_shelters, grid)
        parents, final_positions = all_robots_travel(grid_robots, grid, shortest_to_shelter)

        path = [final_positions]
        while parents[final_positions] is not None:
            trace_back = parents[final_positions]
            path.append(trace_back)
            final_positions = trace_back

        lengths.append(len(path[:-1]))

    return prod(lengths)


if __name__ == "__main__":
    with open("data/2026/10.txt", "r") as f:
        data = f.read()
        #         data = """
        # ###################
        # #@#...#@....#@....#
        # #.#.#.#.###.#.#####
        # #...#.#.#.#.#.#...#
        # #.#####.#.#.#.#.#.#
        # #....S#...#S#...#S#
        # ###################

        # #########################
        # #@..#.#@....#@..#.#@....#
        # #.###.#.#####.#.#.#####.#
        # #.....#.#...#.#.#.#.#...#
        # #####.#.#.###.###.#.#.###
        # #....S#....S#....S#....S#
        # #########################

        # #########################
        # #@..#...#@....#.#@......#
        # #.#.#.#.#.#####.#.#.#####
        # #.#...#.#.#.....#.#.....#
        # #.#######.#.###.#.#####.#
        # #...#...#.#...#.#.#...#.#
        # #.#.#.###.###.#.#.###.#.#
        # #.#....S#.....#S#...#..S#
        # #########################
        # """

    print(first_star(data))
    print(second_star(data))