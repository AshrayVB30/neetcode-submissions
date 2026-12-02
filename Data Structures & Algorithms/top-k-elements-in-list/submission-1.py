from collections import defaultdict
from typing import List


class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Count how many times each number appears in `nums`.
        # Key: number from `nums`, Value: frequency count.
        count = defaultdict(int)
        for num in nums:
            count[num] += 1

        # Step 2: Create frequency buckets up to `len(nums)`.
        # An element can appear at most `len(nums)` times, so index `i` represents
        # numbers that occur `i` times. Size is `len(nums) + 1` to include `len(nums)` as an index.
        freq = [[] for _ in range(len(nums) + 1)]
        for num, cnt in count.items():
            freq[cnt].append(num)

        # Step 3: Collect elements starting from the highest possible frequency down to 1.
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                # Stop as soon as we have collected `k` elements
                if len(res) == k:
                    return res

        return res