class Solution(object):
    def searchRange(self, nums, target):

        def findFirst():
            low = 0
            high = len(nums)

            while low < high:
                mid = low + (high - low) // 2

                if nums[mid] >= target:
                    high = mid
                else:
                    low = mid + 1

            return low

        def findLast():
            low = 0
            high = len(nums)

            while low < high:
                mid = low + (high - low) // 2

                if nums[mid] > target:
                    high = mid
                else:
                    low = mid + 1

            return low - 1

        first = findFirst()

        # Target does not exist
        if first == len(nums) or nums[first] != target:
            return [-1, -1]

        last = findLast()

        return [first, last]

        