class Solution:

    def longestConsecutive(self, nums: List[int]) -> int:
        # Put all numbers into a set for O(1) average lookup time
        # and to automatically ignore duplicate numbers.
        num_set = set(nums)
        longest = 0

        # Iterate over unique numbers in the set (avoids redundant work on duplicates)
        for num in num_set:
            # Check if `num` is the START of a consecutive sequence.
            # If `num - 1` exists in the set, then `num` is in the middle or end
            # of a sequence that starts earlier—skip it so we don't recount.
            if (num - 1) not in num_set:
                current = num
                length = 1

                # Expand forward as long as the next consecutive integer exists
                while (current + 1) in num_set:
                    current += 1
                    length += 1

                # Track the maximum sequence length found so far
                longest = max(longest, length)

        return longest