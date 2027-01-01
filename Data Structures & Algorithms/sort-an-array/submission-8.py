class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def heapify(arr, n, par):

            left = 2 * par + 1
            right = 2 * par + 2
            top = par

            if left < n and arr[left] > arr[top]:
                top = left
            if right < n and arr[right] > arr[top]:
                top = right
            
            if par != top:
                arr[par], arr[top] = arr[top], arr[par]
                heapify(arr, n, top)
        
        def heapsort(arr):
            n = len(arr)

            for i in range(n // 2 - 1, -1, -1):
                heapify(arr, n, i)
            for j in range(n-1,0,-1):
                arr[0], arr[j] = arr[j], arr[0]
                heapify(arr,j,0)
        
        heapsort(nums)
        return nums