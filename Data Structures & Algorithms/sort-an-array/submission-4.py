class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def heapify(arr, size, parent):

            left = 2 * parent + 1
            right = 2 * parent + 2
            top = parent

            if left < size and arr[left] > arr[top]:
                top = left
            if right < size and arr[right] > arr[top]:
                top = right
            
            if top != parent:
                arr[top], arr[parent] = arr[parent], arr[top]
                heapify(arr, size, top)

        def heapsort(arr):

            n = len(arr)

            for i in range(n // 2 - 1, -1, -1):
                heapify(arr, n, i)
            
            for j in range(n - 1, 0, -1):
                arr[j], arr[0] = arr[0], arr[j]
                heapify(arr, j, 0)
        
        heapsort(nums)
        return nums



            