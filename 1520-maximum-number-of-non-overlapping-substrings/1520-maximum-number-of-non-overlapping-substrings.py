class Solution(object):
    def maxNumOfSubstrings(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        first = {}
        last = {}
        for i, ch in enumerate(s):
            if ch not in first:
                first[ch] = i
            last[ch] = i
        intervals = []
        for start in first.values():
            end = last[s[start]]
            j = start
            while j <= end and first[s[j]] >= start:
                end = max(end, last[s[j]])
                j += 1
            if j > end:
                intervals.append((end, -start))
        intervals.sort()
        result = []
        prev_end = -1
        for end, neg_start in intervals:
            start = -neg_start
            if start > prev_end:
                result.append(s[start:end + 1])
                prev_end = end
        return result