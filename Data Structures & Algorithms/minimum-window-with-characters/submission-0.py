class Solution:
    def minWindow(self, s: str, t: str) -> str:

        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        window = {}
        have = 0
        needCount = len(need)

        left = 0
        res = ""
        resLen = float("inf")

        for right in range(len(s)):

            c = s[right]
            window[c] = window.get(c, 0) + 1

            if c in need and window[c] == need[c]:
                have += 1

            while have == needCount:

                if (right - left + 1) < resLen:
                    res = s[left:right + 1]
                    resLen = right - left + 1

                window[s[left]] -= 1

                if s[left] in need and window[s[left]] < need[s[left]]:
                    have -= 1

                left += 1

        return res