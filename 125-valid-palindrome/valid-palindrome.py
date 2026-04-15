
class Solution(object):
    

    def isPalindrome(self, s):
        l, r = 0, len(s) - 1

        while l < r:
            # move left pointer to valid alphanumeric
            while l < r and not s[l].isalnum():
                l += 1

            # move right pointer to valid alphanumeric
            while l < r and not s[r].isalnum():
                r -= 1

            # compare (case-insensitive)
            if s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1

        return True