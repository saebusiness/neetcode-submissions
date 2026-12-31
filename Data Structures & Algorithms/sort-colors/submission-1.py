class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        def heapify(arr, n, parent):

            left = 2 * parent + 1
            right = 2 * parent + 2
            top = parent

            if left < n and arr[left] > arr[top]:
                top = left
            if right < n and arr[right] > arr[top]:
                top = right
            
            if parent != top:
                arr[parent], arr[top] = arr[top], arr[parent]
                heapify(arr, n, top)
        
        def heapsort(arr):
            n = len(arr)

            for i in range(n // 2 - 1, -1, -1):
                heapify(arr, n, i)
            
            for j in range(n - 1, 0, -1):
                arr[0], arr[j] = arr[j], arr[0]
                heapify(arr,j, 0)
        
        heapsort(nums)
        
        