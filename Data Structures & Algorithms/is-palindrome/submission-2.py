class Solution:

    def isPalindrome(self, s: str) -> bool:
        # Initialize two pointers at the start and end of the string
        left = 0
        right = len(s) - 1

        # Move pointers inward until they cross
        while left < right:
            # Skip any non-alphanumeric characters from the left side,
            # while making sure `left` stays within `right`
            while left < right and not self._is_alnum(s[left]):
                left += 1

            # Skip any non-alphanumeric characters from the right side,
            # while making sure `right` stays above `left`
            while left < right and not self._is_alnum(s[right]):
                right -= 1

            # Compare lowercase versions of both alphanumeric characters.
            # If they differ, `s` is not a palindrome.
            if s[left].lower() != s[right].lower():
                return False

            # Move both pointers inward to check the next pair
            left += 1
            right -= 1

        # All valid character pairs matched
        return True

    def _is_alnum(self, c: str) -> bool:
        # Check ASCII ranges directly for letters ('A'-'Z', 'a'-'z') and digits ('0'-'9')
        # Note: Python's built-in `c.isalnum()` also works, and ASCII checks are crystal clear
        # when working with printable ASCII strings.
        return (
            ("a" <= c <= "z")
            or ("A" <= c <= "Z")
            or ("0" <= c <= "9")
        )