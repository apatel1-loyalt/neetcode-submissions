class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Dp solution 
        pre_row = [1] * n 

        for _ in range(m-1):
            col_index = n-2
            curr_row = [1] * n
            while col_index >= 0:
                curr_row[col_index] = curr_row[col_index+1] + pre_row[col_index]
                col_index -= 1

            pre_row = curr_row
        
        # We return first member as we go from bottom up solution
        return pre_row[0]
        
        