"""
Custom Env for RL
"""

"""
S: Start
X: Empty
G: Goal
W: Wall

One S, one G
[
    [
        "S", "X", "X", "W", "X"
    ],
    [
        "X", "W", "X", "W", "X"
    ],
    [
        "X", "X", "X", "X", "X"
    ],
    [
        "W", "X", "W", "X", "X"
    ],
    [
        "X", "X", "X", "X", "G"
    ]
]

Action: W, A, S, D
"""

from collections import deque


class GridWorld:

    def __init__(self, size=5, custom_board=None):
        if custom_board is not None:
            if self._valid_board(custom_board):
                self.board = custom_board
            else:
                raise ValueError("Invalid board")
        else:
            self.board = self._generate_board(size)
        self.size = size if custom_board is None else len(custom_board)
        self.start = self._find_start()
        self.end = self._find_end()
        self.position = self.start

    def reset(self):
        self.position = self.start
        return self.position, {}

    def get_valid_actions(self):
        i, j = self.position
        actions = set(["W", "S", "A", "D"])
        if i == 0:
            actions.remove("W")
        if j == 0:
            actions.remove("A")
        if i == self.size - 1:
            actions.remove("S")
        if j == self.size - 1:
            actions.remove("D")
        return list(actions)
    
    def step(self, action):
        if action not in self.get_valid_actions():
            raise ValueError("Invalid Action")
        new_position = None
        if action == "W":
            new_position = (self.position[0] - 1, self.position)
        elif action == "A":
            new_position = (self.position[0], self.position[1] - 1)
        elif action == "S":
            new_position = (self.position[0] + 1, self.position[1])
        else:
            new_position = (self.position[0], self.position[1] + 1)
    
        if self.board[new_position[0]][new_position[1]] == "W":
            return -5
        elif self.board[new_position[0]][new_position[1]] == "G":
            return 10
        else:
            return -1
        
    def _find_start(self):
        for i in self.size:
            for j in self.size:
                if self.board[i][j] == "S":
                    return  (i, j)
    
    def _find_end(self):
        for i in self.size:
            for j in self.size:
                if self.board[i][j] == "G":
                    return  (i, j)
    
    def _valid_board(self, board):
        if not board or not board[0]:
            return False

        rows = len(board)
        cols = len(board[0])

        # Check rectangular / square board
        if rows != cols:
            return False

        for row in board:
            if len(row) != cols:
                return False

        start = None
        goal = None

        valid_cells = {"S", "X", "G", "W"}

        for r in range(rows):
            for c in range(cols):
                cell = board[r][c]

                if cell not in valid_cells:
                    return False

                if cell == "S":
                    if start is not None:
                        raise ValueError("More than one start")
                    start = (r, c)

                elif cell == "G":
                    if goal is not None:
                        raise ValueError("More than one goal")
                    goal = (r, c)

        if start is None:
            raise ValueError("No start position")

        if goal is None:
            raise ValueError("No goal position")

        # BFS path check
        queue = deque([start])
        visited = {start}

        directions = [
            (-1, 0),  # up
            (1, 0),   # down
            (0, -1),  # left
            (0, 1),   # right
        ]

        while queue:
            r, c = queue.popleft()

            if (r, c) == goal:
                return True

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and (nr, nc) not in visited
                    and board[nr][nc] != "W"
                ):
                    visited.add((nr, nc))
                    queue.append((nr, nc))

        return False

    def _generate_board(self, size): 
        board = [ ["X" for i in size] for j in size ]
        board[0][0] = "S"
        board[size - 1][size - 1] = "G"