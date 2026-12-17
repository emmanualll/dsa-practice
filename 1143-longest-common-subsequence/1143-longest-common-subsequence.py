class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        dp = [[0 for j in range(len(text2) + 1)]
              for i in range(len(text1) + 1)]

        for i in range(len(text1) - 1, -1, -1):
            for j in range(len(text2) - 1, -1, -1):

                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]

                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

        return dp[0][0]

# Longest Common Subsequence (LCS) – Dynamic Programming:
# dp[i][j] = LCS length of text1[i:] and text2[j:].
# Create a (m+1) x (n+1) DP table initialized with 0.
# Extra row and column represent empty strings (LCS = 0).
# Iterate backwards because current cells depend on right and bottom cells.
#
# If characters match:
#   dp[i][j] = 1 + dp[i+1][j+1]
#   Add 1 and move diagonally (both characters are used).
#
# If characters don't match:
#   dp[i][j] = max(dp[i+1][j], dp[i][j+1])
#   Try skipping a character from either string and take the maximum.
#
# Return dp[0][0], which contains the final LCS length.
# Time: O(m*n) | Space: O(m*n).