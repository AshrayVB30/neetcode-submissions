class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Step 1: Find out how many elements are in the original list.
        # We need this length 'n' to know where the second copy should start.
        n = len(nums)

        # Step 2: Pre-allocate a result list with twice the space (2 * n).
        # Filling it with 0s reserves all the slots we need upfront.
        ans = [0] * (2 * n)

        # Step 3: Walk through the original list from the first index (0) to the last (n - 1).
        for i in range(n):
            # Grab the current number so the code reads clearly
            current_num = nums[i]

            # Place it in the first half of the result list
            ans[i] = current_num

            # Place the exact same number in the second half, shifted forward by 'n'
            ans[i + n] = current_num

        # Step 4: Return the finished concatenated list
        return ans