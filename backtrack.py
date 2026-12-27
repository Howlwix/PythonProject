def backtrack(maze,row,col,visited):
    rows = len(maze)
    cols = len(maze[0])
    if row < 0 or row >= rows or col < 0 or col >= cols:
        return False

    if maze[row][col] == 1:
        return False

    if visited[row][col]:
        return False

    if maze[row][col] == "E":
        print("found exit")
        return True

    visited[row][col] = True

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1)
    ]

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc
maze = [["S",0,1 ,0, 0],
        [0  ,0,1 ,0, 0],
        [0  ,0,1 ,0, 0],
        [1  ,0,0 ,1, 0],
        [0  ,1,0 ,0,"E"]]