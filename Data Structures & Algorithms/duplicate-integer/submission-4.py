class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # # Step 1: Keep a "seen so far" notepad using a hash set.
        # Sets support near-instant (O(1) average) membership checks.
        seen = set()
        # Step 2: Scan through the array one number at a time.
        for num in nums:
            # Step 3: Have we already encountered this value?
            if num in seen:
                return True 
            # Step 4: First time seeing it—record it for future checks.
            seen.add(num)
            # Step 5: Every number was unique.
        return False