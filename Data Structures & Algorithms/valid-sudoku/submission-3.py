class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        row_hash, col_hash, box_hash = defaultdict(set), defaultdict(set), defaultdict(set)

        rows, cols = len(board), len(board[0])

        for row in range(rows):
            for col in range(cols):
                
                box = (row//3, col//3)

                if board[row][col] == '.':
                    continue
                
                elif board[row][col] in row_hash[row]:
                    return False
                
                elif board[row][col] in col_hash[col]:
                    return False
                
                elif board[row][col] in box_hash[box]:
                    return False
                
                else:
                    row_hash[row].add(board[row][col])
                    col_hash[col].add(board[row][col])
                    box_hash[box].add(board[row][col])
        
        return True
