class Solution:

    def isValid(self, s: str) -> bool:
        # Stack to keep track of unmatched opening brackets in order.
        # The last opened bracket sits at the end (top) of the list.
        stack = []

        # Map each closing bracket to its corresponding opening bracket.
        # Looking up by closing bracket keeps matching checks concise and readable.
        close_to_open = {
            ")": "(",
            "}": "{",
            "]": "[",
        }

        # Scan each character in the string from left to right
        for c in s:
            if c in close_to_open:
                # `c` is a closing bracket.
                # It is valid only if:
                # 1. `stack` is non-empty (there is an open bracket available), AND
                # 2. The top of the stack (`stack[-1]`) matches `close_to_open[c]`.
                if stack and stack[-1] == close_to_open[c]:
                    stack.pop()  # Matched pair closed cleanly; remove the opener
                else:
                    return False  # Mismatched type or closing with no open bracket
            else:
                # `c` is an opening bracket ('(', '{', or '['); push onto stack
                stack.append(c)

        # If `stack` is empty, every opening bracket was properly closed in order.
        # If any brackets remain on `stack`, they were never closed -> return False.
        return len(stack) == 0