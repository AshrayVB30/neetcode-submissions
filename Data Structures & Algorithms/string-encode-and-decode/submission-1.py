from typing import List


class Solution:

    def encode(self, strs: List[str]) -> str:
        # Collect encoded chunks in a list first so building the final string is O(m)
        # instead of repeatedly concatenating immutable strings in O(m^2).
        parts = []

        for s in strs:
            # Prefix each string with its length and a '#' delimiter.
            # Example: "Hello" -> "5#Hello", "" -> "0#"
            # Even if `s` contains '#' or digits (like "3#abc"), the decoder knows
            # the exact length beforehand and reads `len(s)` characters directly.
            parts.append(f"{len(s)}#{s}")

        # Join all chunks into a single string to send over the network
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0  # Pointer tracking our current reading position in encoded string `s`

        while i < len(s):
            # Step 1: Find the '#' delimiter that marks the end of the length prefix.
            # Note: `len(s)` can have multiple digits (e.g., "12#..."), so scan until '#'.
            j = i
            while s[j] != "#":
                j += 1

            # Step 2: Parse the string length from the digits between `i` and `j`.
            length = int(s[i:j])

            # Step 3: Slice out the exact `length` characters right after '#'.
            # `j + 1` is the start of the actual string; `j + 1 + length` is the end.
            start = j + 1
            end = start + length
            res.append(s[start:end])

            # Step 4: Move `i` to the start of the next encoded segment.
            i = end

        return res