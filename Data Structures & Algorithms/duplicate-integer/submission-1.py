class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d = collections.defaultdict(int)
        for i in nums:
            d[i] += 1
        
        for i in d.values():
            if i >= 2:
                return True
        
        return False
            