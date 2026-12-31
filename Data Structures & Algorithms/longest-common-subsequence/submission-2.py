class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = [[0] * (len(text1) + 1) for _ in range(len(text2) + 1)]
        for i in range(1, len(text1) + 1):
            for j in range(1, len(text2) + 1):
                if text1[i - 1] == text2[j - 1]:
                    memo[j][i] = memo[j - 1][i - 1] + 1
                else:
                    memo[j][i] = max(memo[j - 1][i], memo[j][i - 1])
        print(memo)
        return memo[len(text2)][len(text1)]