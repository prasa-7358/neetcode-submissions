class Solution:
    def letterCombinations(self, digits):
        ans = []

        if not digits:
            return ans

        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        def backtrack(i, path):
            if i == len(digits):
                ans.append(path)
                return

            for c in phone[digits[i]]:
                backtrack(i + 1, path + c)

        backtrack(0, "")
        return ans