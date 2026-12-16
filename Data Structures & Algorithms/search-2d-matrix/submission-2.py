class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows = len(matrix)

        cols = len(matrix[0])

        left_row, right_row = 0, rows-1
        final_row = -1

        while left_row <= right_row:

            mid = (left_row + right_row) //2

            if matrix[mid][0]<= target and matrix[mid][cols-1]>= target:
                final_row = mid
                break
            
            elif matrix[mid][cols-1] < target:
                left_row = mid+1
            
            else:
                right_row = mid-1
        
        if final_row == -1:
            return False
        
        left_col, right_col = 0, cols-1

        while left_col <= right_col:

            mid = (left_col + right_col) // 2

            if matrix[final_row][mid] == target:
                return True
            
            elif matrix[final_row][mid] < target:
                left_col = mid+1
            else:
                right_col = mid-1
        
        return False
         
        