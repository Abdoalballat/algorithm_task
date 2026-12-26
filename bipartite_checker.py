def check_bipartite(adj_list):
    num_nodes = len(adj_list)
    node_group = {}

    for start in range(num_nodes):
        if start in node_group:
            continue

        stack = [start]
        node_group[start] = 1

        while stack:
            current = stack.pop()
            next_group = -node_group[current]

            for nxt in adj_list[current]:
                if nxt not in node_group:
                    node_group[nxt] = next_group
                    stack.append(nxt)
                elif node_group[nxt] == node_group[current]:
                    return False

    return True


if __name__ == "__main__":
    sample_graph = [
        [1, 3],
        [0, 2],
        [1, 3],
        [0, 2],
    ]
    print(check_bipartite(sample_graph))