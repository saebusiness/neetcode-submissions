class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_sort(lo, hi):
            if lo >= hi:
                return
            
            mid = (lo + hi) // 2
            merge_sort(lo, mid)
            merge_sort(mid + 1, hi)

            merged = []
            i, j = lo, mid + 1
            while i <= mid and j <= hi:
                if nums[i] <= nums[j]:
                    merged.append(nums[i])
                    i += 1
                else:
                    merged.append(nums[j])
                    j += 1
            
            merged.extend(nums[i: mid + 1])
            merged.extend(nums[j: hi + 1])
            nums[lo:hi + 1] = merged
        
        merge_sort(0, len(nums) - 1)
        return nums