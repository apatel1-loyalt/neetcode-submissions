class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Dp solution 
        pre_row = [0 for _ in range(n)]

        row_index = m-1

        while row_index >= 0:
            col_index = n-1
            curr_row = [0 for _ in range(n)]
            while col_index >= 0:
                # if target
                if col_index == n-1 and row_index == m-1:
                    curr_row[col_index] = 1
                elif col_index == n-1:
                    curr_row[col_index] = pre_row[col_index] 
                else:
                    curr_row[col_index] = curr_row[col_index+1] + pre_row[col_index]

                col_index -= 1

            pre_row = curr_row
            print(curr_row)
            row_index -= 1

        
        # We return first member as we go from bottom up solution
        return pre_row[0]
        
        