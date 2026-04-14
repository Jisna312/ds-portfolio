class Solution(object):
    def strStr(self, haystack, needle):

        if not needle:
            return 0

        # Step 1: Build LPS array
        lps = [0] * len(needle)
        length = 0
        i = 1

        while i < len(needle):
            if needle[i] == needle[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1

        # Step 2: Search using LPS
        i = 0  # haystack pointer
        j = 0  # needle pointer

        while i < len(haystack):
            if haystack[i] == needle[j]:
                i += 1
                j += 1

            if j == len(needle):
                return i - j

            elif i < len(haystack) and haystack[i] != needle[j]:
                if j != 0:
                    j = lps[j - 1]   # 🔥 key optimization
                else:
                    i += 1

        return -1