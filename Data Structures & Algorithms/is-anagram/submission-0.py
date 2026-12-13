class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds = defaultdict(int)
        dt = defaultdict(int)

        if len(s) != len(t):
            return False

        for i in s:
            ds[i] += 1
        for i in t:
            dt[i] += 1

        return ds == dt

