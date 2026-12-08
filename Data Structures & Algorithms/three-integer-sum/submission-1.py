class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Stores all unique triplets [nums[i], nums[left], nums[right]] that sum to 0
        res = []

        # Sort the array in ascending order so we can use two pointers
        # and easily skip duplicate values
        nums.sort()
        n = len(nums)

        # Fix the first element at index `i`.
        # Stop at `n - 2` because we need at least two elements after `i` for `left` and `right`
        for i in range(n - 2):
            # Skip duplicate values for `i` so we don't produce repeated triplets
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Since `nums` is sorted, if `nums[i] > 0`, all remaining elements are also > 0,
            # meaning their sum can never be 0
            if nums[i] > 0:
                break

            # Set up two pointers on the slice to the right of `i`
            left = i + 1
            right = n - 1
            # We want `nums[i] + nums[left] + nums[right] == 0`,
            # which is equivalent to `nums[left] + nums[right] == -nums[i]`
            target = -nums[i]

            while left < right:
                total = nums[left] + nums[right]

                if total < target:
                    # Current pair sum is too small; move `left` right to increase it
                    left += 1
                elif total > target:
                    # Current pair sum is too large; move `right` left to decrease it
                    right -= 1
                else:
                    # Found a valid triplet summing to 0
                    res.append([nums[i], nums[left], nums[right]])

                    # Move both pointers inward to look for other pairs for the same `nums[i]`
                    left += 1
                    right -= 1

                    # Skip duplicate values for `left` to avoid duplicate triplets
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate values for `right` to avoid duplicate triplets
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return res