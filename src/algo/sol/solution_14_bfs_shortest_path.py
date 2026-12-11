from collections import deque


def shortest_path_length(
    graph: dict[int, list[int]], start: int, target: int
) -> int:
    if start == target:
        return 0

    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        node, distance = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor in visited:
                continue
            if neighbor == target:
                return distance + 1
            visited.add(neighbor)
            queue.append((neighbor, distance + 1))

    return -1


if __name__ == "__main__":
    adjacency = {
        1: [2, 3],
        2: [1, 4],
        3: [1, 4],
        4: [2, 3, 5],
        5: [4],
        6: [],
    }
    assert shortest_path_length(adjacency, 1, 5) == 3
    assert shortest_path_length(adjacency, 1, 6) == -1
    assert shortest_path_length(adjacency, 3, 3) == 0
