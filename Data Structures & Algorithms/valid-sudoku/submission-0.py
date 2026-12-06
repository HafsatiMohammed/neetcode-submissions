from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen_col = defaultdict(set)
        seen_row = defaultdict(set)
        seen_square = defaultdict(set)

        ROW, COL = len(board), len(board[0])

        for i in range(ROW):
            for j in range(COL):
                value = board[i][j]
                if value == ".":
                    continue
                if value in seen_row[i]:
                    return False
                if value in seen_col[j]:
                    return False
                if value in seen_square[(i//3, j//3 )]:
                    return False
                
                seen_col[j].add(value)
                seen_row[i].add(value)
                seen_square[(i//3, j//3 )].add(value)
        return True 

                
        

        