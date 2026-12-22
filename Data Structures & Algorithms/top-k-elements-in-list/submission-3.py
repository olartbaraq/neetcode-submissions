from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        counts = Counter(nums)
        values = counts.most_common(k)
        print(values)
        for i, v in enumerate(values):
            res.append(v[0])
        return res