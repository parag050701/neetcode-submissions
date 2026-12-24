from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        box = defaultdict(set)
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue
                if val in rows[r]:
                    return False
                rows[r].add(val)
                if val in columns[c]:
                    return False
                columns[c].add(val)

                box_row = r//3
                box_col = c//3
                if val in box[box_row, box_col]:
                    return False
                box[box_row, box_col].add(val)
        return True
                

            