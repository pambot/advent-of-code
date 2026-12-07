import networkx as nx
import numpy as np
from collections import deque
from scipy.optimize import least_squares


def parse(data):
    edges = list()
    for d in data.strip().split("\n"):
        ds = d.split("-")
        fn = int(ds[0])
        tns = list(map(int, ds[1].split(",")))
        for tn in tns:
            edges.append((fn, tn))
    return nx.Graph(edges)


def dists_from_nodes(G, nodes):
    node_dists = dict()
    for start in nodes:
        dists = {start: 0}

        queue = deque([start])
        while queue:
            node = queue.popleft()
            for next_node in G.neighbors(node):
                if next_node not in dists:
                    queue.append(next_node)
                    dists[next_node] = dists[node] + 1
        
        node_dists[start] = dists
    return node_dists


def get_corners(G):
    return [node for node in G.nodes if len(list(G.neighbors(node))) == 2]


def first_star(data):
    G = parse(data)
    corners = get_corners(G)
    corner_dists = dists_from_nodes(G, corners)

    for node in G.nodes:
        dist_to_corner = list()
        for corner in corners:
            dist_to_corner.append(corner_dists[corner][node])
        
        if len(set(dist_to_corner)) == 1:
            return node


def candidate_xys(node, ref_xys, dists):
    candidates = list()
    for x in range(100):
        for y in range(100):
            eq1 = np.abs(x - ref_xys[1][0]) + np.abs(y - ref_xys[1][1]) - dists[1][node]
            eq2 = np.abs(x - ref_xys[2][0]) + np.abs(y - ref_xys[2][1]) - dists[2][node]
            eq3 = np.abs(x - ref_xys[3][0]) + np.abs(y - ref_xys[3][1]) - dists[3][node]
            if eq1 == eq2 == eq3 == 0:
                candidates.append((x, y))
    return candidates


def second_star(data):
    G = parse(data)
    ref_nodes = (1, 2, 3)
    ref_xys = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    dists = dists_from_nodes(G, ref_nodes)

    candidates = {
        node: set(candidate_xys(node, ref_xys, dists))
        for node in G.nodes
    }

    for ref in ref_nodes:
        candidates[ref] &= {tuple(ref_xys[ref])}

    changed = True
    while changed:
        changed = False

        for node in G.nodes:
            keep = set()

            for x, y in candidates[node]:
                adjacent_positions = {
                    (x - 1, y),
                    (x + 1, y),
                    (x, y - 1),
                    (x, y + 1),
                }

                if all(
                    adjacent_positions & candidates[neighbor]
                    for neighbor in G.neighbors(node)
                ):
                    keep.add((x, y))

            if keep != candidates[node]:
                candidates[node] = keep
                changed = True

    return ",".join(map(str, list(candidates[2026])[0]))


if __name__ == "__main__":
    with open(f"data/2026/06.txt", "r") as f:
        data = f.read()
        #         data = """
        # 7-8
        # 6-9,8
        # 1-4,6
        # 5-7,6,2
        # 9-2,4
        # 3-1
        # 8-3
        # """

    print(first_star(data))
    print(second_star(data))