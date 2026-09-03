class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenInRows = {i: [] for i in range(len(board))}
        seenInCols = {i: [] for i in range(len(board))}
        seenInBoxes = {i: [] for i in range(len(board))}
        validNums = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
        for i in range(len(board)):
            for j in range(len(board)):
                cell = board[i][j]
                if cell not in validNums:
                    return False
                if cell != ".":
                    boxIndex = ((i // 3) * 3) + (j // 3)
                    if cell in seenInRows[i] or cell in seenInCols[j] or cell in seenInBoxes[boxIndex]:
                        return False
                    else:
                        seenInRows[i].append(cell)
                        seenInCols[j].append(cell)
                        seenInBoxes[boxIndex].append(cell)
        return True