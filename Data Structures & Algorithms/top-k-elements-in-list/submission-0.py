class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        di = defaultdict(int)
        for i in nums:
            di[i] += 1
        buckets = [[] for _ in range(len(nums) + 1)]
        for key, val in di.items():
            buckets[val].append(key)
        
        sol = []
        for i in range(len(buckets) - 1, 0, -1):
            li = buckets[i]
            for ele in li:
                sol.append(ele)
                if len(sol) == k:
                    return sol
                
        
          
            