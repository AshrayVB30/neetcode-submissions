class Solution:

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # Initialize the output array with 1s.
        # In the first pass, res[i] will store the product of all elements strictly to the LEFT of i.
        res = [1] * n

        # Step 1: Compute prefix products (left to right)
        prefix = 1
        for i in range(n):
            # Store product of elements before index `i`
            res[i] = prefix
            # Update `prefix` to include `nums[i]` for subsequent indices
            prefix *= nums[i]

        # Step 2: Compute suffix products (right to left) and multiply into `res`
        suffix = 1
        for i in range(n - 1, -1, -1):
            # Multiply existing left-product (`res[i]`) by right-product (`suffix`)
            # so `res[i]` becomes (product of elements left of i) * (product of elements right of i)
            res[i] *= suffix
            # Update `suffix` to include `nums[i]` as we move left
            suffix *= nums[i]

        return res