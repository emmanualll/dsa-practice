class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        i, j = 0, 0
        n, m = len(version1), len(version2)

        while i < n or j < m:
            num1, num2 = 0, 0
            while i < n and version1[i] != ".":
                num1 = num1 * 10 + int(version1[i])
                i += 1
            
            while j < m and version2[j] != ".":
                num2 = num2 * 10 + int(version2[j])
                j += 1
        
            if num1 > num2:
                return 1
            elif num1 < num2:
                return -1
            
            i += 1
            j += 1
        
        return 0

        # Two Pointers Approach:
# Use two pointers to traverse both version strings simultaneously.
# Extract each revision number digit by digit using num = num * 10 + digit.
# Stop at dots (.) and compare the extracted integers.
# If they differ, return 1 or -1 accordingly.
# If one version has fewer revisions, treat missing revisions as 0.
# If all revisions match, return 0.
# Time: O(n + m) | Space: O(1)