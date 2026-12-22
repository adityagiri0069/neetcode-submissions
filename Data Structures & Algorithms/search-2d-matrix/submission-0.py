class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        L, R = 0, len(matrix) - 1
        

        while L <= R:
            M = (L + R) // 2
            
            if target < matrix[M][0]:
                R = M - 1
            elif target > matrix[M][-1]:
                L = M + 1
            else: 
                a, z = 0, len(matrix[M]) - 1
                while a <= z:
                    md = (a + z) // 2
                    if target < matrix[M][md]:
                        z = md - 1
                    elif target > matrix[M][md]:
                        a = md + 1
                    else:
                        return True
                return False
        return False



