class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Create a dictionary where the default value for any new key is an empty list.
        # Key: A 26-element tuple representing character counts (e.g., (1, 0, 0, ..., 1, ...))
        # Value: A list of original words that share that exact character count.
        res = defaultdict(list)

        # Iterate through every string in the input list
        for s in strs:
            # Initialize a list of 26 zeros, one slot for each lowercase English letter ('a' to 'z')
            count = [0] * 26

            # Count the frequency of each character in the current string
            for c in s:
                # ord(c) - ord('a') maps 'a' -> 0, 'b' -> 1, ..., 'z' -> 25.
                # Increment the count at that letter's corresponding index.
                count[ord(c) - ord("a")] += 1

            # Python lists are mutable and cannot be dictionary keys, so we convert `count` to a tuple.
            # All anagrams will produce the exact same tuple, grouping them under the same key.
            res[tuple(count)].append(s)

        # Extract and return only the grouped lists of anagrams (ignoring the tuple keys)
        return list(res.values())