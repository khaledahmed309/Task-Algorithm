def locate_points(maze):
    start = None
    goal = None
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == 'S':
                start = (i, j)
            if maze[i][j] == 'E':
                goal = (i, j)

    return start, goal
def find_moves(maze, x, y):
    rows = len(maze)
    cols = len(maze[0])
    moves = []

    steps = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for dx, dy in steps:
        new_x = x + dx
        new_y = y + dy

        if 0 <= new_x < rows and 0 <= new_y < cols:
            if maze[new_x][new_y] != '#':
                moves.append((new_x, new_y))

    return moves
def build_path(previous, start, goal):
    path = []
    position = goal

    while position != start:
        path.append(position)
        position = previous.get(position)

        if position is None:
            return []

    path.append(start)
    return path[::-1]
def bfs_search(maze):
    start, goal = locate_points(maze)

    queue = [start]
    visited = set([start])
    previous = {}

    while len(queue) > 0:
        node = queue.pop(0)

        if node == goal:
            break

        for next_node in find_moves(maze, node[0], node[1]):
            if next_node not in visited:
                visited.add(next_node)
                previous[next_node] = node
                queue.append(next_node)

    result = build_path(previous, start, goal) if goal in previous or start == goal else []

    return result, len(visited)
def dfs_search(maze):
    start, goal = locate_points(maze)

    stack = [start]
    visited = set([start])
    previous = {}

    while stack:
        node = stack.pop()

        if node == goal:
            break

        for next_node in find_moves(maze, node[0], node[1]):
            if next_node not in visited:
                visited.add(next_node)
                previous[next_node] = node
                stack.append(next_node)

    result = build_path(previous, start, goal) if goal in previous or start == goal else []

    return result, len(visited)
example_maze = [
    "S..#",
    "##..",
    "...E"
]
bfs_result, bfs_count = bfs_search(example_maze)
dfs_result, dfs_count = dfs_search(example_maze)
print("BFS")
print(f"Path: {bfs_result}")
print(f"Moves: {len(bfs_result) - 1 if bfs_result else 0}")
print(f"Explored: {bfs_count}")
print("\nDFS")
print(f"Path: {dfs_result}")
print(f"Moves: {len(dfs_result) - 1 if dfs_result else 0}")
print(f"Explored: {dfs_count}")
