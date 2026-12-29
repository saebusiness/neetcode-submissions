class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) - 1

        while l <= r:
            mid = (l+r) // 2

            if target < matrix[mid][0]:
                r = mid - 1
            elif target > matrix[mid][-1]:
                l = mid + 1
            else:
                l1 = 0
                r1 = len(matrix[mid]) - 1

                while l1 <= r1:
                    midder = (l1 + r1) // 2
                    if matrix[mid][midder] == target:
                        return True
                    elif target < matrix[mid][midder]:
                        r1 = midder - 1
                    else:
                        l1 = midder + 1
                return False 
            
            
        return False