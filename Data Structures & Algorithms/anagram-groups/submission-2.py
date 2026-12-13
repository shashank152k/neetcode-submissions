class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list)
        for s in strs:
            d = [0] * 26
            for ch in s:
                d[ord(ch) - ord('a')] += 1
            # print(d)
            hmap[tuple(d)].append(s)
        return list(hmap.values())
